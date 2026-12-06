# Devirtualized pseudocode — chain driver_14041e986

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e986` |
| seed | `0x3cbbfb322ab15001` |
| insns_emulated | `3746` |
| expected_insns | `1485` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe3b36e3835aa4fbd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1357 |
| raw mem_writes | 6167 |
| stmts after lifting | 3206 |
| constant-only writes before fold | 1717 |
| constant-only writes after fold  | 1717 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 1051 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.86 |

## Final register state (meta.final_regs)

```
   rax = 0xe3b36e3835aa3e8f
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe3b36e3835aa4fbf
```

## CSE common sub-expressions

```
    t1 = (v3188 * v3186)
    t2 = (v3190 + v2930)
    t3 = (v5909 ^ v5907)
    t4 = (v5911 * v5907)
    t5 = (v5922 >> 0x3c)
    t6 = (v5931 >> 0x20)
    t7 = (v5933 >> (zext<64>(extract<7:0>(v5924)) & 0x3f))
    t8 = (v5940 ^ v5918)
    t9 = (v5967 * v5907)
   t10 = (v5980 ^ v5978)
   t11 = (v5984 * v5978)
   t12 = (v5995 >> 0x3c)
   t13 = (v6004 >> 0x20)
   t14 = (v6006 >> (zext<64>(extract<7:0>(v5997)) & 0x3f))
   t15 = (v6013 ^ v5991)
   t16 = (v6020 * v5978)
   t17 = (v5974 ^ v6027)
   t18 = concat(extract<63:8>(v5268), ((v6084 == 1) ? 0x1 : 0x0))
   t19 = (v6094 ^ v6092)
   t20 = (v6096 * v6092)
   t21 = (v6107 >> 0x3c)
   t22 = (v6116 >> 0x20)
   t23 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
   t24 = (v6125 ^ v6103)
   t25 = (v6149 * v6092)
   t26 = (v6156 ^ v6027)
   t27 = concat(0x0, ((v6182 == 1) ? 0x1 : 0x0))
   t28 = (v6195 ^ v6193)
   t29 = (v6197 * v6193)
   t30 = (v6208 >> 0x3c)
   t31 = (v6217 >> 0x20)
   t32 = (v6219 >> (zext<64>(extract<7:0>(v6210)) & 0x3f))
   t33 = (v6226 ^ v6204)
   t34 = (v6250 * v6193)
   t35 = zext<?>(v6261)
   t36 = concat(extract<63:8>(v6262), (((v6084 == 1) ? 0x1 : 0x0) & ((v6182 == 1) ? 0x1 : 0x0)))
   t37 = concat(extract<63:8>(v6262), ((((v6084 == 1) ? 0x1 : 0x0) & ((v6182 == 1) ? 0x1 : 0x0)) & 0x1))
   t38 = (v6257 ^ v6027)
   t39 = concat(0x0, ((v6300 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v6304)
   t41 = (v6316 ^ v6314)
   t42 = (v6318 * v6314)
   t43 = (v6329 >> 0x3c)
   t44 = (v6338 >> 0x20)
   t45 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
   t46 = (v6347 ^ v6325)
   t47 = (v6354 * v6314)
   t48 = (v6361 ^ v6027)
   t49 = (v6391 - v6383)
   t50 = (v6401 + v6393)
   t51 = zext<?>(v6412)
   t52 = zext<?>(v6415)
   t53 = (v6403 * v6416)
   t54 = (v6434 + v6383)
   t55 = (v6450 ^ v6446)
   t56 = (v6452 * v6446)
   t57 = (v6463 >> 0x3c)
   t58 = (v6472 >> 0x20)
   t59 = (v6474 >> (zext<64>(extract<7:0>(v6465)) & 0x3f))
   t60 = (v6481 ^ v6459)
   t61 = (v6497 ^ v6495)
   t62 = (v6499 * v6495)
   t63 = (v6510 >> 0x3c)
   t64 = (v6519 >> 0x20)
   t65 = (v6521 >> (zext<64>(extract<7:0>(v6512)) & 0x3f))
   t66 = (v6488 * v6446)
   t67 = (v6528 ^ v6506)
   t68 = (v6539 * v6495)
   t69 = (v6546 ^ v6535)
   t70 = (v6559 ^ v6557)
   t71 = (v6563 * v6557)
   t72 = (v6574 >> 0x3c)
   t73 = (v6583 >> 0x20)
   t74 = (v6585 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
   t75 = (v6599 ^ v6550)
   t76 = (v6592 ^ v6570)
   t77 = (v6608 * v6557)
   t78 = (v6615 ^ v6535)
   t79 = (v6626 ^ v6619)
   t80 = (v6646 - v6438)
   t81 = (v6628 | v6601)
   t82 = concat(extract<63:8>(v6673), ((v6678 == 1) ? 0x1 : 0x0))
   t83 = (v6684 ^ v6682)
   t84 = (v6686 * v6682)
   t85 = (v6697 >> 0x3c)
   t86 = (v6706 >> 0x20)
   t87 = (v6708 >> (zext<64>(extract<7:0>(v6699)) & 0x3f))
   t88 = (v6715 ^ v6693)
   t89 = (v6737 * v6682)
   t90 = concat(extract<63:8>(v6673), 0x0)
   t91 = (v6744 ^ v6535)
   t92 = concat(0x0, ((v6770 == 1) ? 0x1 : 0x0))
   t93 = (v6800 ^ v6798)
   t94 = (v6802 * v6798)
   t95 = (v6813 >> 0x3c)
   t96 = (v6822 >> 0x20)
   t97 = (v6824 >> (zext<64>(extract<7:0>(v6815)) & 0x3f))
   t98 = (v6831 ^ v6809)
   t99 = (v6838 * v6798)
  t100 = (v6845 ^ v6535)
  t101 = (v6867 - v6438)
  t102 = (v6896 + v6888)
  t103 = (v7037 - v7029)
  t104 = concat(extract<63:8>(v6438), 0x0)
  t105 = (v7403 - v6438)
  t106 = (v7437 + v7429)
  t107 = (v7029 + v2792)
  t108 = (v7525 - v7495)
  t109 = (v7545 - v7495)
  t110 = (v7555 + v7575)
  t111 = (v7565 - v7575)
  t112 = (v7587 * v7633)
  t113 = (v7651 + v7579)
  t114 = zext<?>(v7707)
  t115 = concat(extract<63:8>(v7708), (((v6300 == 1) ? 0x1 : 0x0) & 0x1))
  t116 = concat(extract<63:8>(v7708), ((((v6300 == 1) ? 0x1 : 0x0) & 0x1) & ((v6084 == 1) ? 0x1 : 0x0)))
  t117 = zext<?>(v7725)
  t118 = zext<?>(v7728)
  t119 = zext<?>(v7731)
  t120 = zext<?>(v7750)
  t121 = (v7797 * v7790)
  t122 = (v7805 * v7803)
  t123 = extract<127:64>((zext<?>(v7805) * 0x23e3bba52fa08052))
  t124 = (v7808 + v7799)
  t125 = (v7807 + v7820)
  t126 = ((v7830 + v7812) + zext<?>(v7824))
  t127 = (v7927 - v7925)
  t128 = -(v7925)
  t129 = (v7967 + v7977)
  t130 = (v7959 - v7977)
  t131 = (v7989 * v7655)
  t132 = (v7997 + v7981)
  t133 = (v8064 - v8066)
  t134 = (v8093 - v8066)
  t135 = zext<?>(v8146)
  t136 = zext<?>(v8149)
  t137 = zext<?>(v8157)
  t138 = zext<?>(v8160)
  t139 = (v8168 >> 0x15)
  t140 = zext<?>(v8177)
  t141 = zext<?>(v8180)
  t142 = zext<?>(v8196)
  t143 = (v8197 << 0x15)
  t144 = (v8161 | v8230)
  t145 = zext<?>(v8244)
  t146 = (v8252 >> 0x2a)
  t147 = zext<?>(v8261)
  t148 = zext<?>(v8264)
  t149 = zext<?>(v8280)
  t150 = (v8281 << 0x2a)
  t151 = (v8237 & v8298)
  t152 = (v8300 | v8291)
  t153 = zext<?>(v8314)
  t154 = (v8322 >> 0x3f)
  t155 = concat(extract<63:8>(v8315), (((~(v8333) & ~(v8337)) == 1) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v8315), ((((~(v8333) & ~(v8337)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8324)))
  t157 = zext<?>(v8349)
  t158 = (v8350 << 0x3f)
  t159 = ((extract<0:0>((v8307 >> 0x3f)) == 0) ? v8307 : (v8307 & (v8307 - 0x8000000000000000)))
  t160 = (v8360 | v8352)
  t161 = (v8369 | v7975)
  t162 = (v8385 - v8362)
  t163 = (v8387 * v8378)
  t164 = (v8395 + v8362)
  t165 = (v8407 - v8399)
  t166 = (v8421 - v8399)
  t167 = zext<?>(v8570)
  t168 = zext<?>(v8578)
  t169 = zext<?>(v8583)
  t170 = zext<?>(v8605)
  t171 = zext<?>(v8613)
  t172 = (v8568 >> 0x15)
  t173 = zext<?>(v8652)
  t174 = zext<?>(v8655)
  t175 = concat(0x0, (((~(v8672) & ~(v8676)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v8689) & ~(v8693)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v8704)
  t178 = zext<?>(v8715)
  t179 = zext<?>(v8724)
  t180 = (v8725 << 0x15)
  t181 = (v8623 | v8735)
  t182 = zext<?>(v8762)
  t183 = zext<?>(v8770)
  t184 = (v8625 >> 0x2a)
  t185 = zext<?>(v8819)
  t186 = zext<?>(v8822)
  t187 = concat(0x0, (((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v8871)
  t189 = concat(0x0, ((v8892 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v8896)
  t191 = zext<?>(v8899)
  t192 = zext<?>(v8907)
  t193 = concat(0x0, (((~(v8924) & ~(v8928)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v8932)
  t195 = zext<?>(v8935)
  t196 = zext<?>(v8944)
  t197 = concat(0x0, ((v8965 == 1) ? 0x1 : 0x0))
  t198 = (v8971 & v8969)
  t199 = zext<?>(v8980)
  t200 = zext<?>(v8983)
  t201 = zext<?>(v8991)
  t202 = zext<?>(v8999)
  t203 = zext<?>(v9012)
  t204 = zext<?>(v9020)
  t205 = zext<?>(v9029)
  t206 = zext<?>(v9038)
  t207 = (v9030 << 0x2a)
  t208 = (v8973 | v9046)
  t209 = (v9069 >> 0x3f)
  t210 = zext<?>(v9078)
  t211 = concat(extract<63:8>(v9079), extract<7:0>(v9071))
  t212 = concat(extract<63:8>(v9088), (extract<7:0>(v9088) ^ extract<7:0>(v9071)))
  t213 = concat(0x0, (((v8892 == 1) ? 0x1 : 0x0) & v8868))
  t214 = concat(0x0, ((((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0) | (((v8892 == 1) ? 0x1 : 0x0) & v8868)))
  t215 = zext<?>(v9151)
  t216 = concat(0xb1989c14fee1be, ((v9165 == 1) ? 0x1 : 0x0))
  t217 = concat(0xb1989c14fee1be, (((v9165 == 1) ? 0x1 : 0x0) & ((((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0) | (((v8892 == 1) ? 0x1 : 0x0) & v8868))))
  t218 = concat(0xb1989c14fee1be, ((((v9165 == 1) ? 0x1 : 0x0) & ((((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0) | (((v8892 == 1) ? 0x1 : 0x0) & v8868))) | (((~(v9104) & ~(v9108)) == 1) ? 0x1 : 0x0)))
  t219 = concat(0xb1989c14fee1be, (((((v9165 == 1) ? 0x1 : 0x0) & ((((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0) | (((v8892 == 1) ? 0x1 : 0x0) & v8868))) | (((~(v9104) & ~(v9108)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v9088) ^ extract<7:0>(v9071))))
  t220 = (0x588d6 + (v9198 + v9200))
  t221 = concat(extract<63:8>(v9200), (((~(v9192) & ~(v9196)) == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, (((v8965 == 1) ? 0x1 : 0x0) & v8701))
  t223 = concat(0x0, ((((~(v8924) & ~(v8928)) == 1) ? 0x1 : 0x0) | (((v8965 == 1) ? 0x1 : 0x0) & v8701)))
  t224 = zext<?>(v9346)
  t225 = zext<?>(v9355)
  t226 = concat(extract<63:8>(v9306), ((v9369 == 1) ? 0x1 : 0x0))
  t227 = concat(extract<63:8>(v9306), (((v9369 == 1) ? 0x1 : 0x0) & ((((~(v8924) & ~(v8928)) == 1) ? 0x1 : 0x0) | (((v8965 == 1) ? 0x1 : 0x0) & v8701))))
  t228 = concat(extract<63:8>(v9306), ((((v9369 == 1) ? 0x1 : 0x0) & ((((~(v8924) & ~(v8928)) == 1) ? 0x1 : 0x0) | (((v8965 == 1) ? 0x1 : 0x0) & v8701))) | (((~(v9192) & ~(v9196)) == 1) ? 0x1 : 0x0)))
  t229 = concat(extract<63:8>(v9306), (((((v9369 == 1) ? 0x1 : 0x0) & ((((~(v8924) & ~(v8928)) == 1) ? 0x1 : 0x0) | (((v8965 == 1) ? 0x1 : 0x0) & v8701))) | (((~(v9192) & ~(v9196)) == 1) ? 0x1 : 0x0)) ^ (((((v9165 == 1) ? 0x1 : 0x0) & ((((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0) | (((v8892 == 1) ? 0x1 : 0x0) & v8868))) | (((~(v9104) & ~(v9108)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v9088) ^ extract<7:0>(v9071)))))
  t230 = zext<?>(v9395)
  t231 = (v9396 << 0x3f)
  t232 = ((extract<0:0>((v9405 >> 0x3f)) == 0) ? v9405 : (v9405 & (v9405 - 0x8000000000000000)))
  t233 = (v9408 | v9398)
  t234 = (v9417 - v9419)
  t235 = (v9483 - v9468)
  t236 = (v9491 * v9499)
  t237 = (v9499 | v9466)
  t238 = (v9530 - v9410)
  t239 = (v9543 * v9523)
  t240 = (v9551 + v9410)
  t241 = (v9623 * v9639)
  t242 = (v9653 - v9641)
  t243 = (v9669 + v9661)
  t244 = (v9702 - v9641)
  t245 = (v9726 + v9718)
  t246 = zext<?>(v9738)
  t247 = (v9739 + v9631)
  t248 = (v9615 + v9641)
  t249 = (v9741 - v9641)
  t250 = (v9828 - v9826)
  t251 = (v9863 - v9861)
  t252 = (v9873 + v9865)
  t253 = (v9875 * v9639)
  t254 = (v9923 * v9639)
  t255 = (v9861 + v9883)
  t256 = (v9948 - v9946)
  t257 = (v9915 - v9931)
  t258 = (v9970 + v9962)
  t259 = (v9984 | v7599)
  t260 = (v10000 * v9736)
  t261 = (v9736 * v9991)
  t262 = (v10012 * v10006)
  t263 = (v10019 + v10002)
  t264 = (v10006 * v9998)
  t265 = (v10031 + v3194)
  t266 = (v10070 - v10072)
  t267 = (v10112 - v10114)
  t268 = (v10116 * v10105)
  t269 = (v10128 - v10114)
  t270 = (v10130 - v10124)
  t271 = (v10150 + v10114)
  t272 = (v9946 + v10218)
  t273 = (v10228 - v10220)
  t274 = (v10246 - v10220)
  t275 = (v10280 + v10278)
  t276 = (v10292 + v9883)
  t277 = (v10324 + v10316)
  t278 = (v10368 - v10376)
  t279 = (v10386 + v10378)
  t280 = (v10376 + v10218)
  t281 = (v10404 + v10396)
  t282 = (v10498 + v10490)
  t283 = (v10520 + v10512)
  t284 = (v10542 + v9931)
  t285 = (v10582 + v10574)
  t286 = (v10584 + v9202)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v2805)
  t372 = extract<55:48>(v2805)
  t373 = extract<47:40>(v2805)
  t374 = extract<39:32>(v2805)
  t375 = extract<31:24>(v2805)
  t376 = extract<23:16>(v2805)
  t377 = extract<15:8>(v2805)
  t378 = extract<63:56>(v2938)
  t379 = extract<55:48>(v2938)
  t380 = extract<47:40>(v2938)
  t381 = extract<39:32>(v2938)
  t382 = extract<31:24>(v2938)
  t383 = extract<23:16>(v2938)
  t384 = extract<15:8>(v2938)
  t385 = extract<63:56>(v2968)
  t386 = extract<55:48>(v2968)
  t387 = extract<47:40>(v2968)
  t388 = extract<39:32>(v2968)
  t389 = extract<31:24>(v2968)
  t390 = extract<23:16>(v2968)
  t391 = extract<15:8>(v2968)
  t392 = extract<63:56>(v2981)
  t393 = extract<55:48>(v2981)
  t394 = extract<47:40>(v2981)
  t395 = extract<39:32>(v2981)
  t396 = extract<31:24>(v2981)
  t397 = extract<23:16>(v2981)
  t398 = extract<15:8>(v2981)
  t399 = extract<63:56>(v2996)
  t400 = extract<55:48>(v2996)
  t401 = extract<47:40>(v2996)
  t402 = extract<39:32>(v2996)
  t403 = extract<31:24>(v2996)
  t404 = extract<23:16>(v2996)
  t405 = extract<15:8>(v2996)
  t406 = extract<63:56>(v3022)
  t407 = extract<55:48>(v3022)
  t408 = extract<47:40>(v3022)
  t409 = extract<39:32>(v3022)
  t410 = extract<31:24>(v3022)
  t411 = extract<23:16>(v3022)
  t412 = extract<15:8>(v3022)
  t413 = extract<63:56>(v3035)
  t414 = extract<55:48>(v3035)
  t415 = extract<47:40>(v3035)
  t416 = extract<39:32>(v3035)
  t417 = extract<31:24>(v3035)
  t418 = extract<23:16>(v3035)
  t419 = extract<15:8>(v3035)
  t420 = extract<63:56>(v3048)
  t421 = extract<55:48>(v3048)
  t422 = extract<47:40>(v3048)
  t423 = extract<39:32>(v3048)
  t424 = extract<31:24>(v3048)
  t425 = extract<23:16>(v3048)
  t426 = extract<15:8>(v3048)
  t427 = extract<63:56>(v3061)
  t428 = extract<55:48>(v3061)
  t429 = extract<47:40>(v3061)
  t430 = extract<39:32>(v3061)
  t431 = extract<31:24>(v3061)
  t432 = extract<23:16>(v3061)
  t433 = extract<15:8>(v3061)
  t434 = extract<63:56>(v3074)
  t435 = extract<55:48>(v3074)
  t436 = extract<47:40>(v3074)
  t437 = extract<39:32>(v3074)
  t438 = extract<31:24>(v3074)
  t439 = extract<23:16>(v3074)
  t440 = extract<15:8>(v3074)
  t441 = extract<63:56>(v3087)
  t442 = extract<55:48>(v3087)
  t443 = extract<47:40>(v3087)
  t444 = extract<39:32>(v3087)
  t445 = extract<31:24>(v3087)
  t446 = extract<23:16>(v3087)
  t447 = extract<15:8>(v3087)
  t448 = extract<63:56>(v3194)
  t449 = extract<55:48>(v3194)
  t450 = extract<47:40>(v3194)
  t451 = extract<39:32>(v3194)
  t452 = extract<31:24>(v3194)
  t453 = extract<23:16>(v3194)
  t454 = extract<15:8>(v3194)
  t455 = extract<63:56>(v3834)
  t456 = extract<55:48>(v3834)
  t457 = extract<47:40>(v3834)
  t458 = extract<39:32>(v3834)
  t459 = extract<31:24>(v3834)
  t460 = extract<23:16>(v3834)
  t461 = extract<15:8>(v3834)
  t462 = extract<63:56>(v3898)
  t463 = extract<55:48>(v3898)
  t464 = extract<47:40>(v3898)
  t465 = extract<39:32>(v3898)
  t466 = extract<31:24>(v3898)
  t467 = extract<23:16>(v3898)
  t468 = extract<15:8>(v3898)
  t469 = extract<63:56>(v3962)
  t470 = extract<55:48>(v3962)
  t471 = extract<47:40>(v3962)
  t472 = extract<39:32>(v3962)
  t473 = extract<31:24>(v3962)
  t474 = extract<23:16>(v3962)
  t475 = extract<15:8>(v3962)
  t476 = extract<63:56>(v4090)
  t477 = extract<55:48>(v4090)
  t478 = extract<47:40>(v4090)
  t479 = extract<39:32>(v4090)
  t480 = extract<31:24>(v4090)
  t481 = extract<23:16>(v4090)
  t482 = extract<15:8>(v4090)
  t483 = extract<63:56>(v5268)
  t484 = extract<55:48>(v5268)
  t485 = extract<47:40>(v5268)
  t486 = extract<39:32>(v5268)
  t487 = extract<31:24>(v5268)
  t488 = extract<23:16>(v5268)
  t489 = extract<15:8>(v5268)
  t490 = extract<63:56>(v5853)
  t491 = extract<55:48>(v5853)
  t492 = extract<47:40>(v5853)
  t493 = extract<39:32>(v5853)
  t494 = extract<31:24>(v5853)
  t495 = extract<23:16>(v5853)
  t496 = extract<15:8>(v5853)
  t497 = (v6069 - v6076)
  t498 = ((v6084 == 1) ? 0x1 : 0x0)
  t499 = extract<63:56>(v6134)
  t500 = extract<55:48>(v6134)
  t501 = extract<47:40>(v6134)
  t502 = extract<39:32>(v6134)
  t503 = extract<31:24>(v6134)
  t504 = extract<23:16>(v6134)
  t505 = extract<15:8>(v6134)
  t506 = (v6160 - v6167)
  t507 = ((v6182 == 1) ? 0x1 : 0x0)
  t508 = extract<31:0>(v6184)
  t509 = extract<31:0>(v6086)
  t510 = (v6278 - v6285)
  t511 = extract<31:0>(v6302)
  t512 = ((v6300 == 1) ? 0x1 : 0x0)
  t513 = extract<63:56>(v6365)
  t514 = extract<55:48>(v6365)
  t515 = extract<47:40>(v6365)
  t516 = extract<39:32>(v6365)
  t517 = extract<31:24>(v6365)
  t518 = extract<23:16>(v6365)
  t519 = extract<15:8>(v6365)
  t520 = ((((v6084 == 1) ? 0x1 : 0x0) & ((v6182 == 1) ? 0x1 : 0x0)) & 0x1)
  t521 = zext<?>(v6411)
  t522 = (v6412 & v6304)
  t523 = extract<63:56>(v6416)
  t524 = extract<55:48>(v6416)
  t525 = extract<47:40>(v6416)
  t526 = extract<39:32>(v6416)
  t527 = extract<31:24>(v6415)
  t528 = extract<23:16>(v6415)
  t529 = extract<15:8>(v6415)
  t530 = (v6755 - v6762)
  t531 = extract<63:56>(v6849)
  t532 = extract<55:48>(v6849)
  t533 = extract<47:40>(v6849)
  t534 = extract<39:32>(v6849)
  t535 = extract<31:24>(v6849)
  t536 = extract<23:16>(v6849)
  t537 = extract<15:8>(v6849)
  t538 = extract<63:56>(v6438)
  t539 = extract<55:48>(v6438)
  t540 = extract<47:40>(v6438)
  t541 = extract<39:32>(v6438)
  t542 = extract<31:24>(v6438)
  t543 = extract<23:16>(v6438)
  t544 = extract<15:8>(v6438)
  t545 = extract<63:56>(v7506)
  t546 = extract<55:48>(v7506)
  t547 = extract<47:40>(v7506)
  t548 = extract<39:32>(v7506)
  t549 = extract<31:24>(v7506)
  t550 = extract<23:16>(v7506)
  t551 = extract<15:8>(v7506)
  t552 = extract<63:56>(v7599)
  t553 = extract<55:48>(v7599)
  t554 = extract<47:40>(v7599)
  t555 = extract<39:32>(v7599)
  t556 = extract<63:56>(v7633)
  t557 = extract<55:48>(v7633)
  t558 = extract<47:40>(v7633)
  t559 = extract<39:32>(v7633)
  t560 = extract<63:56>(v7668)
  t561 = extract<55:48>(v7668)
  t562 = extract<47:40>(v7668)
  t563 = extract<39:32>(v7668)
  t564 = extract<31:24>(v7668)
  t565 = extract<23:16>(v7668)
  t566 = extract<15:8>(v7668)
  t567 = ((((v6300 == 1) ? 0x1 : 0x0) & 0x1) & ((v6084 == 1) ? 0x1 : 0x0))
  t568 = zext<?>(v7724)
  t569 = (v7728 & v7725)
  t570 = (v7731 | 0x1)
  t571 = extract<63:56>(v8001)
  t572 = extract<55:48>(v8001)
  t573 = extract<47:40>(v8001)
  t574 = extract<39:32>(v8001)
  t575 = extract<31:24>(v8001)
  t576 = extract<23:16>(v8001)
  t577 = extract<15:8>(v8001)
  t578 = extract<63:56>(v8123)
  t579 = extract<55:48>(v8123)
  t580 = extract<47:40>(v8123)
  t581 = extract<39:32>(v8123)
  t582 = extract<31:24>(v8123)
  t583 = extract<23:16>(v8123)
  t584 = extract<15:8>(v8123)
  t585 = extract<31:0>(v8144)
  t586 = (v8146 & 0x1fffff)
  t587 = extract<31:0>((0x498 + v8144))
  t588 = (v8157 & 0x1fffff)
  t589 = extract<31:0>(v8170)
  t590 = (v8177 & 0x1fffff)
  t591 = (v8160 - v8149)
  t592 = (extract<31:0>(v8170) + zext<?>(v8190))
  t593 = (v8196 & 0x1fffff)
  t594 = extract<31:0>(v8254)
  t595 = (v8261 & 0x1fffff)
  t596 = (v8244 - v8180)
  t597 = (extract<31:0>(v8254) + zext<?>(v8274))
  t598 = (v8280 & 0x1fffff)
  t599 = (v8264 - v8314)
  t600 = ((((~(v8333) & ~(v8337)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v8324))
  t601 = zext<?>(v8348)
  t602 = extract<63:56>(v8464)
  t603 = extract<55:48>(v8464)
  t604 = extract<47:40>(v8464)
  t605 = extract<39:32>(v8464)
  t606 = extract<31:24>(v8464)
  t607 = extract<23:16>(v8464)
  t608 = extract<15:8>(v8464)
  t609 = (0xb9ceb418 | extract<31:0>(v8568))
  t610 = extract<31:0>((v8568 + v7491))
  t611 = (v8578 - v8570)
  t612 = (v8578 & 0x1fffff)
  t613 = (v8583 & 0x1fffff)
  t614 = extract<31:0>((v8636 + v8627))
  t615 = (0x7d3f15ce | extract<31:0>(v8627))
  t616 = (0xeb418 - v8605)
  t617 = (v8613 - v8605)
  t618 = extract<31:0>(v8695)
  t619 = (v8652 + extract<31:0>(v8678))
  t620 = (v8704 - v8655)
  t621 = (v8715 - extract<31:0>(v8695))
  t622 = extract<63:56>(v8742)
  t623 = extract<55:48>(v8742)
  t624 = extract<47:40>(v8742)
  t625 = extract<39:32>(v8742)
  t626 = extract<31:24>(v8742)
  t627 = extract<23:16>(v8742)
  t628 = extract<15:8>(v8742)
  t629 = (v8704 & 0x1fffff)
  t630 = (v8724 & 0x1fffff)
  t631 = extract<63:56>(v8778)
  t632 = extract<55:48>(v8778)
  t633 = extract<47:40>(v8778)
  t634 = extract<39:32>(v8778)
  t635 = extract<31:24>(v8778)
  t636 = extract<23:16>(v8778)
  t637 = extract<15:8>(v8778)
  t638 = extract<31:0>((v8778 + v8796))
  t639 = (0x743e9 | extract<31:0>(v8778))
  t640 = (0x1f15ce - v8762)
  t641 = extract<31:0>(v8678)
  t642 = (extract<31:0>(v8627) + extract<31:0>(v8678))
  t643 = (v8871 & 0x1fffff)
  t644 = extract<31:0>(v8894)
  t645 = (v8896 & extract<31:0>(v8678))
  t646 = (v8899 | extract<31:0>(v8845))
  t647 = (v8770 - v8762)
  t648 = (v8655 + v8932)
  t649 = -(v8935)
  t650 = (v8944 & 0x1fffff)
  t651 = extract<31:0>(v8967)
  t652 = (v8980 & v8932)
  t653 = (v8983 | extract<31:0>(v8930))
  t654 = (v8819 + v8907)
  t655 = (v8999 & 0x1fffff)
  t656 = (v8999 - v8822)
  t657 = (v9020 - v8991)
  t658 = (0x1fffff & v9029)
  t659 = extract<31:0>(v9071)
  t660 = (0x743e9 - v9012)
  t661 = (v8907 + extract<31:0>(v8778))
  t662 = (v9151 & 0x1fffff)
  t663 = (v9038 - v9012)
  t664 = extract<63:56>(v9202)
  t665 = extract<55:48>(v9202)
  t666 = extract<47:40>(v9202)
  t667 = extract<39:32>(v9202)
  t668 = extract<31:24>(v9202)
  t669 = extract<23:16>(v9202)
  t670 = extract<15:8>(v9202)
  t671 = extract<63:56>(v9228)
  t672 = extract<55:48>(v9228)
  t673 = extract<47:40>(v9228)
  t674 = extract<39:32>(v9228)
  t675 = extract<31:24>(v9228)
  t676 = extract<23:16>(v9228)
  t677 = extract<15:8>(v9228)
  t678 = extract<63:56>(v9267)
  t679 = extract<55:48>(v9267)
  t680 = extract<47:40>(v9267)
  t681 = extract<39:32>(v9267)
  t682 = extract<31:24>(v9267)
  t683 = extract<23:16>(v9267)
  t684 = extract<15:8>(v9267)
  t685 = extract<63:56>(v9293)
  t686 = extract<55:48>(v9293)
  t687 = extract<47:40>(v9293)
  t688 = extract<39:32>(v9293)
  t689 = extract<31:24>(v9293)
  t690 = extract<23:16>(v9293)
  t691 = extract<15:8>(v9293)
  t692 = extract<63:56>(v9306)
  t693 = extract<55:48>(v9306)
  t694 = extract<47:40>(v9306)
  t695 = extract<39:32>(v9306)
  t696 = extract<31:24>(v9306)
  t697 = extract<23:16>(v9306)
  t698 = extract<15:8>(v9306)
  t699 = (v8991 + v8822)
  t700 = -(v9346)
  t701 = (v9355 & 0x1fffff)
  t702 = (((((v9369 == 1) ? 0x1 : 0x0) & ((((~(v8924) & ~(v8928)) == 1) ? 0x1 : 0x0) | (((v8965 == 1) ? 0x1 : 0x0) & v8701))) | (((~(v9192) & ~(v9196)) == 1) ? 0x1 : 0x0)) ^ (((((v9165 == 1) ? 0x1 : 0x0) & ((((~(v8839) & ~(v8843)) == 1) ? 0x1 : 0x0) | (((v8892 == 1) ? 0x1 : 0x0) & v8868))) | (((~(v9104) & ~(v9108)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v9088) ^ extract<7:0>(v9071))))
  t703 = zext<?>(v9394)
  t704 = extract<63:56>(v9501)
  t705 = extract<55:48>(v9501)
  t706 = extract<47:40>(v9501)
  t707 = extract<39:32>(v9501)
  t708 = extract<31:24>(v9501)
  t709 = extract<23:16>(v9501)
  t710 = extract<15:8>(v9501)
  t711 = extract<63:56>(v9410)
  t712 = extract<55:48>(v9410)
  t713 = extract<47:40>(v9410)
  t714 = extract<39:32>(v9410)
  t715 = extract<31:24>(v9410)
  t716 = extract<23:16>(v9410)
  t717 = extract<15:8>(v9410)
  t718 = extract<63:56>(v9555)
  t719 = extract<55:48>(v9555)
  t720 = extract<47:40>(v9555)
  t721 = extract<39:32>(v9555)
  t722 = extract<31:24>(v9555)
  t723 = extract<23:16>(v9555)
  t724 = extract<15:8>(v9555)
  t725 = extract<31:0>(v9736)
  t726 = extract<63:56>(v9807)
  t727 = extract<55:48>(v9807)
  t728 = extract<47:40>(v9807)
  t729 = extract<39:32>(v9807)
  t730 = extract<31:24>(v9807)
  t731 = extract<23:16>(v9807)
  t732 = extract<15:8>(v9807)
  t733 = extract<63:56>(v9842)
  t734 = extract<55:48>(v9842)
  t735 = extract<47:40>(v9842)
  t736 = extract<39:32>(v9842)
  t737 = extract<31:24>(v9842)
  t738 = extract<23:16>(v9842)
  t739 = extract<15:8>(v9842)
  t740 = extract<63:56>(v9931)
  t741 = extract<55:48>(v9931)
  t742 = extract<47:40>(v9931)
  t743 = extract<39:32>(v9931)
  t744 = extract<31:24>(v9931)
  t745 = extract<23:16>(v9931)
  t746 = extract<15:8>(v9931)
  t747 = extract<63:56>(v10049)
  t748 = extract<55:48>(v10049)
  t749 = extract<47:40>(v10049)
  t750 = extract<39:32>(v10049)
  t751 = extract<31:24>(v10049)
  t752 = extract<23:16>(v10049)
  t753 = extract<15:8>(v10049)
  t754 = extract<63:56>(v10086)
  t755 = extract<55:48>(v10086)
  t756 = extract<47:40>(v10086)
  t757 = extract<39:32>(v10086)
  t758 = extract<31:24>(v10086)
  t759 = extract<23:16>(v10086)
  t760 = extract<15:8>(v10086)
  t761 = extract<63:56>(v10158)
  t762 = extract<55:48>(v10158)
  t763 = extract<47:40>(v10158)
  t764 = extract<39:32>(v10158)
  t765 = extract<31:24>(v10158)
  t766 = extract<23:16>(v10158)
  t767 = extract<15:8>(v10158)
  t768 = extract<63:56>(v10199)
  t769 = extract<55:48>(v10199)
  t770 = extract<47:40>(v10199)
  t771 = extract<39:32>(v10199)
  t772 = extract<31:24>(v10199)
  t773 = extract<23:16>(v10199)
  t774 = extract<15:8>(v10199)
  t775 = extract<63:56>(v10338)
  t776 = extract<55:48>(v10338)
  t777 = extract<47:40>(v10338)
  t778 = extract<39:32>(v10338)
  t779 = extract<31:24>(v10338)
  t780 = extract<23:16>(v10338)
  t781 = extract<15:8>(v10338)
  t782 = extract<63:56>(v10418)
  t783 = extract<55:48>(v10418)
  t784 = extract<47:40>(v10418)
  t785 = extract<39:32>(v10418)
  t786 = extract<31:24>(v10418)
  t787 = extract<23:16>(v10418)
  t788 = extract<15:8>(v10418)
  t789 = extract<7:0>(v10658)
  t790 = (0x2 * extract<7:0>(v10658))
  t791 = (0x3 * extract<7:0>(v10658))
  t792 = (0x4 * extract<7:0>(v10658))
  t793 = (0x5 * extract<7:0>(v10658))
  t794 = (0x6 * extract<7:0>(v10658))
  t795 = (0x7 * extract<7:0>(v10658))
  t796 = (0x8 * extract<7:0>(v10658))
  t797 = (0x9 * extract<7:0>(v10658))
  t798 = (0xa * extract<7:0>(v10658))
  t799 = (0xb * extract<7:0>(v10658))
  t800 = (0xc * extract<7:0>(v10658))
  t801 = (0xd * extract<7:0>(v10658))
  t802 = (0xe * extract<7:0>(v10658))
  t803 = (0xf * extract<7:0>(v10658))
  t804 = (0x10 * extract<7:0>(v10658))
  t805 = (0x11 * extract<7:0>(v10658))
  t806 = (0x12 * extract<7:0>(v10658))
  t807 = (0x13 * extract<7:0>(v10658))
  t808 = (0x14 * extract<7:0>(v10658))
  t809 = (0x15 * extract<7:0>(v10658))
  t810 = (0x16 * extract<7:0>(v10658))
  t811 = (0x17 * extract<7:0>(v10658))
  t812 = (0x18 * extract<7:0>(v10658))
  t813 = (0x19 * extract<7:0>(v10658))
  t814 = (0x1a * extract<7:0>(v10658))
  t815 = (0x1b * extract<7:0>(v10658))
  t816 = (0x1c * extract<7:0>(v10658))
  t817 = (0x1d * extract<7:0>(v10658))
  t818 = (0x1e * extract<7:0>(v10658))
  t819 = (0x1f * extract<7:0>(v10658))
  t820 = (0x20 * extract<7:0>(v10658))
  t821 = (0x21 * extract<7:0>(v10658))
  t822 = (0x22 * extract<7:0>(v10658))
  t823 = (0x23 * extract<7:0>(v10658))
  t824 = (0x24 * extract<7:0>(v10658))
  t825 = (0x25 * extract<7:0>(v10658))
  t826 = (0x26 * extract<7:0>(v10658))
  t827 = (0x27 * extract<7:0>(v10658))
  t828 = (0x28 * extract<7:0>(v10658))
  t829 = (0x29 * extract<7:0>(v10658))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141324c9c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c11308: mov rbp, rsp
    rbp = v2770;

    // 0x140c11312: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c1131d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c1133e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c11346: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140c11376: mov rdx, rcx
    rdx = v2844;

    // 0x140c11379: mov r15, rcx
    r15 = v2844;

    // 0x140c113ad: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c113c6: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140c113d2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140c113de: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140c113e6: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c113f5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c11404: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140c11413: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140c1141f: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140c1142e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140c1143d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140c1144c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140c1149a: mov rcx, qword ptr [rsi + rbx]
    rcx = v2930;

    // 0x140c114b3: mov rcx, rax
    rcx = v3048;

    // 0x140c114b6: imul rcx, rsi
    rcx = t1;

    // 0x140c114ba: add rcx, qword ptr [rdi + rbx]
    rcx = t2;

    // 0x140c11570: mov rsi, rbx
    rsi = v2876;

    // 0x140c11576: mov rcx, rsi
    rcx = v3389;

    // 0x140c1158d: imul r11, rax
    r11 = v3420;

    // 0x140c11591: mov rcx, r15
    rcx = v2880;

    // 0x140c11597: mov rax, r14
    rax = v2994;

    // 0x140c115c3: mov r14, qword ptr [rbp - 0x30]
    r14 = v2865;

    // 0x140c115cb: add r10, r15
    r10 = v3495;

    // 0x140c115ce: mov rdi, qword ptr [rdi + rbx]
    rdi = v2930;

    // 0x140c115d9: mov rdi, qword ptr [r8 + rbx]
    rdi = v2930;

    // 0x140c115e4: mov rdi, qword ptr [r9 + rbx]
    rdi = v2930;

    // 0x140c115ef: mov rdx, qword ptr [rdx + rbx]
    rdx = v2930;

    // 0x140c11604: mov rdx, qword ptr [rdx + r10]
    rdx = v2930;

    // 0x140c1161c: mov rdi, rsi
    rdi = v3389;

    // 0x140c1163f: mov r15, qword ptr [rbp - 0x20]
    r15 = v3374;

    // 0x140c11643: imul r8, r15
    r8 = v3605;

    // 0x140c1165d: mov r11, rax
    r11 = v3442;

    // 0x140c1166a: mov r8, r14
    r8 = v3503;

    // 0x140c11671: add rdx, rcx
    rdx = v3683;

    // 0x140c11681: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2844;

    // 0x140c11688: mov rdi, rbx
    rdi = v3716;

    // 0x140c116ad: mov r14, rax
    r14 = v3761;

    // 0x140c116be: mov rax, qword ptr [rdi + rdx]
    rax = v2930;

    // 0x140c116e0: imul r9, r10
    r9 = v3736;

    // 0x140c116f4: mov rax, qword ptr [rbp - 0x28]
    rax = v3035;

    // 0x140c11709: mov rcx, rbx
    rcx = v3716;

    // 0x140c1171c: imul rdx, r10
    rdx = v3868;

    // 0x140c11730: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2968;

    // 0x140c11748: mov rcx, rbx
    rcx = v3716;

    // 0x140c1175b: imul rdx, r10
    rdx = v3932;

    // 0x140c1176f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3022;

    // 0x140c11787: mov rcx, rbx
    rcx = v3716;

    // 0x140c1179a: imul rdx, r10
    rdx = v3996;

    // 0x140c117ae: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2955;

    // 0x140c117c3: mov rcx, rbx
    rcx = v3716;

    // 0x140c117d6: imul rdx, r10
    rdx = v4060;

    // 0x140c117ea: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2981;

    // 0x140c117ff: mov rax, rbx
    rax = v3716;

    // 0x140c11812: imul rcx, r10
    rcx = v4124;

    // 0x140c1182d: mov rax, rbx
    rax = v3716;

    // 0x140c11840: imul rcx, r10
    rcx = v4184;

    // 0x140c1185b: mov rax, rbx
    rax = v3716;

    // 0x140c1186e: imul rcx, r10
    rcx = v4244;

    // 0x140c11889: mov rcx, rbx
    rcx = v3716;

    // 0x140c1189c: mov r9, rdx
    r9 = v4304;

    // 0x140c118de: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3389;

    // 0x140c118f2: imul rax, r10
    rax = v4394;

    // 0x140c1190d: mov rax, rbx
    rax = v3716;

    // 0x140c11920: imul rcx, r10
    rcx = v4454;

    // 0x140c11931: imul r9, r10
    r9 = v4312;

    // 0x140c11977: mov rax, rbx
    rax = v3716;

    // 0x140c1198a: imul rcx, r10
    rcx = v4585;

    // 0x140c119a8: mov rax, rbx
    rax = v3716;

    // 0x140c119bb: imul rcx, r10
    rcx = v4645;

    // 0x140c119d9: mov rax, rbx
    rax = v3716;

    // 0x140c119ec: imul rcx, r10
    rcx = v4705;

    // 0x140c119f3: mov rdi, rsi
    rdi = v3714;

    // 0x140c11a2a: imul rsi, r15
    rsi = v4774;

    // 0x140c11a52: mov rax, rbx
    rax = v3716;

    // 0x140c11a58: sub rax, rcx
    rax = v4827;

    // 0x140c11a6b: add rsi, rcx
    rsi = v4853;

    // 0x140c11a72: add rsi, rdx
    rsi = v4861;

    // 0x140c11a7c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3009;

    // 0x140c11a83: mov rax, rdx
    rax = v4892;

    // 0x140c11ab3: add r11, rcx
    r11 = v4905;

    // 0x140c11afe: mov rax, r11
    rax = v4924;

    // 0x140c11b0c: mov r12, r11
    r12 = v4924;

    // 0x140c11b51: mov rsi, r11
    rsi = v4924;

    // 0x140c11ba1: mov r13, qword ptr [rbp - 0x90]
    r13 = v3074;

    // 0x140c11ba8: mov r14, qword ptr [rbp - 0x78]
    r14 = v4144;

    // 0x140c11be0: mov rax, rcx
    rax = v5337;

    // 0x140c11bf3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3374;

    // 0x140c11bf7: imul rcx, r11
    rcx = v5375;

    // 0x140c11c05: mov r12, qword ptr [rbp - 0x50]
    r12 = v2846;

    // 0x140c11c34: add rax, rdx
    rax = v5436;

    // 0x140c11c5b: imul rax, r10
    rax = v5486;

    // 0x140c11c77: mov r8, qword ptr [rbp - 0x110]
    r8 = v3571;

    // 0x140c11c7e: mov rdx, r8
    rdx = v5527;

    // 0x140c11c88: mov rcx, rdx
    rcx = v5538;

    // 0x140c11c8f: mov rsi, rdx
    rsi = v5538;

    // 0x140c11c9c: mov r9, rsi
    r9 = v5567;

    // 0x140c11ca9: mov rdi, r8
    rdi = v5527;

    // 0x140c11cb3: mov rcx, rdi
    rcx = v5587;

    // 0x140c11cba: mov rsi, rdi
    rsi = v5587;

    // 0x140c11cd9: mov rdx, r8
    rdx = v5527;

    // 0x140c11ce3: mov rcx, rdx
    rcx = v5642;

    // 0x140c11cea: mov rdi, rdx
    rdi = v5642;

    // 0x140c11d15: mov rdi, r8
    rdi = v5527;

    // 0x140c11d18: mov r10, r8
    r10 = v5527;

    // 0x140c11d22: mov rcx, rdi
    rcx = v5711;

    // 0x140c11d29: mov r8, rdi
    r8 = v5711;

    // 0x140c11d72: mov rdi, r10
    rdi = v5702;

    // 0x140c11d7c: mov rcx, rdi
    rcx = v5822;

    // 0x140c11d83: mov r8, rdi
    r8 = v5822;

    // 0x140c11d97: mov r10, qword ptr [rbp - 0x140]
    r10 = v3048;

    // 0x140c11d9e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4204;

    // 0x140c11dc2: mov r10, rcx
    r10 = v5903;

    // 0x140c11dcf: mov rdi, r13
    rdi = v5268;

    // 0x140c11dd2: xor rdi, rsi
    rdi = t3;

    // 0x140c11dd5: imul rdi, rsi
    rdi = t4;

    // 0x140c11dd9: mov rcx, rdi
    rcx = v5918;

    // 0x140c11ddc: shr rcx, 0x3c
    rcx = t5;

    // 0x140c11de0: mov rax, rdi
    rax = v5918;

    // 0x140c11de3: shr rax, 0x20
    rax = t6;

    // 0x140c11de7: shr rax, cl
    rax = t7;

    // 0x140c11ded: mov rdx, r10
    rdx = v5947;

    // 0x140c11df7: xor rax, rdi
    rax = t8;

    // 0x140c11dfa: imul rax, rsi
    rax = t9;

    // 0x140c11e08: mov rdi, r13
    rdi = v5268;

    // 0x140c11e0b: mov rbx, r13
    rbx = v5268;

    // 0x140c11e0e: xor rdi, rsi
    rdi = t10;

    // 0x140c11e11: imul rdi, rsi
    rdi = t11;

    // 0x140c11e15: mov rcx, rdi
    rcx = v5991;

    // 0x140c11e18: shr rcx, 0x3c
    rcx = t12;

    // 0x140c11e1c: mov r10, rdi
    r10 = v5991;

    // 0x140c11e1f: shr r10, 0x20
    r10 = t13;

    // 0x140c11e23: shr r10, cl
    r10 = t14;

    // 0x140c11e26: xor r10, rdi
    r10 = t15;

    // 0x140c11e29: imul r10, rsi
    r10 = t16;

    // 0x140c11e45: sub r8, r14
    r8 = v6055;

    // 0x140c11e48: imul r8, rcx
    r8 = v6057;

    // 0x140c11e4c: xor rax, r10
    rax = t17;

    // 0x140c11e5c: sete r13b
    r13 = t18;

    // 0x140c11e6e: mov rsi, rbx
    rsi = v5982;

    // 0x140c11e71: xor rsi, rax
    rsi = t19;

    // 0x140c11e74: imul rsi, rax
    rsi = t20;

    // 0x140c11e78: mov rcx, rsi
    rcx = v6103;

    // 0x140c11e7b: shr rcx, 0x3c
    rcx = t21;

    // 0x140c11e7f: mov rdi, rsi
    rdi = v6103;

    // 0x140c11e82: shr rdi, 0x20
    rdi = t22;

    // 0x140c11e86: shr rdi, cl
    rdi = t23;

    // 0x140c11e93: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3061;

    // 0x140c11e9a: mov r15, qword ptr [rbp - 0x58]
    r15 = v4264;

    // 0x140c11ea2: xor rdi, rsi
    rdi = t24;

    // 0x140c11ea5: imul rdi, rax
    rdi = t25;

    // 0x140c11ea9: xor rdi, r10
    rdi = t26;

    // 0x140c11ebb: sete dl
    rdx = t27;

    // 0x140c11ece: mov rdi, rbx
    rdi = v5982;

    // 0x140c11ed1: xor rdi, rax
    rdi = t28;

    // 0x140c11ed4: imul rdi, rax
    rdi = t29;

    // 0x140c11ed8: mov rcx, rdi
    rcx = v6204;

    // 0x140c11edb: shr rcx, 0x3c
    rcx = t30;

    // 0x140c11edf: mov r9, rdi
    r9 = v6204;

    // 0x140c11ee2: shr r9, 0x20
    r9 = t31;

    // 0x140c11ee6: shr r9, cl
    r9 = t32;

    // 0x140c11ee9: mov r15, qword ptr [rbp - 0x28]
    r15 = v4324;

    // 0x140c11eed: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4354;

    // 0x140c11ef1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4493;

    // 0x140c11efc: xor r9, rdi
    r9 = t33;

    // 0x140c11eff: imul r9, rax
    r9 = t34;

    // 0x140c11f03: mov eax, r13d
    rax = t35;

    // 0x140c11f06: and al, dl
    rax = t36;

    // 0x140c11f08: and al, r11b
    rax = t37;

    // 0x140c11f0b: xor r9, r10
    r9 = t38;

    // 0x140c11f1d: sete dl
    rdx = t39;

    // 0x140c11f20: mov esi, edx
    rsi = t40;

    // 0x140c11f32: mov r11, rbx
    r11 = v5982;

    // 0x140c11f35: xor r11, r9
    r11 = t41;

    // 0x140c11f38: imul r11, r9
    r11 = t42;

    // 0x140c11f3c: mov rcx, r11
    rcx = v6325;

    // 0x140c11f3f: shr rcx, 0x3c
    rcx = t43;

    // 0x140c11f43: mov rbx, r11
    rbx = v6325;

    // 0x140c11f46: shr rbx, 0x20
    rbx = t44;

    // 0x140c11f4a: shr rbx, cl
    rbx = t45;

    // 0x140c11f4d: xor rbx, r11
    rbx = t46;

    // 0x140c11f50: imul rbx, r9
    rbx = t47;

    // 0x140c11f54: xor rbx, r10
    rbx = t48;

    // 0x140c11f5e: add r8, r14
    r8 = v6065;

    // 0x140c11f61: mov rcx, rbx
    rcx = v6365;

    // 0x140c11f64: sub rcx, r8
    rcx = t49;

    // 0x140c11f71: add rdx, rcx
    rdx = t50;

    // 0x140c11f74: movzx eax, al
    rax = t51;

    // 0x140c11f77: and eax, esi
    rax = t52;

    // 0x140c11f7d: imul rdx, rax
    rdx = t53;

    // 0x140c11f81: add rdx, r8
    rdx = t54;

    // 0x140c11f8e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3087;

    // 0x140c11f92: mov r9, rbx
    r9 = v6448;

    // 0x140c11f95: xor r9, rax
    r9 = t55;

    // 0x140c11f98: imul r9, rax
    r9 = t56;

    // 0x140c11f9c: mov rcx, r9
    rcx = v6459;

    // 0x140c11f9f: shr rcx, 0x3c
    rcx = t57;

    // 0x140c11fa3: mov r8, r9
    r8 = v6459;

    // 0x140c11fa6: shr r8, 0x20
    r8 = t58;

    // 0x140c11faa: shr r8, cl
    r8 = t59;

    // 0x140c11fad: xor r8, r9
    r8 = t60;

    // 0x140c11fba: mov r11, rbx
    r11 = v6448;

    // 0x140c11fbd: xor r11, r10
    r11 = t61;

    // 0x140c11fc0: imul r11, r10
    r11 = t62;

    // 0x140c11fc4: mov rcx, r11
    rcx = v6506;

    // 0x140c11fc7: shr rcx, 0x3c
    rcx = t63;

    // 0x140c11fcb: mov r9, r11
    r9 = v6506;

    // 0x140c11fce: shr r9, 0x20
    r9 = t64;

    // 0x140c11fd2: shr r9, cl
    r9 = t65;

    // 0x140c11fd5: imul r8, rax
    r8 = t66;

    // 0x140c11fd9: xor r9, r11
    r9 = t67;

    // 0x140c11fdc: imul r9, r10
    r9 = t68;

    // 0x140c11fe0: xor r9, r8
    r9 = t69;

    // 0x140c11fed: mov r10, rbx
    r10 = v6448;

    // 0x140c11ff0: mov rsi, rbx
    rsi = v6448;

    // 0x140c11ff3: xor r10, rax
    r10 = t70;

    // 0x140c11ff6: imul r10, rax
    r10 = t71;

    // 0x140c11ffa: mov rcx, r10
    rcx = v6570;

    // 0x140c11ffd: shr rcx, 0x3c
    rcx = t72;

    // 0x140c12001: mov r11, r10
    r11 = v6570;

    // 0x140c12004: shr r11, 0x20
    r11 = t73;

    // 0x140c12008: shr r11, cl
    r11 = t74;

    // 0x140c12015: xor rcx, r9
    rcx = t75;

    // 0x140c12018: xor r11, r10
    r11 = t76;

    // 0x140c1201b: imul r11, rax
    r11 = t77;

    // 0x140c1201f: xor r11, r8
    r11 = t78;

    // 0x140c1202c: xor rax, r11
    rax = t79;

    // 0x140c12032: mov r14, qword ptr [rbp - 0x38]
    r14 = v3761;

    // 0x140c12043: sub r10, rdx
    r10 = t80;

    // 0x140c12051: or rax, rcx
    rax = t81;

    // 0x140c12054: sete al
    rax = t82;

    // 0x140c12061: mov r11, rsi
    r11 = v6561;

    // 0x140c12064: xor r11, r9
    r11 = t83;

    // 0x140c12067: imul r11, r9
    r11 = t84;

    // 0x140c1206b: mov rcx, r11
    rcx = v6693;

    // 0x140c1206e: shr rcx, 0x3c
    rcx = t85;

    // 0x140c12072: mov rbx, r11
    rbx = v6693;

    // 0x140c12075: shr rbx, 0x20
    rbx = t86;

    // 0x140c12079: shr rbx, cl
    rbx = t87;

    // 0x140c12086: mov r12, qword ptr [rbp - 0x18]
    r12 = v4414;

    // 0x140c1208e: xor rbx, r11
    rbx = t88;

    // 0x140c12091: imul rbx, r9
    rbx = t89;

    // 0x140c12095: and al, r14b
    rax = t90;

    // 0x140c12098: xor rbx, r8
    rbx = t91;

    // 0x140c120ad: sete cl
    rcx = t92;

    // 0x140c120b5: mov rdi, rcx
    rdi = v6778;

    // 0x140c120c6: mov r9, rsi
    r9 = v6561;

    // 0x140c120c9: xor r9, rax
    r9 = t93;

    // 0x140c120cc: imul r9, rax
    r9 = t94;

    // 0x140c120d0: mov rcx, r9
    rcx = v6809;

    // 0x140c120d3: shr rcx, 0x3c
    rcx = t95;

    // 0x140c120d7: mov r11, r9
    r11 = v6809;

    // 0x140c120da: shr r11, 0x20
    r11 = t96;

    // 0x140c120de: shr r11, cl
    r11 = t97;

    // 0x140c120e1: xor r11, r9
    r11 = t98;

    // 0x140c120e4: imul r11, rax
    r11 = t99;

    // 0x140c120e8: xor r11, r8
    r11 = t100;

    // 0x140c120f2: mov rax, r11
    rax = v6849;

    // 0x140c120fc: sub rax, rdx
    rax = t101;

    // 0x140c120ff: sub rax, r10
    rax = v6880;

    // 0x140c1210c: add r8, rax
    r8 = t102;

    // 0x140c12119: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3517;

    // 0x140c12120: mov r9, rbx
    r9 = v6908;

    // 0x140c1212a: mov rcx, r9
    rcx = v6919;

    // 0x140c12131: mov r13, r9
    r13 = v6919;

    // 0x140c12148: mov r11, rbx
    r11 = v6908;

    // 0x140c1214b: mov r15, rbx
    r15 = v6908;

    // 0x140c12155: mov rcx, r11
    rcx = v6968;

    // 0x140c1215c: mov rbx, r11
    rbx = v6968;

    // 0x140c12175: mov rax, qword ptr [rbp - 0x50]
    rax = v2846;

    // 0x140c12179: mov r12, qword ptr [rbp - 0x30]
    r12 = v2865;

    // 0x140c12184: add rdi, rdx
    rdi = v6438;

    // 0x140c12191: sub r14, rdi
    r14 = t103;

    // 0x140c121d2: mov r11, r15
    r11 = v6959;

    // 0x140c121dc: mov rcx, r11
    rcx = v7107;

    // 0x140c121e3: mov rbx, r11
    rbx = v7107;

    // 0x140c121f7: mov rax, qword ptr [rbp - 0xb8]
    rax = v4474;

    // 0x140c12219: sete dl
    rdx = t104;

    // 0x140c12229: mov rax, r15
    rax = v6959;

    // 0x140c1222c: mov r11, r15
    r11 = v6959;

    // 0x140c12236: mov rcx, r11
    rcx = v7206;

    // 0x140c1223d: mov r15, r11
    r15 = v7206;

    // 0x140c12251: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4605;

    // 0x140c1228d: mov r15, rax
    r15 = v7195;

    // 0x140c12297: mov rcx, r15
    rcx = v7322;

    // 0x140c1229e: mov rax, r15
    rax = v7322;

    // 0x140c122b2: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4665;

    // 0x140c122ce: mov rcx, rax
    rcx = v7385;

    // 0x140c122d1: sub rcx, qword ptr [rbp - 0x98]
    rcx = t105;

    // 0x140c122d8: sub rcx, r10
    rcx = v7405;

    // 0x140c122db: sub rcx, r8
    rcx = v7413;

    // 0x140c122de: sub rcx, r14
    rcx = v7421;

    // 0x140c122eb: add rdx, rcx
    rdx = t106;

    // 0x140c122ee: add rdi, qword ptr [rbp - 0x150]
    rdi = t107;

    // 0x140c122f5: add rdi, r14
    rdi = v7447;

    // 0x140c122ff: mov r10, qword ptr [rbp - 0x50]
    r10 = v2846;

    // 0x140c1230c: mov r13, qword ptr [rbp - 0x110]
    r13 = v3571;

    // 0x140c12313: mov r8, r13
    r8 = v7491;

    // 0x140c1231d: add rdi, rdx
    rdi = v7455;

    // 0x140c12327: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x140c1232b: sub rcx, r8
    rcx = t108;

    // 0x140c1232e: mov r15, qword ptr [rbp - 0x108]
    r15 = v5947;

    // 0x140c12335: mov rdx, r15
    rdx = v7535;

    // 0x140c1233c: mov rdi, rcx
    rdi = v7527;

    // 0x140c1233f: mov r9, qword ptr [rbp - 0x10]
    r9 = v2981;

    // 0x140c12343: sub r9, r8
    r9 = t109;

    // 0x140c12346: lea rcx, [rdx + r8]
    rcx = v7495;

    // 0x140c1234a: sub r9, rdx
    r9 = v7547;

    // 0x140c1234d: sub rdi, rdx
    rdi = v7543;

    // 0x140c12350: mov r11, qword ptr [rbp - 0x70]
    r11 = v6037;

    // 0x140c12354: imul r9, r11
    r9 = v7557;

    // 0x140c12358: add rcx, r9
    rcx = t110;

    // 0x140c1235b: sub rdi, r9
    rdi = t111;

    // 0x140c1235e: mov r9, qword ptr [rbp - 0x28]
    r9 = v6778;

    // 0x140c12362: mov rdx, r9
    rdx = v7595;

    // 0x140c12365: or rdx, qword ptr [rbp - 0x60]
    rdx = v6416;

    // 0x140c12370: mov r8, qword ptr [rbp - 0x18]
    r8 = v7047;

    // 0x140c12374: or r8, qword ptr [rbp - 0x58]
    r8 = v6656;

    // 0x140c12378: or r8, rdx
    r8 = v7599;

    // 0x140c1237b: or r8, rbx
    r8 = v7626;

    // 0x140c12385: imul rdi, r8
    rdi = t112;

    // 0x140c12389: mov r14, r8
    r14 = v7633;

    // 0x140c12393: add rdi, rcx
    rdi = t113;

    // 0x140c1239d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3761;

    // 0x140c123a1: mov r8, qword ptr [rbp - 0x30]
    r8 = v2865;

    // 0x140c123a8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3374;

    // 0x140c123ae: mov eax, dword ptr [rbp - 0xfc]
    rax = t114;

    // 0x140c123b4: and al, cl
    rax = t115;

    // 0x140c123b6: and al, byte ptr [rbp - 2]
    rax = t116;

    // 0x140c123b9: movzx ecx, al
    rcx = t117;

    // 0x140c123bc: mov eax, dword ptr [rbp - 0x100]
    rax = t118;

    // 0x140c123c2: and eax, ecx
    rax = t119;

    // 0x140c123c7: mov rdi, r10
    rdi = v7472;

    // 0x140c123cc: or eax, ecx
    rax = t120;

    // 0x140c123db: or eax, r9d
    rax = t120;

    // 0x140c123de: mov r8, r9
    r8 = v7595;

    // 0x140c123e1: or esi, eax
    rsi = t120;

    // 0x140c123ed: imul rcx, rsi
    rcx = t121;

    // 0x140c123fb: mov rax, rsi
    rax = v7790;

    // 0x140c123fe: mul rdx
    rax = t122;
    rdx = t123;

    // 0x140c12401: add rdx, rcx
    rdx = t124;

    // 0x140c1240e: add rax, rcx
    rax = t125;

    // 0x140c1241b: adc rcx, rdx
    rcx = t126;

    // 0x140c1241e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2831;

    // 0x140c12429: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2818;

    // 0x140c1243e: add rdx, rsi
    rdx = v7848;

    // 0x140c12441: add rdx, rcx
    rdx = v7842;

    // 0x140c12469: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3061;

    // 0x140c12470: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2938;

    // 0x140c12477: sub rsi, rdx
    rsi = t127;

    // 0x140c1247a: mov rax, r15
    rax = v7535;

    // 0x140c12481: sub rcx, rdx
    rcx = t128;

    // 0x140c12484: sub rcx, rax
    rcx = v7943;

    // 0x140c12487: sub rsi, rax
    rsi = v7929;

    // 0x140c1248a: add rax, rdx
    rax = v7925;

    // 0x140c1248d: mov r9, r11
    r9 = v7573;

    // 0x140c12490: imul rcx, r11
    rcx = v7951;

    // 0x140c12494: add rax, rcx
    rax = t129;

    // 0x140c12497: sub rsi, rcx
    rsi = t130;

    // 0x140c1249a: imul rsi, r14
    rsi = t131;

    // 0x140c1249e: add rsi, rax
    rsi = t132;

    // 0x140c124a8: mov rax, qword ptr [rbp - 0xe8]
    rax = v3543;

    // 0x140c124af: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2955;

    // 0x140c124b6: mov r10, qword ptr [rbp - 0x18]
    r10 = v7047;

    // 0x140c124ba: or r10, rbx
    r10 = v7465;

    // 0x140c124c1: add rax, rcx
    rax = v8022;

    // 0x140c124cb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3087;

    // 0x140c124cf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2968;

    // 0x140c124d6: sub rcx, rdx
    rcx = t133;

    // 0x140c124d9: mov rax, r8
    rax = v7788;

    // 0x140c124dc: mov r11, r8
    r11 = v7788;

    // 0x140c124df: mov r12, qword ptr [rbp - 0x58]
    r12 = v6656;

    // 0x140c124e3: or rax, r12
    rax = v8080;

    // 0x140c124ea: mov rsi, r13
    rsi = v7491;

    // 0x140c124ed: sub rsi, rdx
    rsi = t134;

    // 0x140c124f0: add rdx, rcx
    rdx = v8066;

    // 0x140c124f3: sub rsi, rcx
    rsi = v8095;

    // 0x140c124fa: add rsi, rdx
    rsi = v8103;

    // 0x140c1250a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2981;

    // 0x140c1250e: mov edx, r8d
    rdx = t135;

    // 0x140c12511: and edx, r14d
    rdx = t136;

    // 0x140c12514: lea ecx, [r8 + 0x498]
    rcx = t137;

    // 0x140c1251b: and ecx, r14d
    rcx = t138;

    // 0x140c1251e: mov rsi, r8
    rsi = v8144;

    // 0x140c12521: shr rsi, 0x15
    rsi = t139;

    // 0x140c12525: mov edi, esi
    rdi = t140;

    // 0x140c12527: and edi, r14d
    rdi = t141;

    // 0x140c1252c: adc esi, 0
    rsi = t142;

    // 0x140c12539: mov rbx, qword ptr [rbp - 0x160]
    rbx = v4727;

    // 0x140c12544: mov edx, esi
    rdx = t142;

    // 0x140c12546: shl rsi, 0x15
    rsi = t143;

    // 0x140c1254a: or rcx, rsi
    rcx = t144;

    // 0x140c1254d: and edx, r14d
    rdx = t145;

    // 0x140c12550: mov rsi, r8
    rsi = v8144;

    // 0x140c12553: shr rsi, 0x2a
    rsi = t146;

    // 0x140c12557: mov ebx, esi
    rbx = t147;

    // 0x140c12559: and ebx, r14d
    rbx = t148;

    // 0x140c1255e: adc esi, 0
    rsi = t149;

    // 0x140c12561: mov edx, esi
    rdx = t149;

    // 0x140c12563: shl rsi, 0x2a
    rsi = t150;

    // 0x140c12571: and rcx, rdi
    rcx = t151;

    // 0x140c12574: or rcx, rsi
    rcx = t152;

    // 0x140c12577: and edx, r14d
    rdx = t153;

    // 0x140c1257a: mov rsi, r8
    rsi = v8144;

    // 0x140c1257d: shr rsi, 0x3f
    rsi = t154;

    // 0x140c12583: seta dl
    rdx = t155;

    // 0x140c12586: xor dl, sil
    rdx = t156;

    // 0x140c12589: movzx edx, dl
    rdx = t157;

    // 0x140c1258c: shl rdx, 0x3f
    rdx = t158;

    // 0x140c12590: btr rcx, 0x3f
    rcx = t159;

    // 0x140c12595: or rcx, rdx
    rcx = t160;

    // 0x140c12598: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6416;

    // 0x140c1259c: or rdx, r9
    rdx = t161;

    // 0x140c1259f: or rdx, r15
    rdx = v8371;

    // 0x140c125a2: mov rsi, r8
    rsi = v8144;

    // 0x140c125a5: sub rsi, rcx
    rsi = t162;

    // 0x140c125a8: imul rsi, rdx
    rsi = t163;

    // 0x140c125ac: add rsi, rcx
    rsi = t164;

    // 0x140c125af: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x140c125b3: sub rcx, rsi
    rcx = t165;

    // 0x140c125ba: mov rax, qword ptr [rbp - 0xd0]
    rax = v3530;

    // 0x140c125c1: sub rax, rsi
    rax = t166;

    // 0x140c125c4: sub rax, rcx
    rax = v8423;

    // 0x140c125c7: add rcx, rsi
    rcx = v8399;

    // 0x140c125ca: mov rsi, r10
    rsi = v8034;

    // 0x140c125d5: add rcx, rax
    rcx = v8439;

    // 0x140c125e6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2844;

    // 0x140c1260d: sub rax, rcx
    rax = v8507;

    // 0x140c12621: add r10, rcx
    r10 = v8501;

    // 0x140c12624: lea rax, [r10 + rdx]
    rax = v8485;

    // 0x140c1262f: add r10, rax
    r10 = v8544;

    // 0x140c12635: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3074;

    // 0x140c1263c: or eax, ecx
    rax = t167;

    // 0x140c1263e: lea edx, [rcx + r13]
    rdx = t168;

    // 0x140c12642: mov ebx, edx
    rbx = t168;

    // 0x140c12644: sub edx, eax
    rdx = t169;

    // 0x140c12649: mov r12, r13
    r12 = v7491;

    // 0x140c12653: and ebx, eax
    rbx = t170;

    // 0x140c12655: and edx, eax
    rdx = t171;

    // 0x140c1265d: mov r15, rdx
    r15 = v8614;

    // 0x140c12660: mov r14, rcx
    r14 = v8568;

    // 0x140c12663: shr rcx, 0x15
    rcx = t172;

    // 0x140c12667: mov rax, r13
    rax = v7491;

    // 0x140c12673: lea r9d, [rax + rcx]
    r9 = t173;

    // 0x140c12677: or eax, ecx
    rax = t174;

    // 0x140c1267e: seta r8b
    r8 = t175;

    // 0x140c12687: seta sil
    rsi = t176;

    // 0x140c1268e: add r9d, r8d
    r9 = t177;

    // 0x140c12691: mov ebx, r9d
    rbx = t177;

    // 0x140c12694: sub r9d, eax
    r9 = t178;

    // 0x140c12697: sub r9d, esi
    r9 = t179;

    // 0x140c1269a: mov r11d, r9d
    r11 = t179;

    // 0x140c1269d: shl r9, 0x15
    r9 = t180;

    // 0x140c126a1: or r15, r9
    r15 = t181;

    // 0x140c126ad: and ebx, esi
    rbx = t182;

    // 0x140c126af: and r11d, esi
    r11 = t183;

    // 0x140c126b2: shr r14, 0x2a
    r14 = t184;

    // 0x140c126c6: lea edi, [r14 + r13]
    rdi = t185;

    // 0x140c126ca: or r13d, r14d
    r13 = t186;

    // 0x140c126d2: seta r14b
    r14 = t187;

    // 0x140c126e0: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4873;

    // 0x140c126e7: mov r15, qword ptr [rbp - 0x158]
    r15 = v5448;

    // 0x140c126f9: add ecx, r8d
    rcx = t188;

    // 0x140c12704: sete sil
    rsi = t189;

    // 0x140c12708: mov edx, esi
    rdx = t190;

    // 0x140c1270a: and edx, r8d
    rdx = t191;

    // 0x140c1270d: or edx, r14d
    rdx = t192;

    // 0x140c12716: seta r15b
    r15 = t193;

    // 0x140c1271a: mov r8d, dword ptr [rbp - 0x38]
    r8 = t194;

    // 0x140c1271e: add eax, r8d
    rax = t195;

    // 0x140c12721: neg eax
    rax = t196;

    // 0x140c1272b: sete r9b
    r9 = t197;

    // 0x140c12739: mov rax, qword ptr [rbp - 0x10]
    rax = v8742;

    // 0x140c1273d: and rax, rcx
    rax = t198;

    // 0x140c12740: mov ebx, r9d
    rbx = t199;

    // 0x140c12743: and ebx, r8d
    rbx = t200;

    // 0x140c12746: or ebx, r15d
    rbx = t201;

    // 0x140c12749: add edi, edx
    rdi = t202;

    // 0x140c1274b: mov r8d, edi
    r8 = t202;

    // 0x140c12754: and r8d, r11d
    r8 = t203;

    // 0x140c12757: sub edi, r13d
    rdi = t204;

    // 0x140c1275a: sub edi, ebx
    rdi = t205;

    // 0x140c1275c: and r11d, edi
    r11 = t206;

    // 0x140c1275f: shl rdi, 0x2a
    rdi = t207;

    // 0x140c12763: or rax, rdi
    rax = t208;

    // 0x140c12766: mov rdi, rax
    rdi = v9053;

    // 0x140c1276d: mov rax, qword ptr [rbp - 0x90]
    rax = v3074;

    // 0x140c12774: shr rax, 0x3f
    rax = t209;

    // 0x140c12778: mov ecx, eax
    rcx = t210;

    // 0x140c1277a: xor cl, r12b
    rcx = t211;

    // 0x140c1277d: or al, r12b
    rax = v9071;

    // 0x140c12780: xor al, cl
    rax = t212;

    // 0x140c12794: mov r12, qword ptr [rbp - 0x168]
    r12 = v5506;

    // 0x140c127a0: and sil, byte ptr [rbp - 0xd0]
    rsi = t213;

    // 0x140c127a7: or r14b, sil
    r14 = t214;

    // 0x140c127aa: add edx, dword ptr [rbp - 0x20]
    rdx = t215;

    // 0x140c127b3: sete cl
    rcx = t216;

    // 0x140c127b6: and cl, r14b
    rcx = t217;

    // 0x140c127b9: or cl, byte ptr [rbp - 0x10]
    rcx = t218;

    // 0x140c127bc: xor cl, al
    rcx = t219;

    // 0x140c127cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v7506;

    // 0x140c127d2: lea rdx, [rdx + rax + 0x588d6]
    rdx = t220;

    // 0x140c127de: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x140c127e9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7668;

    // 0x140c127f5: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7876;

    // 0x140c12801: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7852;

    // 0x140c1280d: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8001;

    // 0x140c12819: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8045;

    // 0x140c12825: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8123;

    // 0x140c12831: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8464;

    // 0x140c12845: seta al
    rax = t221;

    // 0x140c12848: and r9b, byte ptr [rbp - 0x38]
    r9 = t222;

    // 0x140c1284c: or r15b, r9b
    r15 = t223;

    // 0x140c1284f: add ebx, r13d
    rbx = t224;

    // 0x140c12852: neg ebx
    rbx = t225;

    // 0x140c1285a: sete dl
    rdx = t226;

    // 0x140c1285d: and dl, r15b
    rdx = t227;

    // 0x140c12860: or dl, al
    rdx = t228;

    // 0x140c12862: xor dl, cl
    rdx = t229;

    // 0x140c12864: movzx eax, dl
    rax = t230;

    // 0x140c12867: shl rax, 0x3f
    rax = t231;

    // 0x140c1286b: mov rdx, rdi
    rdx = v9060;

    // 0x140c1286e: btr rdx, 0x3f
    rdx = t232;

    // 0x140c12873: or rdx, rax
    rdx = t233;

    // 0x140c12876: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3087;

    // 0x140c1287a: mov rax, qword ptr [rbp - 0x130]
    rax = v3778;

    // 0x140c12881: sub rdi, rax
    rdi = t234;

    // 0x140c12884: mov r9, qword ptr [rbp - 0x108]
    r9 = v5947;

    // 0x140c1288b: mov rsi, r9
    rsi = v9429;

    // 0x140c12896: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7906;

    // 0x140c1289d: sub rcx, rsi
    rcx = v9450;

    // 0x140c128a0: mov r14, qword ptr [rbp - 0x70]
    r14 = v6037;

    // 0x140c128a4: imul rcx, r14
    rcx = v9458;

    // 0x140c128ac: sub rdi, rsi
    rdi = v9421;

    // 0x140c128af: sub rdi, rcx
    rdi = t235;

    // 0x140c128b2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7633;

    // 0x140c128b9: imul rdi, rcx
    rdi = t236;

    // 0x140c128c1: or rcx, r14
    rcx = t237;

    // 0x140c128c4: or rcx, r9
    rcx = v9516;

    // 0x140c128c7: mov rax, qword ptr [rbp - 0x190]
    rax = v2996;

    // 0x140c128d2: sub rax, rdx
    rax = t238;

    // 0x140c128d5: imul rax, rcx
    rax = t239;

    // 0x140c128d9: add rax, rdx
    rax = t240;

    // 0x140c128ee: mov rax, qword ptr [rbp - 0x128]
    rax = v3009;

    // 0x140c12903: mov rsi, rax
    rsi = v9576;

    // 0x140c12911: mov rax, qword ptr [rbp - 0x180]
    rax = v5337;

    // 0x140c12918: add rax, rsi
    rax = v9601;

    // 0x140c1291b: imul rax, r14
    rax = v9603;

    // 0x140c1291f: add rcx, rax
    rcx = v9611;

    // 0x140c12928: mov r11, qword ptr [rbp - 0x60]
    r11 = v6416;

    // 0x140c1292c: imul rdx, r11
    rdx = t241;

    // 0x140c1293a: mov rax, qword ptr [rbp - 0x40]
    rax = v2844;

    // 0x140c12945: sub rdi, rdx
    rdi = t242;

    // 0x140c12952: add r8, rdi
    r8 = t243;

    // 0x140c12966: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6656;

    // 0x140c12971: sub rdi, rdx
    rdi = t244;

    // 0x140c12974: sub rdi, r8
    rdi = v9710;

    // 0x140c12981: add r10, rdi
    r10 = t245;

    // 0x140c12984: mov rax, qword ptr [rbp - 0x140]
    rax = v3048;

    // 0x140c1298b: mov edi, eax
    rdi = t246;

    // 0x140c1298d: add rdi, rsi
    rdi = t247;

    // 0x140c12990: add rcx, rdx
    rcx = t248;

    // 0x140c12993: sub rdi, rdx
    rdi = t249;

    // 0x140c12996: add rcx, r8
    rcx = v9749;

    // 0x140c12999: sub rdi, r8
    rdi = v9757;

    // 0x140c129a1: add rcx, r10
    rcx = v9765;

    // 0x140c129a4: sub rdi, r10
    rdi = v9773;

    // 0x140c129a7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8034;

    // 0x140c129af: add rdi, rcx
    rdi = v9785;

    // 0x140c129ba: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3022;

    // 0x140c129c1: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3556;

    // 0x140c129c8: sub rdx, rcx
    rdx = t250;

    // 0x140c129cf: add rdx, rcx
    rdx = v9826;

    // 0x140c129da: mov r8, qword ptr [rbp - 0x78]
    r8 = v5767;

    // 0x140c129de: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6365;

    // 0x140c129e5: sub rcx, r8
    rcx = t251;

    // 0x140c129f2: add rdx, rcx
    rdx = t252;

    // 0x140c129f5: imul rdx, r11
    rdx = t253;

    // 0x140c129f9: mov rsi, r9
    rsi = v9429;

    // 0x140c12a22: add r13, r10
    r13 = v9901;

    // 0x140c12a25: imul r13, r14
    r13 = v9903;

    // 0x140c12a2f: imul rcx, r11
    rcx = t254;

    // 0x140c12a37: lea r11, [r8 + rdx]
    r11 = t255;

    // 0x140c12a45: sub rdi, r11
    rdi = t256;

    // 0x140c12a4c: sub r10, rcx
    r10 = t257;

    // 0x140c12a59: add rcx, r10
    rcx = t258;

    // 0x140c12a60: or rbx, r14
    rbx = v9466;

    // 0x140c12a63: or rbx, qword ptr [rbp - 0xb8]
    rbx = t259;

    // 0x140c12a78: imul r12, rax
    r12 = t260;

    // 0x140c12a7c: imul rax, rbx
    rax = t261;

    // 0x140c12a8d: imul r14, rax
    r14 = t262;

    // 0x140c12a91: add r14, r12
    r14 = t263;

    // 0x140c12a94: imul rax, r15
    rax = t264;

    // 0x140c12a98: add rax, qword ptr [rbp - 0x198]
    rax = t265;

    // 0x140c12a9f: mov r8, qword ptr [rbp - 0x18]
    r8 = v8034;

    // 0x140c12aa7: add rax, r14
    rax = v10023;

    // 0x140c12aaa: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x140c12ab9: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3169;

    // 0x140c12ac0: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3061;

    // 0x140c12ac7: sub rax, r14
    rax = t266;

    // 0x140c12ace: add rax, r14
    rax = v10072;

    // 0x140c12ad9: or rbx, r9
    rbx = v9991;

    // 0x140c12adc: mov r15, qword ptr [rbp - 0x90]
    r15 = v3074;

    // 0x140c12ae3: mov r9, qword ptr [rbp - 0x10]
    r9 = v9410;

    // 0x140c12ae7: sub r15, r9
    r15 = t267;

    // 0x140c12aea: imul r15, rbx
    r15 = t268;

    // 0x140c12aee: mov rax, qword ptr [rbp - 0x118]
    rax = v3517;

    // 0x140c12af5: sub rax, r9
    rax = t269;

    // 0x140c12af8: sub rax, r15
    rax = t270;

    // 0x140c12aff: add rax, r15
    rax = v10124;

    // 0x140c12b02: add rax, r9
    rax = t271;

    // 0x140c12b0d: mov r9, qword ptr [rbp - 0x130]
    r9 = v3778;

    // 0x140c12b14: mov rax, qword ptr [rbp - 0x48]
    rax = v9433;

    // 0x140c12b18: add rax, r9
    rax = v10177;

    // 0x140c12b1f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9501;

    // 0x140c12b23: add rbx, rax
    rbx = v10197;

    // 0x140c12b2e: mov r15, qword ptr [rbp - 0x150]
    r15 = v2792;

    // 0x140c12b35: add r11, r15
    r11 = t272;

    // 0x140c12b42: sub rbx, r11
    rbx = t273;

    // 0x140c12b45: sub rbx, rdi
    rbx = v10230;

    // 0x140c12b48: mov rax, r9
    rax = v10177;

    // 0x140c12b4b: sub rax, r11
    rax = t274;

    // 0x140c12b4e: mov r14, qword ptr [rbp - 0x28]
    r14 = v6778;

    // 0x140c12b56: sub rax, rdi
    rax = v10248;

    // 0x140c12b59: sub rax, rbx
    rax = v10262;

    // 0x140c12b5c: mov r9, rax
    r9 = v10270;

    // 0x140c12b69: add rax, r9
    rax = t275;

    // 0x140c12b6c: mov r9, qword ptr [rbp - 0x78]
    r9 = v5767;

    // 0x140c12b73: add r9, rdx
    r9 = t276;

    // 0x140c12b76: add r9, rdi
    r9 = v10300;

    // 0x140c12b79: add r9, rbx
    r9 = v10308;

    // 0x140c12b86: add rdx, r9
    rdx = t277;

    // 0x140c12b8d: add rdx, rax
    rdx = v10326;

    // 0x140c12ba6: mov rdi, r15
    rdi = v10218;

    // 0x140c12bac: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6849;

    // 0x140c12bb3: sub rax, r9
    rax = t278;

    // 0x140c12bc0: add rdx, rax
    rdx = t279;

    // 0x140c12bc3: add r9, r15
    r9 = t280;

    // 0x140c12bd0: add rax, r9
    rax = t281;

    // 0x140c12bd7: add rax, rdx
    rax = v10406;

    // 0x140c12bfb: mov r9, qword ptr [rbp - 0x138]
    r9 = v3442;

    // 0x140c12c12: add rdx, rax
    rdx = v10463;

    // 0x140c12c1d: sub r10, rcx
    r10 = v9962;

    // 0x140c12c2a: add rax, r10
    rax = t282;

    // 0x140c12c31: sub r10, rax
    r10 = v10490;

    // 0x140c12c3e: add rdx, r10
    rdx = t283;

    // 0x140c12c45: add rsi, r9
    rsi = v10451;

    // 0x140c12c4b: add rsi, qword ptr [rbp - 0x40]
    rsi = t284;

    // 0x140c12c4f: add rsi, rcx
    rsi = v10550;

    // 0x140c12c52: add rsi, rax
    rsi = v10558;

    // 0x140c12c55: add rsi, rdx
    rsi = v10566;

    // 0x140c12c62: add rax, rsi
    rax = t285;

    // 0x140c12c65: add rax, qword ptr [rbp - 0x20]
    rax = t286;

    // 0x140c12c70: pop rbp
    rbp = v2057;

    // 0x1404421ca: mov rsp, r12
    rsp = v10057;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9228;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9267;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9280;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9293;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9306;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9555;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9807;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9842;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10049;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10086;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10158;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10199;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404421da: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x14041e99d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141324cad: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141324cbe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c11307: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c11316: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf6;
    *(uint8_t*)0x7fff001fece6 = 0xb3;
    *(uint8_t*)0x7fff001fece5 = 0x3a;
    *(uint8_t*)0x7fff001fece4 = 0x2b;
    *(uint8_t*)0x7fff001fece3 = 0x52;
    *(uint8_t*)0x7fff001fece2 = 0x88;
    *(uint8_t*)0x7fff001fece1 = 0x1c;
    *(uint64_t*)0x7fff001fece0 = v2792;

    // 0x140c11322: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t371;
    *(uint8_t*)0x7fff001fedee = t372;
    *(uint8_t*)0x7fff001feded = t373;
    *(uint8_t*)0x7fff001fedec = t374;
    *(uint8_t*)0x7fff001fedeb = t375;
    *(uint8_t*)0x7fff001fedea = t376;
    *(uint8_t*)0x7fff001fede9 = t377;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140c1132b: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x140c11337: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x140c1135b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf59c90aa194ed734;

    // 0x140c1137c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x140c113b2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t378;
    *(uint8_t*)0x7fff001fed3e = t379;
    *(uint8_t*)0x7fff001fed3d = t380;
    *(uint8_t*)0x7fff001fed3c = t381;
    *(uint8_t*)0x7fff001fed3b = t382;
    *(uint8_t*)0x7fff001fed3a = t383;
    *(uint8_t*)0x7fff001fed39 = t384;
    *(uint64_t*)0x7fff001fed38 = v2938;

    // 0x140c113c2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2955;

    // 0x140c113cb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t385;
    *(uint8_t*)0x7fff001fedae = t386;
    *(uint8_t*)0x7fff001fedad = t387;
    *(uint8_t*)0x7fff001fedac = t388;
    *(uint8_t*)0x7fff001fedab = t389;
    *(uint8_t*)0x7fff001fedaa = t390;
    *(uint8_t*)0x7fff001feda9 = t391;
    *(uint64_t*)0x7fff001feda8 = v2968;

    // 0x140c113da: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
    *(uint64_t*)0x7fff001fee20 = v2981;

    // 0x140c113ee: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t399;
    *(uint8_t*)0x7fff001feca6 = t400;
    *(uint8_t*)0x7fff001feca5 = t401;
    *(uint8_t*)0x7fff001feca4 = t402;
    *(uint8_t*)0x7fff001feca3 = t403;
    *(uint8_t*)0x7fff001feca2 = t404;
    *(uint8_t*)0x7fff001feca1 = t405;
    *(uint64_t*)0x7fff001feca0 = v2996;

    // 0x140c113fd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3009;

    // 0x140c1140c: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t406;
    *(uint8_t*)0x7fff001fecee = t407;
    *(uint8_t*)0x7fff001feced = t408;
    *(uint8_t*)0x7fff001fecec = t409;
    *(uint8_t*)0x7fff001feceb = t410;
    *(uint8_t*)0x7fff001fecea = t411;
    *(uint8_t*)0x7fff001fece9 = t412;
    *(uint64_t*)0x7fff001fece8 = v3022;

    // 0x140c1141b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v3035;

    // 0x140c11427: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t420;
    *(uint8_t*)0x7fff001fecf6 = t421;
    *(uint8_t*)0x7fff001fecf5 = t422;
    *(uint8_t*)0x7fff001fecf4 = t423;
    *(uint8_t*)0x7fff001fecf3 = t424;
    *(uint8_t*)0x7fff001fecf2 = t425;
    *(uint8_t*)0x7fff001fecf1 = t426;
    *(uint64_t*)0x7fff001fecf0 = v3048;

    // 0x140c11436: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v3061;

    // 0x140c11445: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t434;
    *(uint8_t*)0x7fff001feda6 = t435;
    *(uint8_t*)0x7fff001feda5 = t436;
    *(uint8_t*)0x7fff001feda4 = t437;
    *(uint8_t*)0x7fff001feda3 = t438;
    *(uint8_t*)0x7fff001feda2 = t439;
    *(uint8_t*)0x7fff001feda1 = t440;
    *(uint64_t*)0x7fff001feda0 = v3074;

    // 0x140c11454: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t441;
    *(uint8_t*)0x7fff001fedce = t442;
    *(uint8_t*)0x7fff001fedcd = t443;
    *(uint8_t*)0x7fff001fedcc = t444;
    *(uint8_t*)0x7fff001fedcb = t445;
    *(uint8_t*)0x7fff001fedca = t446;
    *(uint8_t*)0x7fff001fedc9 = t447;
    *(uint64_t*)0x7fff001fedc8 = v3087;

    // 0x140c11458: mov qword ptr [rcx + rbx], rsi
    *(uint64_t*)0x7fff001fec80 = v2930;

    // 0x140c1149e: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x1d;
    *(uint8_t*)0x7fff001fec96 = 0xf;
    *(uint8_t*)0x7fff001fec95 = 0xa7;
    *(uint8_t*)0x7fff001fec94 = 0xe2;
    *(uint8_t*)0x7fff001fec93 = 0xb9;
    *(uint8_t*)0x7fff001fec92 = 0xce;
    *(uint8_t*)0x7fff001fec91 = 0xb4;
    *(uint64_t*)0x7fff001fec90 = v3169;

    // 0x140c114be: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t448;
    *(uint8_t*)0x7fff001fec9e = t449;
    *(uint8_t*)0x7fff001fec9d = t450;
    *(uint8_t*)0x7fff001fec9c = t451;
    *(uint8_t*)0x7fff001fec9b = t452;
    *(uint8_t*)0x7fff001fec9a = t453;
    *(uint8_t*)0x7fff001fec99 = t454;
    *(uint64_t*)0x7fff001fec98 = v3194;

    // 0x140c11539: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x140c11566: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x836f247f01f650c;

    // 0x140c1156c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3374;

    // 0x140c11579: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3389;

    // 0x140c115d2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x1d;
    *(uint8_t*)0x7fff001fed1e = 0xf;
    *(uint8_t*)0x7fff001fed1d = 0xa7;
    *(uint8_t*)0x7fff001fed1c = 0xe2;
    *(uint8_t*)0x7fff001fed1b = 0xb9;
    *(uint8_t*)0x7fff001fed1a = 0xce;
    *(uint8_t*)0x7fff001fed19 = 0xb4;
    *(uint64_t*)0x7fff001fed18 = v3517;

    // 0x140c115dd: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x1d;
    *(uint8_t*)0x7fff001fed66 = 0xf;
    *(uint8_t*)0x7fff001fed65 = 0xa7;
    *(uint8_t*)0x7fff001fed64 = 0xe2;
    *(uint64_t*)0x7fff001fed60 = v3530;

    // 0x140c115e8: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v3543;

    // 0x140c115f3: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x1d;
    *(uint8_t*)0x7fff001fecae = 0xf;
    *(uint8_t*)0x7fff001fecad = 0xa7;
    *(uint8_t*)0x7fff001fecac = 0xe2;
    *(uint8_t*)0x7fff001fecab = 0xb9;
    *(uint8_t*)0x7fff001fecaa = 0xce;
    *(uint8_t*)0x7fff001feca9 = 0xb4;
    *(uint64_t*)0x7fff001feca8 = v3556;

    // 0x140c11608: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x1d;
    *(uint8_t*)0x7fff001fed26 = 0xf;
    *(uint8_t*)0x7fff001fed25 = 0xa7;
    *(uint8_t*)0x7fff001fed24 = 0xe2;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0xce;
    *(uint8_t*)0x7fff001fed21 = 0xb4;
    *(uint64_t*)0x7fff001fed20 = v3571;

    // 0x140c11660: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3442;

    // 0x140c116a7: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfc1a5d32c76a6062;

    // 0x140c116b0: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3761;

    // 0x140c116c2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x1d;
    *(uint8_t*)0x7fff001fed06 = 0xf;
    *(uint8_t*)0x7fff001fed05 = 0xa7;
    *(uint8_t*)0x7fff001fed04 = 0xe2;
    *(uint8_t*)0x7fff001fed03 = 0xb9;
    *(uint8_t*)0x7fff001fed02 = 0xce;
    *(uint8_t*)0x7fff001fed01 = 0xb4;
    *(uint64_t*)0x7fff001fed00 = v3778;

    // 0x140c116d3: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfc1a5d32c76a6061;

    // 0x140c116f8: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fec87 = t455;
    *(uint8_t*)0x7fff001fec86 = t456;
    *(uint8_t*)0x7fff001fec85 = t457;
    *(uint8_t*)0x7fff001fec84 = t458;
    *(uint8_t*)0x7fff001fec83 = t459;
    *(uint8_t*)0x7fff001fec82 = t460;
    *(uint8_t*)0x7fff001fec81 = t461;
    *(uint64_t*)0x7fff001fec80 = v3834;

    // 0x140c11737: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t462;
    *(uint8_t*)0x7fff001fec86 = t463;
    *(uint8_t*)0x7fff001fec85 = t464;
    *(uint8_t*)0x7fff001fec84 = t465;
    *(uint8_t*)0x7fff001fec83 = t466;
    *(uint8_t*)0x7fff001fec82 = t467;
    *(uint8_t*)0x7fff001fec81 = t468;
    *(uint64_t*)0x7fff001fec80 = v3898;

    // 0x140c11776: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t469;
    *(uint8_t*)0x7fff001fec86 = t470;
    *(uint8_t*)0x7fff001fec85 = t471;
    *(uint8_t*)0x7fff001fec84 = t472;
    *(uint8_t*)0x7fff001fec83 = t473;
    *(uint8_t*)0x7fff001fec82 = t474;
    *(uint8_t*)0x7fff001fec81 = t475;
    *(uint64_t*)0x7fff001fec80 = v3962;

    // 0x140c117b2: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec80 = v4026;

    // 0x140c117ee: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t476;
    *(uint8_t*)0x7fff001fec86 = t477;
    *(uint8_t*)0x7fff001fec85 = t478;
    *(uint8_t*)0x7fff001fec84 = t479;
    *(uint8_t*)0x7fff001fec83 = t480;
    *(uint8_t*)0x7fff001fec82 = t481;
    *(uint8_t*)0x7fff001fec81 = t482;
    *(uint64_t*)0x7fff001fec80 = v4090;

    // 0x140c1181c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4144;

    // 0x140c1184a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4204;

    // 0x140c11878: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4264;

    // 0x140c118af: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4324;

    // 0x140c118cd: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4354;

    // 0x140c118fc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4414;

    // 0x140c1192a: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4474;

    // 0x140c11935: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4493;

    // 0x140c11958: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4526;

    // 0x140c11963: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4545;

    // 0x140c11994: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4605;

    // 0x140c119c5: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4665;

    // 0x140c119f9: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x7f;
    *(uint8_t*)0x7fff001fecd6 = 0xaf;
    *(uint8_t*)0x7fff001fecd5 = 0x3e;
    *(uint8_t*)0x7fff001fecd4 = 0x6e;
    *(uint8_t*)0x7fff001fecd3 = 0x70;
    *(uint8_t*)0x7fff001fecd2 = 0xc9;
    *(uint8_t*)0x7fff001fecd1 = 0x2b;
    *(uint64_t*)0x7fff001fecd0 = v4727;

    // 0x140c11a75: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x3a;
    *(uint8_t*)0x7fff001fecbe = 0xcf;
    *(uint8_t*)0x7fff001fecbd = 0xef;
    *(uint8_t*)0x7fff001fecbc = 0x58;
    *(uint8_t*)0x7fff001fecbb = 0xe1;
    *(uint8_t*)0x7fff001fecba = 0x9b;
    *(uint8_t*)0x7fff001fecb9 = 0x2d;
    *(uint64_t*)0x7fff001fecb8 = v4873;

    // 0x140c11ab6: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xda;
    *(uint8_t*)0x7fff001fede6 = 0x47;
    *(uint8_t*)0x7fff001fede5 = 0x65;
    *(uint8_t*)0x7fff001fede4 = 0xeb;
    *(uint8_t*)0x7fff001fede3 = 0x11;
    *(uint8_t*)0x7fff001fede2 = 0x9c;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v2846;

    // 0x140c11b05: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x140c11b1c: cmp edx, 0xaa3e8f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b29: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b65: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b71: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b81: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11b90: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c11bac: mov qword ptr [rdx + r14], r13
    *(uint8_t*)0x7fff001fec87 = t483;
    *(uint8_t*)0x7fff001fec86 = t484;
    *(uint8_t*)0x7fff001fec85 = t485;
    *(uint8_t*)0x7fff001fec84 = t486;
    *(uint8_t*)0x7fff001fec83 = t487;
    *(uint8_t*)0x7fff001fec82 = t488;
    *(uint8_t*)0x7fff001fec81 = t489;
    *(uint64_t*)0x7fff001fec80 = v5268;

    // 0x140c11bd2: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xe3;
    *(uint8_t*)0x7fff001fecb6 = 0xb3;
    *(uint8_t*)0x7fff001fecb5 = 0x6e;
    *(uint8_t*)0x7fff001fecb4 = 0x38;
    *(uint8_t*)0x7fff001fecb3 = 0x35;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0x3e;
    *(uint64_t*)0x7fff001fecb0 = v5337;

    // 0x140c11c37: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xe3;
    *(uint8_t*)0x7fff001fecde = 0xb3;
    *(uint8_t*)0x7fff001fecdd = 0x6e;
    *(uint8_t*)0x7fff001fecdc = 0x38;
    *(uint8_t*)0x7fff001fecdb = 0x35;
    *(uint8_t*)0x7fff001fecda = 0xaa;
    *(uint8_t*)0x7fff001fecd9 = 0x3e;
    *(uint64_t*)0x7fff001fecd8 = v5448;

    // 0x140c11c66: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x4e;
    *(uint8_t*)0x7fff001fecce = 0x67;
    *(uint8_t*)0x7fff001feccd = 0xe3;
    *(uint8_t*)0x7fff001feccc = 0xea;
    *(uint8_t*)0x7fff001feccb = 0x1;
    *(uint8_t*)0x7fff001fecca = 0x3e;
    *(uint8_t*)0x7fff001fecc9 = 0x2d;
    *(uint64_t*)0x7fff001fecc8 = v5506;

    // 0x140c11d4d: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xae;
    *(uint8_t*)0x7fff001fedbe = 0xae;
    *(uint8_t*)0x7fff001fedbd = 0x1b;
    *(uint8_t*)0x7fff001fedbc = 0xc8;
    *(uint8_t*)0x7fff001fedbb = 0x44;
    *(uint8_t*)0x7fff001fedba = 0xb0;
    *(uint8_t*)0x7fff001fedb9 = 0x61;
    *(uint64_t*)0x7fff001fedb8 = v5767;

    // 0x140c11da2: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001fec87 = t490;
    *(uint8_t*)0x7fff001fec86 = t491;
    *(uint8_t*)0x7fff001fec85 = t492;
    *(uint8_t*)0x7fff001fec84 = t493;
    *(uint8_t*)0x7fff001fec83 = t494;
    *(uint8_t*)0x7fff001fec82 = t495;
    *(uint8_t*)0x7fff001fec81 = t496;
    *(uint64_t*)0x7fff001fec80 = v5853;

    // 0x140c11dbc: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa96ee6a7a2e93384;

    // 0x140c11df0: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5947;

    // 0x140c11e37: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6037;

    // 0x140c11e59: cmp rax, rcx
    *(bytes<0>*)<sym> = t497;

    // 0x140c11e60: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t498;
    *(uint8_t*)0x7fff001fee2e = t498;

    // 0x140c11e9e: mov qword ptr [rcx + r15], r9
    *(uint8_t*)0x7fff001fec87 = t499;
    *(uint8_t*)0x7fff001fec86 = t500;
    *(uint8_t*)0x7fff001fec85 = t501;
    *(uint8_t*)0x7fff001fec84 = t502;
    *(uint8_t*)0x7fff001fec83 = t503;
    *(uint8_t*)0x7fff001fec82 = t504;
    *(uint8_t*)0x7fff001fec81 = t505;
    *(uint64_t*)0x7fff001fec80 = v6134;

    // 0x140c11eb8: cmp rdi, rax
    *(bytes<0>*)<sym> = t506;

    // 0x140c11ebe: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = t507;
    *(uint32_t*)0x7fff001fed30 = t508;

    // 0x140c11ef8: mov qword ptr [rsi + r15], rcx
    *(uint64_t*)0x7fff001fec80 = v6235;

    // 0x140c11f03: mov eax, r13d
    *(bytes<0>*)<sym> = t509;

    // 0x140c11f1a: cmp r9, rcx
    *(bytes<0>*)<sym> = t510;

    // 0x140c11f20: mov esi, edx
    *(bytes<0>*)<sym> = t511;

    // 0x140c11f22: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t512;
    *(uint32_t*)0x7fff001fed34 = t511;

    // 0x140c11f57: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t513;
    *(uint8_t*)0x7fff001fecc6 = t514;
    *(uint8_t*)0x7fff001fecc5 = t515;
    *(uint8_t*)0x7fff001fecc4 = t516;
    *(uint8_t*)0x7fff001fecc3 = t517;
    *(uint8_t*)0x7fff001fecc2 = t518;
    *(uint8_t*)0x7fff001fecc1 = t519;
    *(uint64_t*)0x7fff001fecc0 = v6365;

    // 0x140c11f74: movzx eax, al
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x140c11f77: and eax, esi
    *(bytes<0>*)<sym> = t522;

    // 0x140c11f79: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t523;
    *(uint8_t*)0x7fff001fedd6 = t524;
    *(uint8_t*)0x7fff001fedd5 = t525;
    *(uint8_t*)0x7fff001fedd4 = t526;
    *(uint8_t*)0x7fff001fedd3 = t527;
    *(uint8_t*)0x7fff001fedd2 = t528;
    *(uint8_t*)0x7fff001fedd1 = t529;
    *(uint64_t*)0x7fff001fedd0 = v6416;

    // 0x140c12049: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6656;

    // 0x140c1208a: mov qword ptr [rcx + r12], r15
    *(uint64_t*)0x7fff001fec80 = v6233;

    // 0x140c120a5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x140c120b8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6778;

    // 0x140c120eb: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t531;
    *(uint8_t*)0x7fff001fed6e = t532;
    *(uint8_t*)0x7fff001fed6d = t533;
    *(uint8_t*)0x7fff001fed6c = t534;
    *(uint8_t*)0x7fff001fed6b = t535;
    *(uint8_t*)0x7fff001fed6a = t536;
    *(uint8_t*)0x7fff001fed69 = t537;
    *(uint64_t*)0x7fff001fed68 = v6849;

    // 0x140c120f5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v6438;

    // 0x140c12197: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7047;

    // 0x140c121ae: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2815dee907757dd5;

    // 0x140c12216: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7c53fff140f47490;

    // 0x140c1221c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140c1227c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x218f1488f2a08df6;

    // 0x140c122c7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x48;
    *(uint8_t*)0x7fff001fed76 = 0x94;
    *(uint8_t*)0x7fff001fed75 = 0xbc;
    *(uint8_t*)0x7fff001fed74 = 0x8a;
    *(uint8_t*)0x7fff001fed73 = 0xf9;
    *(uint8_t*)0x7fff001fed72 = 0xf9;
    *(uint8_t*)0x7fff001fed71 = 0xeb;
    *(uint64_t*)0x7fff001fed70 = v7385;

    // 0x140c12320: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t545;
    *(uint8_t*)0x7fff001fed96 = t546;
    *(uint8_t*)0x7fff001fed95 = t547;
    *(uint8_t*)0x7fff001fed94 = t548;
    *(uint8_t*)0x7fff001fed93 = t549;
    *(uint8_t*)0x7fff001fed92 = t550;
    *(uint8_t*)0x7fff001fed91 = t551;
    *(uint64_t*)0x7fff001fed90 = v7506;

    // 0x140c12369: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t552;
    *(uint8_t*)0x7fff001fed7e = t553;
    *(uint8_t*)0x7fff001fed7d = t554;
    *(uint8_t*)0x7fff001fed7c = t555;
    *(uint8_t*)0x7fff001fed7b = t527;
    *(uint8_t*)0x7fff001fed7a = t528;
    *(uint8_t*)0x7fff001fed79 = t529;
    *(uint64_t*)0x7fff001fed78 = v7599;

    // 0x140c1237e: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7465;

    // 0x140c1238c: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t556;
    *(uint8_t*)0x7fff001fed8e = t557;
    *(uint8_t*)0x7fff001fed8d = t558;
    *(uint8_t*)0x7fff001fed8c = t559;
    *(uint8_t*)0x7fff001fed8b = t527;
    *(uint8_t*)0x7fff001fed8a = t528;
    *(uint8_t*)0x7fff001fed89 = t529;
    *(uint64_t*)0x7fff001fed88 = v7633;

    // 0x140c12396: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t560;
    *(uint8_t*)0x7fff001fed9e = t561;
    *(uint8_t*)0x7fff001fed9d = t562;
    *(uint8_t*)0x7fff001fed9c = t563;
    *(uint8_t*)0x7fff001fed9b = t564;
    *(uint8_t*)0x7fff001fed9a = t565;
    *(uint8_t*)0x7fff001fed99 = t566;
    *(uint64_t*)0x7fff001fed98 = v7668;

    // 0x140c123ae: mov eax, dword ptr [rbp - 0xfc]
    *(bytes<0>*)<sym> = t511;

    // 0x140c123b9: movzx ecx, al
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x140c123bc: mov eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t508;

    // 0x140c123c2: and eax, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x140c123cc: or eax, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140c12437: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7852;

    // 0x140c12444: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7876;

    // 0x140c12465: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7906;

    // 0x140c124a1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t571;
    *(uint8_t*)0x7fff001fed3e = t572;
    *(uint8_t*)0x7fff001fed3d = t573;
    *(uint8_t*)0x7fff001fed3c = t574;
    *(uint8_t*)0x7fff001fed3b = t575;
    *(uint8_t*)0x7fff001fed3a = t576;
    *(uint8_t*)0x7fff001fed39 = t577;
    *(uint64_t*)0x7fff001fed38 = v8001;

    // 0x140c124c4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v8045;

    // 0x140c124fd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t578;
    *(uint8_t*)0x7fff001fedae = t579;
    *(uint8_t*)0x7fff001fedad = t580;
    *(uint8_t*)0x7fff001fedac = t581;
    *(uint8_t*)0x7fff001fedab = t582;
    *(uint8_t*)0x7fff001fedaa = t583;
    *(uint8_t*)0x7fff001feda9 = t584;
    *(uint64_t*)0x7fff001feda8 = v8123;

    // 0x140c1250e: mov edx, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x140c12511: and edx, r14d
    *(bytes<0>*)<sym> = t586;

    // 0x140c12514: lea ecx, [r8 + 0x498]
    *(bytes<0>*)<sym> = t587;

    // 0x140c1251b: and ecx, r14d
    *(bytes<0>*)<sym> = t588;

    // 0x140c12525: mov edi, esi
    *(bytes<0>*)<sym> = t589;

    // 0x140c12527: and edi, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x140c1252a: cmp ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x140c1252c: adc esi, 0
    *(bytes<0>*)<sym> = t592;

    // 0x140c1254d: and edx, r14d
    *(bytes<0>*)<sym> = t593;

    // 0x140c12557: mov ebx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x140c12559: and ebx, r14d
    *(bytes<0>*)<sym> = t595;

    // 0x140c1255c: cmp edx, edi
    *(bytes<0>*)<sym> = t596;

    // 0x140c1255e: adc esi, 0
    *(bytes<0>*)<sym> = t597;

    // 0x140c12577: and edx, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x140c12581: cmp ebx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x140c12589: movzx edx, dl
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x140c125cd: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8034;

    // 0x140c125d8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t602;
    *(uint8_t*)0x7fff001fedee = t603;
    *(uint8_t*)0x7fff001feded = t604;
    *(uint8_t*)0x7fff001fedec = t605;
    *(uint8_t*)0x7fff001fedeb = t606;
    *(uint8_t*)0x7fff001fedea = t607;
    *(uint8_t*)0x7fff001fede9 = t608;
    *(uint64_t*)0x7fff001fede8 = v8464;

    // 0x140c1263c: or eax, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x140c1263e: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t610;

    // 0x140c12644: sub edx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140c12653: and ebx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x140c12655: and edx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x140c12673: lea r9d, [rax + rcx]
    *(bytes<0>*)<sym> = t614;

    // 0x140c12677: or eax, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x140c1267c: cmp edi, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x140c12684: cmp r15d, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x140c1268b: mov dword ptr [rbp - 0x38], esi
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t618;

    // 0x140c1268e: add r9d, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x140c12694: sub r9d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x140c12697: sub r9d, esi
    *(bytes<0>*)<sym> = t621;

    // 0x140c126a4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v8742;

    // 0x140c126ad: and ebx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x140c126af: and r11d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x140c126b6: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t631;
    *(uint8_t*)0x7fff001fee16 = t632;
    *(uint8_t*)0x7fff001fee15 = t633;
    *(uint8_t*)0x7fff001fee14 = t634;
    *(uint8_t*)0x7fff001fee13 = t635;
    *(uint8_t*)0x7fff001fee12 = t636;
    *(uint8_t*)0x7fff001fee11 = t637;
    *(uint64_t*)0x7fff001fee10 = v8778;

    // 0x140c126c3: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x7;
    *(uint8_t*)0x7fff001fedb1 = 0x43;
    *(uint32_t*)0x7fff001fedb0 = 0x743e9;

    // 0x140c126c6: lea edi, [r14 + r13]
    *(bytes<0>*)<sym> = t638;

    // 0x140c126ca: or r13d, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x140c126d0: cmp edx, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x140c126ee: mov qword ptr [rdx + rsi], r15
    *(uint8_t*)0x7fff001ff00f = 0xe3;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0x6e;
    *(uint8_t*)0x7fff001ff00c = 0x38;
    *(uint8_t*)0x7fff001ff00b = 0x35;
    *(uint8_t*)0x7fff001ff00a = 0xaa;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v8851;

    // 0x140c126f2: mov dword ptr [rbp - 0xd0], r8d
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t641;

    // 0x140c126f9: add ecx, r8d
    *(bytes<0>*)<sym> = t642;

    // 0x140c126fe: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t643;

    // 0x140c12708: mov edx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x140c1270a: and edx, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x140c1270d: or edx, r14d
    *(bytes<0>*)<sym> = t646;

    // 0x140c12713: cmp r11d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x140c1271a: mov r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t618;

    // 0x140c1271e: add eax, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x140c12721: neg eax
    *(bytes<0>*)<sym> = t649;

    // 0x140c12726: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t650;

    // 0x140c12740: mov ebx, r9d
    *(bytes<0>*)<sym> = t651;

    // 0x140c12743: and ebx, r8d
    *(bytes<0>*)<sym> = t652;

    // 0x140c12746: or ebx, r15d
    *(bytes<0>*)<sym> = t653;

    // 0x140c12749: add edi, edx
    *(bytes<0>*)<sym> = t654;

    // 0x140c12754: and r8d, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x140c12757: sub edi, r13d
    *(bytes<0>*)<sym> = t656;

    // 0x140c1275a: sub edi, ebx
    *(bytes<0>*)<sym> = t657;

    // 0x140c1275c: and r11d, edi
    *(bytes<0>*)<sym> = t658;

    // 0x140c12778: mov ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x140c12782: cmp dword ptr [rbp - 0x80], r8d
    *(bytes<0>*)<sym> = t660;

    // 0x140c1279b: movups xmmword ptr [rcx + r12], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint8_t*)0x7fff001fec87 = 0xc6;
    *(uint8_t*)0x7fff001fec86 = 0xa2;
    *(uint8_t*)0x7fff001fec85 = 0x3e;
    *(uint8_t*)0x7fff001fec84 = 0x54;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0xac;
    *(uint8_t*)0x7fff001fec81 = 0x46;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffc6a23e547fac46da;

    // 0x140c127aa: add edx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t661;

    // 0x140c127ad: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t662;

    // 0x140c127be: cmp r11d, r8d
    *(bytes<0>*)<sym> = t663;

    // 0x140c127da: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t664;
    *(uint8_t*)0x7fff001fee16 = t665;
    *(uint8_t*)0x7fff001fee15 = t666;
    *(uint8_t*)0x7fff001fee14 = t667;
    *(uint8_t*)0x7fff001fee13 = t668;
    *(uint8_t*)0x7fff001fee12 = t669;
    *(uint8_t*)0x7fff001fee11 = t670;
    *(uint64_t*)0x7fff001fee10 = v9202;

    // 0x140c127e5: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t664;
    *(uint8_t*)0x7fff001fee46 = t665;
    *(uint8_t*)0x7fff001fee45 = t666;
    *(uint8_t*)0x7fff001fee44 = t667;
    *(uint8_t*)0x7fff001fee43 = t668;
    *(uint8_t*)0x7fff001fee42 = t669;
    *(uint8_t*)0x7fff001fee41 = t670;
    *(uint64_t*)0x7fff001fee40 = v9202;

    // 0x140c127f0: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t671;
    *(uint8_t*)0x7fff001fee4e = t672;
    *(uint8_t*)0x7fff001fee4d = t673;
    *(uint8_t*)0x7fff001fee4c = t674;
    *(uint8_t*)0x7fff001fee4b = t675;
    *(uint8_t*)0x7fff001fee4a = t676;
    *(uint8_t*)0x7fff001fee49 = t677;
    *(uint64_t*)0x7fff001fee48 = v9228;

    // 0x140c127fc: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9241;

    // 0x140c12808: mov qword ptr [r12 + 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9254;

    // 0x140c12814: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t678;
    *(uint8_t*)0x7fff001fee76 = t679;
    *(uint8_t*)0x7fff001fee75 = t680;
    *(uint8_t*)0x7fff001fee74 = t681;
    *(uint8_t*)0x7fff001fee73 = t682;
    *(uint8_t*)0x7fff001fee72 = t683;
    *(uint8_t*)0x7fff001fee71 = t684;
    *(uint64_t*)0x7fff001fee70 = v9267;

    // 0x140c12820: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9280;

    // 0x140c1282c: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t685;
    *(uint8_t*)0x7fff001fee96 = t686;
    *(uint8_t*)0x7fff001fee95 = t687;
    *(uint8_t*)0x7fff001fee94 = t688;
    *(uint8_t*)0x7fff001fee93 = t689;
    *(uint8_t*)0x7fff001fee92 = t690;
    *(uint8_t*)0x7fff001fee91 = t691;
    *(uint64_t*)0x7fff001fee90 = v9293;

    // 0x140c12835: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t692;
    *(uint8_t*)0x7fff001feece = t693;
    *(uint8_t*)0x7fff001feecd = t694;
    *(uint8_t*)0x7fff001feecc = t695;
    *(uint8_t*)0x7fff001feecb = t696;
    *(uint8_t*)0x7fff001feeca = t697;
    *(uint8_t*)0x7fff001feec9 = t698;
    *(uint64_t*)0x7fff001feec8 = v9306;

    // 0x140c1283d: mov qword ptr [r12 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8558;

    // 0x140c1284f: add ebx, r13d
    *(bytes<0>*)<sym> = t699;

    // 0x140c12852: neg ebx
    *(bytes<0>*)<sym> = t700;

    // 0x140c12854: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t701;

    // 0x140c12864: movzx eax, dl
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x140c12892: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9433;

    // 0x140c128a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xe2;
    *(uint8_t*)0x7fff001fee06 = 0xf0;
    *(uint8_t*)0x7fff001fee05 = 0x58;
    *(uint8_t*)0x7fff001fee04 = 0x1d;
    *(uint8_t*)0x7fff001fee03 = 0x46;
    *(uint8_t*)0x7fff001fee02 = 0x31;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v9468;

    // 0x140c128bd: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t704;
    *(uint8_t*)0x7fff001fedce = t705;
    *(uint8_t*)0x7fff001fedcd = t706;
    *(uint8_t*)0x7fff001fedcc = t707;
    *(uint8_t*)0x7fff001fedcb = t708;
    *(uint8_t*)0x7fff001fedca = t709;
    *(uint8_t*)0x7fff001fedc9 = t710;
    *(uint64_t*)0x7fff001fedc8 = v9501;

    // 0x140c128ce: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t711;
    *(uint8_t*)0x7fff001fee26 = t712;
    *(uint8_t*)0x7fff001fee25 = t713;
    *(uint8_t*)0x7fff001fee24 = t714;
    *(uint8_t*)0x7fff001fee23 = t715;
    *(uint8_t*)0x7fff001fee22 = t716;
    *(uint8_t*)0x7fff001fee21 = t717;
    *(uint64_t*)0x7fff001fee20 = v9410;

    // 0x140c128dc: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t718;
    *(uint8_t*)0x7fff001fef2e = t719;
    *(uint8_t*)0x7fff001fef2d = t720;
    *(uint8_t*)0x7fff001fef2c = t721;
    *(uint8_t*)0x7fff001fef2b = t722;
    *(uint8_t*)0x7fff001fef2a = t723;
    *(uint8_t*)0x7fff001fef29 = t724;
    *(uint64_t*)0x7fff001fef28 = v9555;

    // 0x140c1298b: mov edi, eax
    *(bytes<0>*)<sym> = t725;

    // 0x140c129b2: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t726;
    *(uint8_t*)0x7fff001fef36 = t727;
    *(uint8_t*)0x7fff001fef35 = t728;
    *(uint8_t*)0x7fff001fef34 = t729;
    *(uint8_t*)0x7fff001fef33 = t730;
    *(uint8_t*)0x7fff001fef32 = t731;
    *(uint8_t*)0x7fff001fef31 = t732;
    *(uint64_t*)0x7fff001fef30 = v9807;

    // 0x140c129d2: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t733;
    *(uint8_t*)0x7fff001fef3e = t734;
    *(uint8_t*)0x7fff001fef3d = t735;
    *(uint8_t*)0x7fff001fef3c = t736;
    *(uint8_t*)0x7fff001fef3b = t737;
    *(uint8_t*)0x7fff001fef3a = t738;
    *(uint8_t*)0x7fff001fef39 = t739;
    *(uint64_t*)0x7fff001fef38 = v9842;

    // 0x140c12a33: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t740;
    *(uint8_t*)0x7fff001fedf6 = t741;
    *(uint8_t*)0x7fff001fedf5 = t742;
    *(uint8_t*)0x7fff001fedf4 = t743;
    *(uint8_t*)0x7fff001fedf3 = t744;
    *(uint8_t*)0x7fff001fedf2 = t745;
    *(uint8_t*)0x7fff001fedf1 = t746;
    *(uint64_t*)0x7fff001fedf0 = v9931;

    // 0x140c12ab1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t747;
    *(uint8_t*)0x7fff001fef66 = t748;
    *(uint8_t*)0x7fff001fef65 = t749;
    *(uint8_t*)0x7fff001fef64 = t750;
    *(uint8_t*)0x7fff001fef63 = t751;
    *(uint8_t*)0x7fff001fef62 = t752;
    *(uint8_t*)0x7fff001fef61 = t753;
    *(uint64_t*)0x7fff001fef60 = v10049;

    // 0x140c12ad1: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t754;
    *(uint8_t*)0x7fff001fef96 = t755;
    *(uint8_t*)0x7fff001fef95 = t756;
    *(uint8_t*)0x7fff001fef94 = t757;
    *(uint8_t*)0x7fff001fef93 = t758;
    *(uint8_t*)0x7fff001fef92 = t759;
    *(uint8_t*)0x7fff001fef91 = t760;
    *(uint64_t*)0x7fff001fef90 = v10086;

    // 0x140c12b05: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t761;
    *(uint8_t*)0x7fff001fef9e = t762;
    *(uint8_t*)0x7fff001fef9d = t763;
    *(uint8_t*)0x7fff001fef9c = t764;
    *(uint8_t*)0x7fff001fef9b = t765;
    *(uint8_t*)0x7fff001fef9a = t766;
    *(uint8_t*)0x7fff001fef99 = t767;
    *(uint64_t*)0x7fff001fef98 = v10158;

    // 0x140c12b26: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v10199;

    // 0x140c12b90: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v10338;

    // 0x140c12bda: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t782;
    *(uint8_t*)0x7fff001fefe6 = t783;
    *(uint8_t*)0x7fff001fefe5 = t784;
    *(uint8_t*)0x7fff001fefe4 = t785;
    *(uint8_t*)0x7fff001fefe3 = t786;
    *(uint8_t*)0x7fff001fefe2 = t787;
    *(uint8_t*)0x7fff001fefe1 = t788;
    *(uint64_t*)0x7fff001fefe0 = v10418;

    // 0x140c12c15: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x9a;
    *(uint64_t*)0x7fff001fefe8 = v10471;

    // 0x1404421cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x1404421d2;

    // 0x1404421da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x1404421de;

    // 0xe3b36e3835aa3e8f: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t789;
    *(uint8_t*)0xe3b36e3835aa3e8f = t789;

    // 0xe3b36e3835aa3e91: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t790;
    *(uint8_t*)0xe3b36e3835aa3e8f = t790;

    // 0xe3b36e3835aa3e93: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t791;
    *(uint8_t*)0xe3b36e3835aa3e8f = t791;

    // 0xe3b36e3835aa3e95: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t792;
    *(uint8_t*)0xe3b36e3835aa3e8f = t792;

    // 0xe3b36e3835aa3e97: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t793;
    *(uint8_t*)0xe3b36e3835aa3e8f = t793;

    // 0xe3b36e3835aa3e99: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t794;
    *(uint8_t*)0xe3b36e3835aa3e8f = t794;

    // 0xe3b36e3835aa3e9b: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t795;
    *(uint8_t*)0xe3b36e3835aa3e8f = t795;

    // 0xe3b36e3835aa3e9d: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t796;
    *(uint8_t*)0xe3b36e3835aa3e8f = t796;

    // 0xe3b36e3835aa3e9f: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t797;
    *(uint8_t*)0xe3b36e3835aa3e8f = t797;

    // 0xe3b36e3835aa3ea1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t798;
    *(uint8_t*)0xe3b36e3835aa3e8f = t798;

    // 0xe3b36e3835aa3ea3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t799;
    *(uint8_t*)0xe3b36e3835aa3e8f = t799;

    // 0xe3b36e3835aa3ea5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t800;
    *(uint8_t*)0xe3b36e3835aa3e8f = t800;

    // 0xe3b36e3835aa3ea7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t801;
    *(uint8_t*)0xe3b36e3835aa3e8f = t801;

    // 0xe3b36e3835aa3ea9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t802;
    *(uint8_t*)0xe3b36e3835aa3e8f = t802;

    // 0xe3b36e3835aa3eab: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t803;
    *(uint8_t*)0xe3b36e3835aa3e8f = t803;

    // 0xe3b36e3835aa3ead: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t804;
    *(uint8_t*)0xe3b36e3835aa3e8f = t804;

    // 0xe3b36e3835aa3eaf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t805;
    *(uint8_t*)0xe3b36e3835aa3e8f = t805;

    // 0xe3b36e3835aa3eb1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t806;
    *(uint8_t*)0xe3b36e3835aa3e8f = t806;

    // 0xe3b36e3835aa3eb3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t807;
    *(uint8_t*)0xe3b36e3835aa3e8f = t807;

    // 0xe3b36e3835aa3eb5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t808;
    *(uint8_t*)0xe3b36e3835aa3e8f = t808;

    // 0xe3b36e3835aa3eb7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t809;
    *(uint8_t*)0xe3b36e3835aa3e8f = t809;

    // 0xe3b36e3835aa3eb9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t810;
    *(uint8_t*)0xe3b36e3835aa3e8f = t810;

    // 0xe3b36e3835aa3ebb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t811;
    *(uint8_t*)0xe3b36e3835aa3e8f = t811;

    // 0xe3b36e3835aa3ebd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t812;
    *(uint8_t*)0xe3b36e3835aa3e8f = t812;

    // 0xe3b36e3835aa3ebf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t813;
    *(uint8_t*)0xe3b36e3835aa3e8f = t813;

    // 0xe3b36e3835aa3ec1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t814;
    *(uint8_t*)0xe3b36e3835aa3e8f = t814;

    // 0xe3b36e3835aa3ec3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t815;
    *(uint8_t*)0xe3b36e3835aa3e8f = t815;

    // 0xe3b36e3835aa3ec5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t816;
    *(uint8_t*)0xe3b36e3835aa3e8f = t816;

    // 0xe3b36e3835aa3ec7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t817;
    *(uint8_t*)0xe3b36e3835aa3e8f = t817;

    // 0xe3b36e3835aa3ec9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t818;
    *(uint8_t*)0xe3b36e3835aa3e8f = t818;

    // 0xe3b36e3835aa3ecb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t819;
    *(uint8_t*)0xe3b36e3835aa3e8f = t819;

    // 0xe3b36e3835aa3ecd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t820;
    *(uint8_t*)0xe3b36e3835aa3e8f = t820;

    // 0xe3b36e3835aa3ecf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t821;
    *(uint8_t*)0xe3b36e3835aa3e8f = t821;

    // 0xe3b36e3835aa3ed1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t822;
    *(uint8_t*)0xe3b36e3835aa3e8f = t822;

    // 0xe3b36e3835aa3ed3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t823;
    *(uint8_t*)0xe3b36e3835aa3e8f = t823;

    // 0xe3b36e3835aa3ed5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t824;
    *(uint8_t*)0xe3b36e3835aa3e8f = t824;

    // 0xe3b36e3835aa3ed7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t825;
    *(uint8_t*)0xe3b36e3835aa3e8f = t825;

    // 0xe3b36e3835aa3ed9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t826;
    *(uint8_t*)0xe3b36e3835aa3e8f = t826;

    // 0xe3b36e3835aa3edb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t827;
    *(uint8_t*)0xe3b36e3835aa3e8f = t827;

    // 0xe3b36e3835aa3edd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t828;
    *(uint8_t*)0xe3b36e3835aa3e8f = t828;

    // 0xe3b36e3835aa3edf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t829;
    *(uint8_t*)0xe3b36e3835aa3e8f = t829;
```
