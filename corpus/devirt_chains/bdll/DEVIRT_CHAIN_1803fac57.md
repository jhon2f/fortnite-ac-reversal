# Devirtualized pseudocode — chain bdll_1803fac57

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fac57` |
| seed | `0x7a7148d65d89d19a` |
| insns_emulated | `4000` |
| expected_insns | `1718` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xae0cea6c12c9868d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1653 |
| raw mem_writes | 6092 |
| stmts after lifting | 3493 |
| constant-only writes before fold | 2209 |
| constant-only writes after fold  | 2209 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1356 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0xae0cea6c12c975a1
   rcx = 0x8dfb0b41af9b2578
   rdx = 0xc17352012139089e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xae0cea6c12c9868f
```

## CSE common sub-expressions

```
    t1 = (v4771 - v4751)
    t2 = (v4761 - v4783)
    t3 = (v4795 + v4787)
    t4 = (v4834 + v2782)
    t5 = (v4842 + 0xfffffffffffffea0)
    t6 = -(v4834)
    t7 = (v5005 - v4749)
    t8 = (v5009 + v4998)
    t9 = (v5017 - v5027)
   t10 = (v5042 + v5034)
   t11 = (v5079 + v5027)
   t12 = (v5054 - v5083)
   t13 = (v5099 + v5091)
   t14 = (v5129 - v5083)
   t15 = (v5147 + v5139)
   t16 = (v5083 + v5007)
   t17 = (v7865 * v7867)
   t18 = (v7883 * v7881)
   t19 = (v7885 + v7869)
   t20 = (v7877 * v7863)
   t21 = (v7928 * v7867)
   t22 = (v7930 + v7897)
   t23 = (v7956 * v7867)
   t24 = (v7958 + v7920)
   t25 = (v7962 + v7897)
   t26 = (v7881 * v7867)
   t27 = (v7986 + v7994)
   t28 = (v8095 * v8097)
   t29 = (v8133 * v8131)
   t30 = (v8135 + v8099)
   t31 = (v8125 * v8093)
   t32 = (v8151 * v8129)
   t33 = (v8129 * v8131)
   t34 = (v7920 + v8153)
   t35 = (v8161 + v8147)
   t36 = (v8183 + v8157)
   t37 = (v8147 + v8153)
   t38 = (v8199 + v8213)
   t39 = (v8321 * v8323)
   t40 = (v8325 - v8329)
   t41 = (v8353 - v8345)
   t42 = (v8367 * v7867)
   t43 = (v8369 - v8345)
   t44 = (v8381 * v3935)
   t45 = (v8383 - v8213)
   t46 = (v8323 - v8345)
   t47 = zext<?>(v8424)
   t48 = (v8425 - v8345)
   t49 = (v8345 + v8363)
   t50 = (v8373 - v8363)
   t51 = (v8407 - v8363)
   t52 = (v8453 - v8363)
   t53 = (v8427 - v8363)
   t54 = zext<?>(v8621)
   t55 = zext<?>(v8624)
   t56 = zext<?>(v8648)
   t57 = zext<?>(v8653)
   t58 = zext<?>(v8656)
   t59 = zext<?>(v8664)
   t60 = zext<?>(v8673)
   t61 = zext<?>(v8681)
   t62 = zext<?>(v8690)
   t63 = zext<?>(v8693)
   t64 = zext<?>(v8702)
   t65 = (v8710 >> 0x15)
   t66 = zext<?>(v8719)
   t67 = zext<?>(v8722)
   t68 = (v8730 >> 0x14)
   t69 = zext<?>(v8739)
   t70 = concat(0x0, (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v8772)
   t72 = zext<?>(v8783)
   t73 = zext<?>(v8792)
   t74 = (v8793 << 0x15)
   t75 = (v8703 | v8803)
   t76 = zext<?>(v8817)
   t77 = (v8825 >> 0x2a)
   t78 = zext<?>(v8834)
   t79 = zext<?>(v8837)
   t80 = (v8845 >> 0x29)
   t81 = zext<?>(v8854)
   t82 = zext<?>(v8862)
   t83 = zext<?>(v8877)
   t84 = concat(0x0, ((v8883 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v8887)
   t86 = zext<?>(v8890)
   t87 = concat(0x0, (((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v8915)
   t89 = zext<?>(v8931)
   t90 = (v8940 & v8810)
   t91 = zext<?>(v8951)
   t92 = zext<?>(v8960)
   t93 = (v8961 << 0x2a)
   t94 = (v8942 | v8971)
   t95 = zext<?>(v8985)
   t96 = zext<?>(v8993)
   t97 = (v9001 >> 0x3f)
   t98 = concat(extract<63:8>(v8810), (((~(v9014) & ~(v9018)) == 1) ? 0x1 : 0x0))
   t99 = concat(extract<63:8>(v8810), ((((~(v9014) & ~(v9018)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9005)))
  t100 = concat(0x0, (((v8883 == 1) ? 0x1 : 0x0) & (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) | (((v8883 == 1) ? 0x1 : 0x0) & (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0))))
  t102 = zext<?>(v9043)
  t103 = zext<?>(v9051)
  t104 = concat(extract<63:8>(v9052), ((v9065 == 1) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v9052), (((v9065 == 1) ? 0x1 : 0x0) & ((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) | (((v8883 == 1) ? 0x1 : 0x0) & (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0)))))
  t106 = concat(0x0, (((~(v9078) & ~(v9082)) == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, ((((~(v9078) & ~(v9082)) == 1) ? 0x1 : 0x0) | (((v9065 == 1) ? 0x1 : 0x0) & ((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) | (((v8883 == 1) ? 0x1 : 0x0) & (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0))))))
  t108 = concat(0x0, (((((~(v9078) & ~(v9082)) == 1) ? 0x1 : 0x0) | (((v9065 == 1) ? 0x1 : 0x0) & ((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) | (((v8883 == 1) ? 0x1 : 0x0) & (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v9014) & ~(v9018)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9005))))
  t109 = zext<?>(v9101)
  t110 = (v9102 << 0x3f)
  t111 = ((extract<0:0>((v8978 >> 0x3f)) == 0) ? v8978 : (v8978 & (v8978 - 0x8000000000000000)))
  t112 = (v9112 | v9104)
  t113 = (v9139 * v9114)
  t114 = (v9114 - v8399)
  t115 = (v9141 - v8399)
  t116 = (v9167 - v8399)
  t117 = (v9177 - v8399)
  t118 = (v8399 + v9155)
  t119 = (v9159 - v9155)
  t120 = (v9169 - v9155)
  t121 = (v9179 - v9155)
  t122 = (v9131 - v9155)
  t123 = (v9516 * v9518)
  t124 = (v9532 * v9530)
  t125 = (v9534 + v9520)
  t126 = (v9526 * v9514)
  t127 = (v9550 * v9518)
  t128 = (v9552 + v9546)
  t129 = (v9605 * v9518)
  t130 = (v9518 * v9530)
  t131 = (v9607 + v9576)
  t132 = (v9640 >> 0xa)
  t133 = (v9611 + v9576)
  t134 = (v9597 + v9615)
  t135 = (v9642 + v9615)
  t136 = (v10291 + v10287)
  t137 = (v10251 + v10347)
  t138 = (v10764 - v10347)
  t139 = (v11707 * v11705)
  t140 = (v11713 >> 0x20)
  t141 = (v11722 >> 0x3c)
  t142 = (v11715 >> (zext<64>(extract<7:0>(v11724)) & 0x3f))
  t143 = (v11731 ^ v11709)
  t144 = (v11738 * v11705)
  t145 = (v11745 ^ v11547)
  t146 = (v11773 * v11749)
  t147 = (v11779 ^ v11547)
  t148 = (v11781 ^ v11775)
  t149 = (v11795 * v11749)
  t150 = (v11801 ^ v11797)
  t151 = (v11749 * v11703)
  t152 = (v11840 - v11836)
  t153 = extract<63:56>(v2059)
  t154 = extract<55:48>(v2059)
  t155 = extract<47:40>(v2059)
  t156 = extract<39:32>(v2059)
  t157 = extract<31:24>(v2059)
  t158 = extract<23:16>(v2059)
  t159 = extract<15:8>(v2059)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2056)
  t168 = extract<55:48>(v2056)
  t169 = extract<47:40>(v2056)
  t170 = extract<39:32>(v2056)
  t171 = extract<31:24>(v2056)
  t172 = extract<23:16>(v2056)
  t173 = extract<15:8>(v2056)
  t174 = extract<63:56>(v2048)
  t175 = extract<55:48>(v2048)
  t176 = extract<47:40>(v2048)
  t177 = extract<39:32>(v2048)
  t178 = extract<31:24>(v2048)
  t179 = extract<23:16>(v2048)
  t180 = extract<15:8>(v2048)
  t181 = extract<63:56>(v2049)
  t182 = extract<55:48>(v2049)
  t183 = extract<47:40>(v2049)
  t184 = extract<39:32>(v2049)
  t185 = extract<31:24>(v2049)
  t186 = extract<23:16>(v2049)
  t187 = extract<15:8>(v2049)
  t188 = extract<63:56>(v2055)
  t189 = extract<55:48>(v2055)
  t190 = extract<47:40>(v2055)
  t191 = extract<39:32>(v2055)
  t192 = extract<31:24>(v2055)
  t193 = extract<23:16>(v2055)
  t194 = extract<15:8>(v2055)
  t195 = extract<63:56>(v2054)
  t196 = extract<55:48>(v2054)
  t197 = extract<47:40>(v2054)
  t198 = extract<39:32>(v2054)
  t199 = extract<31:24>(v2054)
  t200 = extract<23:16>(v2054)
  t201 = extract<15:8>(v2054)
  t202 = extract<63:56>(v2051)
  t203 = extract<55:48>(v2051)
  t204 = extract<47:40>(v2051)
  t205 = extract<39:32>(v2051)
  t206 = extract<31:24>(v2051)
  t207 = extract<23:16>(v2051)
  t208 = extract<15:8>(v2051)
  t209 = extract<63:56>(v2247)
  t210 = extract<55:48>(v2247)
  t211 = extract<47:40>(v2247)
  t212 = extract<39:32>(v2247)
  t213 = extract<31:24>(v2247)
  t214 = extract<23:16>(v2247)
  t215 = extract<15:8>(v2247)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2053)
  t224 = extract<55:48>(v2053)
  t225 = extract<47:40>(v2053)
  t226 = extract<39:32>(v2053)
  t227 = extract<31:24>(v2053)
  t228 = extract<23:16>(v2053)
  t229 = extract<15:8>(v2053)
  t230 = extract<63:56>(v2057)
  t231 = extract<55:48>(v2057)
  t232 = extract<47:40>(v2057)
  t233 = extract<39:32>(v2057)
  t234 = extract<31:24>(v2057)
  t235 = extract<23:16>(v2057)
  t236 = extract<15:8>(v2057)
  t237 = extract<63:56>(v3896)
  t238 = extract<55:48>(v3896)
  t239 = extract<47:40>(v3896)
  t240 = extract<39:32>(v3896)
  t241 = extract<31:24>(v3896)
  t242 = extract<23:16>(v3896)
  t243 = extract<15:8>(v3896)
  t244 = extract<63:56>(v3909)
  t245 = extract<55:48>(v3909)
  t246 = extract<47:40>(v3909)
  t247 = extract<39:32>(v3909)
  t248 = extract<31:24>(v3909)
  t249 = extract<23:16>(v3909)
  t250 = extract<15:8>(v3909)
  t251 = extract<63:56>(v3922)
  t252 = extract<55:48>(v3922)
  t253 = extract<47:40>(v3922)
  t254 = extract<39:32>(v3922)
  t255 = extract<31:24>(v3922)
  t256 = extract<23:16>(v3922)
  t257 = extract<15:8>(v3922)
  t258 = extract<63:56>(v3935)
  t259 = extract<55:48>(v3935)
  t260 = extract<47:40>(v3935)
  t261 = extract<39:32>(v3935)
  t262 = extract<31:24>(v3935)
  t263 = extract<23:16>(v3935)
  t264 = extract<15:8>(v3935)
  t265 = extract<63:56>(v3961)
  t266 = extract<55:48>(v3961)
  t267 = extract<47:40>(v3961)
  t268 = extract<39:32>(v3961)
  t269 = extract<31:24>(v3961)
  t270 = extract<23:16>(v3961)
  t271 = extract<15:8>(v3961)
  t272 = extract<63:56>(v3974)
  t273 = extract<55:48>(v3974)
  t274 = extract<47:40>(v3974)
  t275 = extract<39:32>(v3974)
  t276 = extract<31:24>(v3974)
  t277 = extract<23:16>(v3974)
  t278 = extract<15:8>(v3974)
  t279 = extract<63:56>(v3987)
  t280 = extract<55:48>(v3987)
  t281 = extract<47:40>(v3987)
  t282 = extract<39:32>(v3987)
  t283 = extract<31:24>(v3987)
  t284 = extract<23:16>(v3987)
  t285 = extract<15:8>(v3987)
  t286 = extract<63:56>(v4013)
  t287 = extract<55:48>(v4013)
  t288 = extract<47:40>(v4013)
  t289 = extract<39:32>(v4013)
  t290 = extract<31:24>(v4013)
  t291 = extract<23:16>(v4013)
  t292 = extract<15:8>(v4013)
  t293 = extract<63:56>(v4844)
  t294 = extract<55:48>(v4844)
  t295 = extract<47:40>(v4844)
  t296 = extract<39:32>(v4844)
  t297 = extract<31:24>(v4844)
  t298 = extract<23:16>(v4844)
  t299 = extract<15:8>(v4844)
  t300 = extract<63:56>(v5177)
  t301 = extract<55:48>(v5177)
  t302 = extract<47:40>(v5177)
  t303 = extract<39:32>(v5177)
  t304 = extract<31:24>(v5177)
  t305 = extract<23:16>(v5177)
  t306 = extract<15:8>(v5177)
  t307 = extract<63:56>(v8074)
  t308 = extract<55:48>(v8074)
  t309 = extract<47:40>(v8074)
  t310 = extract<39:32>(v8074)
  t311 = extract<31:24>(v8074)
  t312 = extract<23:16>(v8074)
  t313 = extract<15:8>(v8074)
  t314 = extract<63:56>(v8302)
  t315 = extract<55:48>(v8302)
  t316 = extract<47:40>(v8302)
  t317 = extract<39:32>(v8302)
  t318 = extract<31:24>(v8302)
  t319 = extract<23:16>(v8302)
  t320 = extract<15:8>(v8302)
  t321 = extract<15:0>(v7867)
  t322 = zext<?>(v8423)
  t323 = extract<63:56>(v8589)
  t324 = extract<55:48>(v8589)
  t325 = extract<47:40>(v8589)
  t326 = extract<39:32>(v8589)
  t327 = extract<31:24>(v8589)
  t328 = extract<23:16>(v8589)
  t329 = extract<15:8>(v8589)
  t330 = extract<31:0>(v8619)
  t331 = (v8621 & 0xb30ae)
  t332 = extract<31:0>((v8625 * 0x2))
  t333 = (v8653 & 0x1fffff)
  t334 = (0xb30ae + extract<31:0>(v8619))
  t335 = (v8664 & 0x1fffff)
  t336 = -(v8648)
  t337 = extract<31:0>((v8619 + v8682))
  t338 = (v8690 + 0xb30ae)
  t339 = (v8693 & 0x1fffff)
  t340 = extract<31:0>(v8712)
  t341 = (v8719 & 0x1fffff)
  t342 = (extract<31:0>(v8732) & 0x2f6c0)
  t343 = (v8702 - v8673)
  t344 = (v8673 - v8656)
  t345 = ((extract<31:0>(v8712) + 0x17b60) + zext<?>(v8766))
  t346 = (v8772 - v8739)
  t347 = (v8783 - extract<31:0>(v8762))
  t348 = (v8792 & 0x1fffff)
  t349 = extract<31:0>(v8827)
  t350 = (v8834 & 0x1fffff)
  t351 = (extract<31:0>(v8847) & 0x181ddc)
  t352 = (v8772 & 0x1fffff)
  t353 = (v8739 | extract<31:0>(v8762))
  t354 = extract<31:0>(v8885)
  t355 = (v8887 & extract<31:0>(v8762))
  t356 = (v8817 - v8862)
  t357 = (v8890 | extract<31:0>(v8913))
  t358 = (v8862 - v8722)
  t359 = ((extract<31:0>(v8827) + 0xc0eee) + zext<?>(v8925))
  t360 = (v8931 - v8854)
  t361 = (v8951 - v8915)
  t362 = (v8960 & 0x1fffff)
  t363 = (v8931 & 0x1fffff)
  t364 = (v8837 - v8993)
  t365 = (v8915 | v8854)
  t366 = -(v9043)
  t367 = (v9051 & 0x1fffff)
  t368 = (v8985 - v8993)
  t369 = (((((~(v9078) & ~(v9082)) == 1) ? 0x1 : 0x0) | (((v9065 == 1) ? 0x1 : 0x0) & ((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) | (((v8883 == 1) ? 0x1 : 0x0) & (((~(v8756) & ~(v8760)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v9014) & ~(v9018)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9005)))
  t370 = zext<?>(v9100)
  t371 = extract<63:56>(v9347)
  t372 = extract<55:48>(v9347)
  t373 = extract<47:40>(v9347)
  t374 = extract<39:32>(v9347)
  t375 = extract<31:24>(v9347)
  t376 = extract<23:16>(v9347)
  t377 = extract<15:8>(v9347)
  t378 = extract<63:56>(v9442)
  t379 = extract<55:48>(v9442)
  t380 = extract<47:40>(v9442)
  t381 = extract<39:32>(v9442)
  t382 = extract<31:24>(v9442)
  t383 = extract<23:16>(v9442)
  t384 = extract<15:8>(v9442)
  t385 = extract<63:56>(v9759)
  t386 = extract<55:48>(v9759)
  t387 = extract<47:40>(v9759)
  t388 = extract<39:32>(v9759)
  t389 = extract<31:24>(v9759)
  t390 = extract<23:16>(v9759)
  t391 = extract<15:8>(v9759)
  t392 = extract<63:56>(v10578)
  t393 = extract<55:48>(v10578)
  t394 = extract<47:40>(v10578)
  t395 = extract<39:32>(v10578)
  t396 = extract<31:24>(v10578)
  t397 = extract<23:16>(v10578)
  t398 = extract<15:8>(v10578)
  t399 = extract<63:56>(v10591)
  t400 = extract<55:48>(v10591)
  t401 = extract<47:40>(v10591)
  t402 = extract<39:32>(v10591)
  t403 = extract<31:24>(v10591)
  t404 = extract<23:16>(v10591)
  t405 = extract<15:8>(v10591)
  t406 = extract<63:56>(v10604)
  t407 = extract<55:48>(v10604)
  t408 = extract<47:40>(v10604)
  t409 = extract<39:32>(v10604)
  t410 = extract<31:24>(v10604)
  t411 = extract<23:16>(v10604)
  t412 = extract<15:8>(v10604)
  t413 = extract<63:56>(v10617)
  t414 = extract<55:48>(v10617)
  t415 = extract<47:40>(v10617)
  t416 = extract<39:32>(v10617)
  t417 = extract<31:24>(v10617)
  t418 = extract<23:16>(v10617)
  t419 = extract<15:8>(v10617)
  t420 = extract<63:56>(v10643)
  t421 = extract<55:48>(v10643)
  t422 = extract<47:40>(v10643)
  t423 = extract<39:32>(v10643)
  t424 = extract<31:24>(v10643)
  t425 = extract<23:16>(v10643)
  t426 = extract<15:8>(v10643)
  t427 = extract<63:56>(v10669)
  t428 = extract<55:48>(v10669)
  t429 = extract<47:40>(v10669)
  t430 = extract<39:32>(v10669)
  t431 = extract<31:24>(v10669)
  t432 = extract<23:16>(v10669)
  t433 = extract<15:8>(v10669)
  t434 = extract<63:56>(v10786)
  t435 = extract<55:48>(v10786)
  t436 = extract<47:40>(v10786)
  t437 = extract<39:32>(v10786)
  t438 = extract<31:24>(v10786)
  t439 = extract<23:16>(v10786)
  t440 = extract<15:8>(v10786)
  t441 = extract<63:56>(v11553)
  t442 = extract<55:48>(v11553)
  t443 = extract<47:40>(v11553)
  t444 = extract<39:32>(v11553)
  t445 = extract<31:24>(v11553)
  t446 = extract<23:16>(v11553)
  t447 = extract<15:8>(v11553)
  t448 = extract<63:56>(v11557)
  t449 = extract<55:48>(v11557)
  t450 = extract<47:40>(v11557)
  t451 = extract<39:32>(v11557)
  t452 = extract<31:24>(v11557)
  t453 = extract<23:16>(v11557)
  t454 = extract<15:8>(v11557)
  t455 = extract<63:56>(v11577)
  t456 = extract<55:48>(v11577)
  t457 = extract<47:40>(v11577)
  t458 = extract<39:32>(v11577)
  t459 = extract<31:24>(v11577)
  t460 = extract<23:16>(v11577)
  t461 = extract<15:8>(v11577)
  t462 = extract<63:56>(v11573)
  t463 = extract<55:48>(v11573)
  t464 = extract<47:40>(v11573)
  t465 = extract<39:32>(v11573)
  t466 = extract<31:24>(v11573)
  t467 = extract<23:16>(v11573)
  t468 = extract<15:8>(v11573)
  t469 = extract<63:56>(v11531)
  t470 = extract<55:48>(v11531)
  t471 = extract<47:40>(v11531)
  t472 = extract<39:32>(v11531)
  t473 = extract<31:24>(v11531)
  t474 = extract<23:16>(v11531)
  t475 = extract<15:8>(v11531)
  t476 = extract<63:56>(v11565)
  t477 = extract<55:48>(v11565)
  t478 = extract<47:40>(v11565)
  t479 = extract<39:32>(v11565)
  t480 = extract<31:24>(v11565)
  t481 = extract<23:16>(v11565)
  t482 = extract<15:8>(v11565)
  t483 = extract<7:0>(v11842)
  t484 = (0x2 * extract<7:0>(v11842))
  t485 = (0x3 * extract<7:0>(v11842))
  t486 = (0x4 * extract<7:0>(v11842))
  t487 = (0x5 * extract<7:0>(v11842))
  t488 = (0x6 * extract<7:0>(v11842))
  t489 = (0x7 * extract<7:0>(v11842))
  t490 = (0x8 * extract<7:0>(v11842))
  t491 = (0x9 * extract<7:0>(v11842))
  t492 = (0xa * extract<7:0>(v11842))
  t493 = (0xb * extract<7:0>(v11842))
  t494 = (0xc * extract<7:0>(v11842))
  t495 = (0xd * extract<7:0>(v11842))
  t496 = (0xe * extract<7:0>(v11842))
  t497 = (0xf * extract<7:0>(v11842))
  t498 = (0x10 * extract<7:0>(v11842))
  t499 = (0x11 * extract<7:0>(v11842))
  t500 = (0x12 * extract<7:0>(v11842))
  t501 = (0x13 * extract<7:0>(v11842))
  t502 = (0x14 * extract<7:0>(v11842))
  t503 = (0x15 * extract<7:0>(v11842))
  t504 = (0x16 * extract<7:0>(v11842))
  t505 = (0x17 * extract<7:0>(v11842))
  t506 = (0x18 * extract<7:0>(v11842))
  t507 = (0x19 * extract<7:0>(v11842))
  t508 = (0x1a * extract<7:0>(v11842))
  t509 = (0x1b * extract<7:0>(v11842))
  t510 = (0x1c * extract<7:0>(v11842))
  t511 = (0x1d * extract<7:0>(v11842))
  t512 = (0x1e * extract<7:0>(v11842))
  t513 = (0x1f * extract<7:0>(v11842))
  t514 = (0x20 * extract<7:0>(v11842))
  t515 = (0x21 * extract<7:0>(v11842))
  t516 = (0x22 * extract<7:0>(v11842))
  t517 = (0x23 * extract<7:0>(v11842))
  t518 = (0x24 * extract<7:0>(v11842))
  t519 = (0x25 * extract<7:0>(v11842))
  t520 = (0x26 * extract<7:0>(v11842))
  t521 = (0x27 * extract<7:0>(v11842))
  t522 = (0x28 * extract<7:0>(v11842))
  t523 = (0x29 * extract<7:0>(v11842))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c95684: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eb3e1a: mov rbp, rsp
    rbp = v2770;

    // 0x180eb3e24: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180eb3e2c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180eb3e38: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180eb3e9c: imul rcx, r14
    rcx = v2909;

    // 0x180eb3ef2: add rdx, rcx
    rdx = v2987;

    // 0x180eb3ef9: mov r11, rcx
    r11 = v2987;

    // 0x180eb3f3a: mov r8, rsi
    r8 = v3064;

    // 0x180eb3f3d: xor r8, rdx
    r8 = v3085;

    // 0x180eb3f44: mov rax, r8
    rax = v3096;

    // 0x180eb3f4d: mov r15, r8
    r15 = v3096;

    // 0x180eb3f59: xor r15, r8
    r15 = v3096;

    // 0x180eb3f66: mov r9, rsi
    r9 = v3064;

    // 0x180eb3f69: xor r9, r8
    r9 = v3136;

    // 0x180eb3f70: mov rax, r9
    rax = v3147;

    // 0x180eb3f7d: mov rdx, r9
    rdx = v3147;

    // 0x180eb3f9d: mov r9, rsi
    r9 = v3064;

    // 0x180eb3fa7: xor r9, r8
    r9 = v3202;

    // 0x180eb3fae: mov rax, r9
    rax = v3224;

    // 0x180eb3fc8: mov rdx, r9
    rdx = v3224;

    // 0x180eb3fd4: xor rdx, r9
    rdx = v3224;

    // 0x180eb4001: xor rsi, r8
    rsi = v3324;

    // 0x180eb4008: mov rax, rsi
    rax = v3333;

    // 0x180eb4011: mov r10, rsi
    r10 = v3333;

    // 0x180eb4070: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2880;

    // 0x180eb4074: mov rax, rdx
    rax = v3463;

    // 0x180eb408b: imul rcx, r14
    rcx = v3477;

    // 0x180eb408f: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x180eb40a6: mov rcx, rdx
    rcx = v3463;

    // 0x180eb40b9: imul rax, r14
    rax = v3539;

    // 0x180eb40ca: mov r11, qword ptr [rbp - 0x68]
    r11 = v2794;

    // 0x180eb40ce: mov r14, r11
    r14 = v3561;

    // 0x180eb40d1: xor r14, r10
    r14 = v3559;

    // 0x180eb40d8: mov rsi, rbx
    rsi = v2807;

    // 0x180eb40e5: mov rdx, r14
    rdx = v3572;

    // 0x180eb40f0: mov r15, r14
    r15 = v3572;

    // 0x180eb4106: mov r13, r12
    r13 = v2673;

    // 0x180eb4109: mov r12, r11
    r12 = v3561;

    // 0x180eb410c: xor r12, rax
    r12 = v3641;

    // 0x180eb4113: mov rdx, r12
    rdx = v3654;

    // 0x180eb411b: xor r15, r14
    r15 = v3572;

    // 0x180eb4122: mov r10, r12
    r10 = v3654;

    // 0x180eb412e: xor r10, r12
    r10 = v3654;

    // 0x180eb4135: mov rcx, r10
    rcx = v3705;

    // 0x180eb414e: add rax, qword ptr [r13 + 0x50]
    rax = v2234;

    // 0x180eb41b0: mov r12, r11
    r12 = v3561;

    // 0x180eb41b3: xor r12, r15
    r12 = v3840;

    // 0x180eb41ba: mov rdx, r12
    rdx = v3851;

    // 0x180eb41d4: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x180eb41df: mov rax, qword ptr [r13 + 8]
    rax = v2059;

    // 0x180eb41ea: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x180eb41f5: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x180eb4200: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x180eb421c: mov rax, qword ptr [r13 + 0xb8]
    rax = v2054;

    // 0x180eb422a: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x180eb4238: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x180eb4254: mov rax, qword ptr [r13 + 0x120]
    rax = v2058;

    // 0x180eb426c: mov rax, qword ptr [rbp - 0x138]
    rax = v2950;

    // 0x180eb4273: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2929;

    // 0x180eb427a: mov rdi, r12
    rdi = v3851;

    // 0x180eb428d: mov r13, qword ptr [rbp - 0x50]
    r13 = v3705;

    // 0x180eb42d8: xor r11, rdi
    r11 = v4139;

    // 0x180eb42df: mov rdx, r11
    rdx = v4148;

    // 0x180eb42f5: mov r8, r11
    r8 = v4148;

    // 0x180eb4301: xor r8, r11
    r8 = v4148;

    // 0x180eb4339: mov r12, qword ptr [rbp - 0x48]
    r12 = v3758;

    // 0x180eb4345: mov rbx, rdx
    rbx = v4258;

    // 0x180eb4354: mov r15, qword ptr [rbp - 0x60]
    r15 = v2807;

    // 0x180eb438b: mov rdx, rdi
    rdx = v4343;

    // 0x180eb4395: mov r11, qword ptr [rbp - 0x18]
    r11 = v2880;

    // 0x180eb439c: sub r14, rcx
    r14 = v4360;

    // 0x180eb439f: mov r9, qword ptr [rbp - 0x70]
    r9 = v2792;

    // 0x180eb43a6: add r10, rcx
    r10 = v4378;

    // 0x180eb43a9: or rdx, rax
    rdx = v4345;

    // 0x180eb43ac: imul r14, rdx
    r14 = v4368;

    // 0x180eb43e7: sub rdi, r8
    rdi = v4459;

    // 0x180eb43ed: add rcx, r8
    rcx = v4475;

    // 0x180eb43f0: imul rdi, rdx
    rdi = v4467;

    // 0x180eb444b: sub rcx, r8
    rcx = v4571;

    // 0x180eb444e: mov rax, r9
    rax = v4376;

    // 0x180eb4454: add rdi, r8
    rdi = v4589;

    // 0x180eb4457: imul rcx, rdx
    rcx = v4579;

    // 0x180eb44ab: sub rdi, r9
    rdi = v4674;

    // 0x180eb44ae: imul rdi, rdx
    rdi = v4682;

    // 0x180eb44b5: add r13, r9
    r13 = v4694;

    // 0x180eb44c8: mov rdi, r12
    rdi = v4265;

    // 0x180eb44db: mov rdi, rax
    rdi = v4587;

    // 0x180eb44de: mov r8, rax
    r8 = v4587;

    // 0x180eb44ee: mov r14, qword ptr [rbp - 0x128]
    r14 = v4013;

    // 0x180eb44f5: mov rdx, r14
    rdx = v4769;

    // 0x180eb44f8: sub rdx, rax
    rdx = t1;

    // 0x180eb44fb: mov r11, qword ptr [rbp - 0x20]
    r11 = v2865;

    // 0x180eb44ff: imul rdx, r11
    rdx = v4773;

    // 0x180eb4503: sub rdi, rdx
    rdi = t2;

    // 0x180eb4510: add rax, rdi
    rax = t3;

    // 0x180eb4517: mov r9, rbx
    r9 = v4273;

    // 0x180eb451e: add rax, r10
    rax = v4797;

    // 0x180eb4525: add rax, rdx
    rax = v4783;

    // 0x180eb4528: lea rdx, [rax + rbp]
    rdx = t4;

    // 0x180eb452c: add rdx, -0x160
    rdx = t5;

    // 0x180eb453a: neg rax
    rax = t6;

    // 0x180eb453d: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4294;

    // 0x180eb4556: mov r10, qword ptr [rbp - 0x40]
    r10 = v3030;

    // 0x180eb455e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3007;

    // 0x180eb4588: add rdi, rdx
    rdi = v4920;

    // 0x180eb45a3: mov rsi, r14
    rsi = v4769;

    // 0x180eb45a6: mov rax, r8
    rax = v4749;

    // 0x180eb45a9: sub rsi, r8
    rsi = t7;

    // 0x180eb45ac: add rsi, rdx
    rsi = t8;

    // 0x180eb45bc: sub rsi, rdx
    rsi = t9;

    // 0x180eb45c9: add r8, rsi
    r8 = t10;

    // 0x180eb45e9: imul r8, r11
    r8 = v5044;

    // 0x180eb45ed: add r8, rdx
    r8 = t11;

    // 0x180eb45f0: sub rsi, r8
    rsi = t12;

    // 0x180eb45fd: add rdx, rsi
    rdx = t13;

    // 0x180eb4604: add rdx, r10
    rdx = v5101;

    // 0x180eb4607: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4324;

    // 0x180eb4612: mov r9, qword ptr [rbp - 0x18]
    r9 = v2880;

    // 0x180eb4616: mov rsi, r9
    rsi = v5127;

    // 0x180eb4619: sub rsi, r8
    rsi = t14;

    // 0x180eb461c: sub rsi, rdx
    rsi = v5131;

    // 0x180eb4629: add rdi, rsi
    rdi = t15;

    // 0x180eb462c: add r8, rax
    r8 = t16;

    // 0x180eb462f: add r8, rdx
    r8 = v5157;

    // 0x180eb4636: add r8, rdi
    r8 = v5165;

    // 0x180eb466a: imul rdi, r11
    rdi = v5224;

    // 0x180eb4695: add rcx, rsi
    rcx = v5280;

    // 0x180eb46ac: mov rcx, r9
    rcx = v5127;

    // 0x180eb46bf: imul rdx, r11
    rdx = v5324;

    // 0x180eb46c6: mov rbx, rax
    rbx = v5007;

    // 0x180eb46e0: mov rdx, rax
    rdx = v5367;

    // 0x180eb46f4: mov r14, rax
    r14 = v5387;

    // 0x180eb46f7: xor r14, r10
    r14 = v5389;

    // 0x180eb4709: mov rsi, r14
    rsi = v5400;

    // 0x180eb4712: mov r12, qword ptr [rbp - 0x48]
    r12 = v3758;

    // 0x180eb4719: mov r11, r14
    r11 = v5400;

    // 0x180eb473f: mov r12, rax
    r12 = v5387;

    // 0x180eb4742: xor r12, r14
    r12 = v5477;

    // 0x180eb4749: mov rsi, r12
    rsi = v5488;

    // 0x180eb4756: mov r10, r12
    r10 = v5488;

    // 0x180eb4762: xor r10, r12
    r10 = v5488;

    // 0x180eb4776: mov r12, rax
    r12 = v5387;

    // 0x180eb4779: mov r14, rax
    r14 = v5387;

    // 0x180eb4783: xor r12, rdi
    r12 = v5543;

    // 0x180eb478a: mov rsi, r12
    rsi = v5567;

    // 0x180eb47a4: mov r10, r12
    r10 = v5567;

    // 0x180eb47b0: xor r10, r12
    r10 = v5567;

    // 0x180eb47e9: mov r10, r14
    r10 = v5547;

    // 0x180eb47ec: xor r10, rax
    r10 = v5676;

    // 0x180eb47f3: mov rsi, r10
    rsi = v5687;

    // 0x180eb4806: mov r14, qword ptr [rbp - 0x120]
    r14 = v4514;

    // 0x180eb4811: mov r8, r10
    r8 = v5687;

    // 0x180eb484f: mov rdi, rcx
    rdi = v5778;

    // 0x180eb4878: add r8, rdx
    r8 = v5833;

    // 0x180eb488c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2880;

    // 0x180eb48ad: mov r9, qword ptr [rbp - 0x48]
    r9 = v3758;

    // 0x180eb48b1: mov rsi, r9
    rsi = v5898;

    // 0x180eb48c4: imul rdx, qword ptr [rbp - 0x20]
    rdx = v5881;

    // 0x180eb48e1: add r10, r14
    r10 = v5942;

    // 0x180eb48f1: mov rsi, r9
    rsi = v5898;

    // 0x180eb490b: add rax, rcx
    rax = v5995;

    // 0x180eb4916: sub rax, r10
    rax = v6003;

    // 0x180eb4930: mov r12, qword ptr [rbp - 0x140]
    r12 = v3064;

    // 0x180eb4937: xor r12, r11
    r12 = v6033;

    // 0x180eb493e: mov rsi, r12
    rsi = v6044;

    // 0x180eb494a: add rdx, r10
    rdx = v6059;

    // 0x180eb494d: mov rax, r12
    rax = v6044;

    // 0x180eb4959: mov r9, qword ptr [rbp - 0x98]
    r9 = v4294;

    // 0x180eb4964: add rdx, r14
    rdx = v6067;

    // 0x180eb4978: mov r8, qword ptr [rbp - 0x68]
    r8 = v2794;

    // 0x180eb497c: mov r13, r8
    r13 = v6120;

    // 0x180eb497f: xor r13, rcx
    r13 = v6118;

    // 0x180eb498f: mov rsi, r13
    rsi = v6131;

    // 0x180eb499b: mov r14, r13
    r14 = v6131;

    // 0x180eb49b1: mov r12, r8
    r12 = v6120;

    // 0x180eb49b4: xor r12, r11
    r12 = v6188;

    // 0x180eb49bb: mov rdi, r12
    rdi = v6199;

    // 0x180eb49d0: mov rsi, r12
    rsi = v6199;

    // 0x180eb49f4: mov rax, qword ptr [rbp - 0x30]
    rax = v5841;

    // 0x180eb4a29: sub rcx, r10
    rcx = v6324;

    // 0x180eb4a2c: imul rcx, rdi
    rcx = v6326;

    // 0x180eb4a5a: mov rsi, r8
    rsi = v6120;

    // 0x180eb4a5d: xor rsi, rdi
    rsi = v6385;

    // 0x180eb4a64: mov r11, rsi
    r11 = v6396;

    // 0x180eb4a74: mov r13, rsi
    r13 = v6396;

    // 0x180eb4a81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4844;

    // 0x180eb4a88: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4873;

    // 0x180eb4ac9: mov r12, r8
    r12 = v6120;

    // 0x180eb4acc: mov r11, r8
    r11 = v6120;

    // 0x180eb4acf: xor r11, r9
    r11 = v6512;

    // 0x180eb4ad6: mov rsi, r11
    rsi = v6525;

    // 0x180eb4ae8: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5177;

    // 0x180eb4aef: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5284;

    // 0x180eb4afa: mov r15, r11
    r15 = v6525;

    // 0x180eb4b03: shr r15, cl
    r15 = v6559;

    // 0x180eb4b10: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5346;

    // 0x180eb4b17: mov rcx, qword ptr [rcx + rsi]
    rcx = v5704;

    // 0x180eb4b29: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6268;

    // 0x180eb4b37: mov r8, qword ptr [rbp - 0x20]
    r8 = v2865;

    // 0x180eb4b6b: mov r9, rcx
    r9 = v6671;

    // 0x180eb4b7c: mov r8, r12
    r8 = v6514;

    // 0x180eb4b7f: xor r8, rdi
    r8 = v6677;

    // 0x180eb4b86: mov rsi, r8
    rsi = v6688;

    // 0x180eb4b91: mov r13, r9
    r13 = v6703;

    // 0x180eb4b98: mov rdx, r8
    rdx = v6688;

    // 0x180eb4bae: mov rdi, rdx
    rdi = v6752;

    // 0x180eb4bb8: mov rax, qword ptr [rbp - 0x10]
    rax = v6334;

    // 0x180eb4bbc: add rax, r10
    rax = v6772;

    // 0x180eb4bcd: mov r9, r15
    r9 = v6656;

    // 0x180eb4bd7: mov rsi, r9
    rsi = v6804;

    // 0x180eb4be2: mov r10, rdi
    r10 = v6759;

    // 0x180eb4be8: mov r8, r9
    r8 = v6804;

    // 0x180eb4c0e: mov r10, r15
    r10 = v6656;

    // 0x180eb4c18: mov rsi, r10
    rsi = v6877;

    // 0x180eb4c24: mov rdx, r10
    rdx = v6877;

    // 0x180eb4c30: xor rdx, r10
    rdx = v6877;

    // 0x180eb4c44: mov r11, r15
    r11 = v6656;

    // 0x180eb4c4e: mov rsi, r11
    rsi = v6943;

    // 0x180eb4c63: mov r8, r11
    r8 = v6943;

    // 0x180eb4c6f: xor r8, r11
    r8 = v6943;

    // 0x180eb4c83: mov r11, r15
    r11 = v6656;

    // 0x180eb4c8d: mov rsi, r11
    rsi = v7014;

    // 0x180eb4ca5: mov r14, rax
    r14 = v7038;

    // 0x180eb4caf: mov r8, r11
    r8 = v7014;

    // 0x180eb4cf3: mov r8, r12
    r8 = v6514;

    // 0x180eb4cf6: xor r8, rdx
    r8 = v7143;

    // 0x180eb4cfd: mov rsi, r8
    rsi = v7154;

    // 0x180eb4d05: add rdi, qword ptr [rbp - 0x10]
    rdi = v6774;

    // 0x180eb4d09: mov r10, r8
    r10 = v7154;

    // 0x180eb4d15: xor r10, r8
    r10 = v7154;

    // 0x180eb4d34: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4324;

    // 0x180eb4d46: mov r9, r10
    r9 = v7206;

    // 0x180eb4d4c: sub r9, rdx
    r9 = v7260;

    // 0x180eb4d59: mov rax, r15
    rax = v6656;

    // 0x180eb4d5c: mov r11, r15
    r11 = v6656;

    // 0x180eb4d66: mov rsi, r11
    rsi = v7289;

    // 0x180eb4d80: mov r9, r11
    r9 = v7289;

    // 0x180eb4d96: mov r14, rax
    r14 = v7278;

    // 0x180eb4da0: mov rsi, r14
    rsi = v7345;

    // 0x180eb4da9: xor r9, r11
    r9 = v7289;

    // 0x180eb4db0: mov r11, r14
    r11 = v7345;

    // 0x180eb4dd0: mov r14, rax
    r14 = v7278;

    // 0x180eb4dd3: mov r13, rax
    r13 = v7278;

    // 0x180eb4de4: mov rsi, r14
    rsi = v7431;

    // 0x180eb4dfd: mov r15, r14
    r15 = v7431;

    // 0x180eb4e09: xor r15, r14
    r15 = v7431;

    // 0x180eb4e1d: mov r14, r13
    r14 = v7411;

    // 0x180eb4e27: mov rsi, r14
    rsi = v7504;

    // 0x180eb4e3c: mov r15, r14
    r15 = v7504;

    // 0x180eb4e4b: xor r15, r14
    r15 = v7504;

    // 0x180eb4e62: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4273;

    // 0x180eb4e71: mov r14, qword ptr [rbp - 0x98]
    r14 = v4294;

    // 0x180eb4e7b: mov r15, qword ptr [rbp - 0x60]
    r15 = v2807;

    // 0x180eb4e86: add r10, rdi
    r10 = v7169;

    // 0x180eb4ebd: mov rbx, qword ptr [rbp - 0x118]
    rbx = v5387;

    // 0x180eb4ec4: xor rbx, r11
    rbx = v7679;

    // 0x180eb4ecb: mov rsi, rbx
    rsi = v7690;

    // 0x180eb4ed3: mov r12, rbx
    r12 = v7690;

    // 0x180eb4ef4: mov rcx, r12
    rcx = v7734;

    // 0x180eb4efa: sub rcx, rdx
    rcx = v7754;

    // 0x180eb4efd: sub rcx, r8
    rcx = v7762;

    // 0x180eb4f00: sub rcx, r9
    rcx = v7770;

    // 0x180eb4f17: add r10, r9
    r10 = v7796;

    // 0x180eb4f27: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5778;

    // 0x180eb4f35: mov r10, rcx
    r10 = v7831;

    // 0x180eb4f38: add rsi, rdx
    rsi = v7814;

    // 0x180eb4f50: mov r12, qword ptr [rbp - 0x88]
    r12 = v3896;

    // 0x180eb4f57: imul rdi, r12
    rdi = t17;

    // 0x180eb4f5b: mov r8, qword ptr [rbp - 0x58]
    r8 = v6306;

    // 0x180eb4f5f: mov r11, r8
    r11 = v7873;

    // 0x180eb4f62: imul r11, r12
    r11 = v7867;

    // 0x180eb4f70: mov rcx, r11
    rcx = v7877;

    // 0x180eb4f73: imul rcx, rdx
    rcx = t18;

    // 0x180eb4f77: add rcx, rdi
    rcx = t19;

    // 0x180eb4f7a: imul r11, rsi
    r11 = t20;

    // 0x180eb4fa6: imul rsi, r12
    rsi = t21;

    // 0x180eb4faa: add rsi, r11
    rsi = t22;

    // 0x180eb4fad: mov r9, qword ptr [rbp - 0x18]
    r9 = v6703;

    // 0x180eb4fb5: add rcx, rsi
    rcx = v7889;

    // 0x180eb4fbc: imul rdi, r12
    rdi = t23;

    // 0x180eb4fc0: add rdi, r13
    rdi = t24;

    // 0x180eb4fc3: add rdi, r11
    rdi = t25;

    // 0x180eb4fc6: sub rdi, rsi
    rdi = v7970;

    // 0x180eb4fc9: sub r11, rsi
    r11 = v7897;

    // 0x180eb4fcc: imul rdx, r12
    rdx = t26;

    // 0x180eb4fd0: add r11, rdx
    r11 = t27;

    // 0x180eb4fd3: mov r14, qword ptr [rbp - 0x38]
    r14 = v7236;

    // 0x180eb4fdb: add rcx, rdi
    rcx = v7948;

    // 0x180eb4fde: sub r11, rdi
    r11 = v7998;

    // 0x180eb4fe1: mov rax, r10
    rax = v7842;

    // 0x180eb4fe4: mov r15, qword ptr [rbp - 0x28]
    r15 = v7582;

    // 0x180eb4fe8: or rax, r15
    rax = v8030;

    // 0x180eb4ff2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7637;

    // 0x180eb4ff6: or rax, rbx
    rax = v8050;

    // 0x180eb5001: add r11, rcx
    r11 = v8012;

    // 0x180eb5019: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3909;

    // 0x180eb5020: imul rdi, rdx
    rdi = t28;

    // 0x180eb5024: mov rcx, r9
    rcx = v7942;

    // 0x180eb5027: or rcx, r8
    rcx = v7873;

    // 0x180eb502e: mov r11, r8
    r11 = v7873;

    // 0x180eb5031: imul rcx, rdx
    rcx = v8097;

    // 0x180eb5035: mov r9, rdx
    r9 = v8097;

    // 0x180eb5042: mov rdx, rcx
    rdx = v8125;

    // 0x180eb5045: imul rdx, r8
    rdx = t29;

    // 0x180eb5049: add rdx, rdi
    rdx = t30;

    // 0x180eb504c: imul rcx, rsi
    rcx = t31;

    // 0x180eb5054: imul rdi, r9
    rdi = t32;

    // 0x180eb5058: imul r9, r8
    r9 = t33;

    // 0x180eb505c: add r13, rdi
    r13 = t34;

    // 0x180eb505f: add r13, rcx
    r13 = t35;

    // 0x180eb5066: mov rsi, rcx
    rsi = v8147;

    // 0x180eb5069: sub rsi, r13
    rsi = v8181;

    // 0x180eb506c: add rsi, r9
    rsi = t36;

    // 0x180eb506f: add rcx, rdi
    rcx = t37;

    // 0x180eb5072: mov rdi, rsi
    rdi = v8191;

    // 0x180eb5079: mov r9, qword ptr [rbp - 0x170]
    r9 = v7278;

    // 0x180eb5080: add rcx, r9
    rcx = t38;

    // 0x180eb5083: sub rcx, rdi
    rcx = v8215;

    // 0x180eb5086: sub rcx, r13
    rcx = v8223;

    // 0x180eb5089: add r13, rdx
    r13 = v8139;

    // 0x180eb508c: sub rsi, rdi
    rsi = v8191;

    // 0x180eb508f: add r13, rdi
    r13 = v8239;

    // 0x180eb5096: mov r15, rbx
    r15 = v8050;

    // 0x180eb5099: sub rsi, rcx
    rsi = v8247;

    // 0x180eb509c: add r13, rcx
    r13 = v8255;

    // 0x180eb50a3: mov r14, r10
    r14 = v7842;

    // 0x180eb50aa: add r13, rsi
    r13 = v8277;

    // 0x180eb50be: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3922;

    // 0x180eb50c5: imul rsi, rdi
    rsi = t39;

    // 0x180eb50c9: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6579;

    // 0x180eb50d0: sub rsi, rcx
    rsi = t40;

    // 0x180eb50d3: mov rax, qword ptr [rbp - 0xa8]
    rax = v3398;

    // 0x180eb50de: add rsi, rcx
    rsi = v8329;

    // 0x180eb50e1: mov r8, r12
    r8 = v7867;

    // 0x180eb50e4: sub r8, rsi
    r8 = t41;

    // 0x180eb50e7: imul r8, r11
    r8 = v8355;

    // 0x180eb50f5: imul r10, r12
    r10 = t42;

    // 0x180eb50f9: sub r10, rsi
    r10 = t43;

    // 0x180eb5106: imul rbx, qword ptr [rbp - 0xb0]
    rbx = t44;

    // 0x180eb510e: sub rbx, r9
    rbx = t45;

    // 0x180eb5115: add rbx, r9
    rbx = v8213;

    // 0x180eb511b: sub rdi, rsi
    rdi = t46;

    // 0x180eb511e: movzx ecx, r12w
    rcx = t47;

    // 0x180eb5122: sub rcx, rsi
    rcx = t48;

    // 0x180eb5125: lea rdx, [rsi + r8]
    rdx = t49;

    // 0x180eb5129: sub r10, r8
    r10 = t50;

    // 0x180eb512c: sub r9, r8
    r9 = t51;

    // 0x180eb512f: mov rsi, rdi
    rsi = v8415;

    // 0x180eb5132: sub rsi, r8
    rsi = t52;

    // 0x180eb5135: sub rcx, r8
    rcx = t53;

    // 0x180eb513d: add rdx, r10
    rdx = v8435;

    // 0x180eb5140: sub r9, r10
    r9 = v8445;

    // 0x180eb5143: sub rsi, r10
    rsi = v8455;

    // 0x180eb5146: sub rcx, r10
    rcx = v8463;

    // 0x180eb514e: add rdx, r9
    rdx = v8475;

    // 0x180eb5151: sub rsi, r9
    rsi = v8491;

    // 0x180eb5154: sub rcx, r9
    rcx = v8499;

    // 0x180eb5157: mov rax, rsi
    rax = v8519;

    // 0x180eb515f: add rdx, rax
    rdx = v8511;

    // 0x180eb5162: sub rcx, rax
    rcx = v8527;

    // 0x180eb5165: sub rsi, rax
    rsi = v8519;

    // 0x180eb516c: add rdx, rcx
    rdx = v8541;

    // 0x180eb516f: sub rsi, rcx
    rsi = v8557;

    // 0x180eb5176: add rsi, rdx
    rsi = v8569;

    // 0x180eb5180: mov rax, qword ptr [rbp - 0x60]
    rax = v2807;

    // 0x180eb518b: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v3961;

    // 0x180eb5192: mov edx, r12d
    rdx = t54;

    // 0x180eb5195: and edx, ecx
    rdx = t55;

    // 0x180eb51a3: lea eax, [rax + rdx*2]
    rax = t56;

    // 0x180eb51ac: mov edx, r12d
    rdx = t57;

    // 0x180eb51af: and edx, r13d
    rdx = t58;

    // 0x180eb51b2: add ecx, r12d
    rcx = t59;

    // 0x180eb51b5: and ecx, r13d
    rcx = t60;

    // 0x180eb51b8: neg eax
    rax = t61;

    // 0x180eb51ba: lea r11d, [r12 + rax]
    r11 = t62;

    // 0x180eb51be: add r11d, 0xb30ae
    r11 = t63;

    // 0x180eb51c5: and r11d, r13d
    r11 = t64;

    // 0x180eb51c8: mov rsi, r12
    rsi = v8619;

    // 0x180eb51cb: shr rsi, 0x15
    rsi = t65;

    // 0x180eb51cf: mov r9d, esi
    r9 = t66;

    // 0x180eb51d2: and r9d, r13d
    r9 = t67;

    // 0x180eb51d5: mov rax, r12
    rax = v8619;

    // 0x180eb51d8: shr rax, 0x14
    rax = t68;

    // 0x180eb51dc: and eax, 0x2f6c0
    rax = t69;

    // 0x180eb51e7: seta r8b
    r8 = t70;

    // 0x180eb51ed: adc esi, 0x17b60
    rsi = t71;

    // 0x180eb51f3: mov ecx, esi
    rcx = t71;

    // 0x180eb51f5: sub ecx, eax
    rcx = t72;

    // 0x180eb51f7: sub ecx, r8d
    rcx = t73;

    // 0x180eb51fa: mov edi, ecx
    rdi = t73;

    // 0x180eb51fc: shl rcx, 0x15
    rcx = t74;

    // 0x180eb5200: or r11, rcx
    r11 = t75;

    // 0x180eb5203: and edi, r13d
    rdi = t76;

    // 0x180eb5206: mov r10, r12
    r10 = v8619;

    // 0x180eb5209: shr r10, 0x2a
    r10 = t77;

    // 0x180eb520d: mov r15d, r10d
    r15 = t78;

    // 0x180eb5210: and r15d, r13d
    r15 = t79;

    // 0x180eb5213: mov r14, r12
    r14 = v8619;

    // 0x180eb5216: shr r14, 0x29
    r14 = t80;

    // 0x180eb521a: and r14d, 0x181ddc
    r14 = t81;

    // 0x180eb5221: and esi, r13d
    rsi = t82;

    // 0x180eb5226: or eax, r8d
    rax = t83;

    // 0x180eb5229: sete cl
    rcx = t84;

    // 0x180eb522c: mov eax, ecx
    rax = t85;

    // 0x180eb522e: and eax, r8d
    rax = t86;

    // 0x180eb5235: seta dl
    rdx = t87;

    // 0x180eb5238: or eax, edx
    rax = t88;

    // 0x180eb523d: adc r10d, 0xc0eee
    r10 = t89;

    // 0x180eb524e: and rsi, r11
    rsi = t90;

    // 0x180eb5251: mov edi, r10d
    rdi = t89;

    // 0x180eb5254: sub edi, r14d
    rdi = t91;

    // 0x180eb5257: sub edi, eax
    rdi = t92;

    // 0x180eb5259: mov r9d, edi
    r9 = t92;

    // 0x180eb525c: shl rdi, 0x2a
    rdi = t93;

    // 0x180eb5260: or rsi, rdi
    rsi = t94;

    // 0x180eb5263: and r9d, r13d
    r9 = t95;

    // 0x180eb5266: and r10d, r13d
    r10 = t96;

    // 0x180eb5269: mov rdi, r12
    rdi = v8619;

    // 0x180eb526c: mov r13, r12
    r13 = v8619;

    // 0x180eb526f: shr rdi, 0x3f
    rdi = t97;

    // 0x180eb5276: seta r11b
    r11 = t98;

    // 0x180eb527a: xor r11b, dil
    r11 = t99;

    // 0x180eb527d: and cl, r8b
    rcx = t100;

    // 0x180eb5280: or dl, cl
    rdx = t101;

    // 0x180eb5282: or eax, r14d
    rax = t102;

    // 0x180eb5285: neg eax
    rax = t103;

    // 0x180eb528c: sete al
    rax = t104;

    // 0x180eb528f: and al, dl
    rax = t105;

    // 0x180eb5294: seta cl
    rcx = t106;

    // 0x180eb5297: or cl, al
    rcx = t107;

    // 0x180eb5299: xor cl, r11b
    rcx = t108;

    // 0x180eb529c: movzx eax, cl
    rax = t109;

    // 0x180eb529f: shl rax, 0x3f
    rax = t110;

    // 0x180eb52a3: btr rsi, 0x3f
    rsi = t111;

    // 0x180eb52a8: or rsi, rax
    rsi = t112;

    // 0x180eb52ab: mov r8, qword ptr [rbp - 0x198]
    r8 = v5804;

    // 0x180eb52c3: imul rcx, rsi
    rcx = t113;

    // 0x180eb52c7: sub rsi, rbx
    rsi = t114;

    // 0x180eb52ca: mov r11, qword ptr [rbp - 0x58]
    r11 = v6306;

    // 0x180eb52ce: imul rsi, r11
    rsi = v9145;

    // 0x180eb52d2: sub rcx, rbx
    rcx = t115;

    // 0x180eb52d5: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3987;

    // 0x180eb52dc: sub rdi, rbx
    rdi = t116;

    // 0x180eb52df: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3935;

    // 0x180eb52e6: sub rdx, rbx
    rdx = t117;

    // 0x180eb52e9: lea rax, [rbx + rsi]
    rax = t118;

    // 0x180eb52ed: sub rcx, rsi
    rcx = t119;

    // 0x180eb52f0: sub rdi, rsi
    rdi = t120;

    // 0x180eb52f3: sub rdx, rsi
    rdx = t121;

    // 0x180eb52f6: sub r8, rsi
    r8 = t122;

    // 0x180eb52f9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6703;

    // 0x180eb5301: add rax, rcx
    rax = v9187;

    // 0x180eb5304: sub rdi, rcx
    rdi = v9197;

    // 0x180eb5307: sub rdx, rcx
    rdx = v9205;

    // 0x180eb530a: sub r8, rcx
    r8 = v9213;

    // 0x180eb530d: mov r15, qword ptr [rbp - 0x38]
    r15 = v7236;

    // 0x180eb5315: add rax, rdi
    rax = v9227;

    // 0x180eb5318: sub rdx, rdi
    rdx = v9243;

    // 0x180eb531b: sub r8, rdi
    r8 = v9251;

    // 0x180eb531e: mov rcx, rdx
    rcx = v9273;

    // 0x180eb5321: mov r12, qword ptr [rbp - 0x28]
    r12 = v7582;

    // 0x180eb5329: add rax, rcx
    rax = v9265;

    // 0x180eb532c: sub r8, rcx
    r8 = v9281;

    // 0x180eb532f: sub rdx, rcx
    rdx = v9273;

    // 0x180eb5337: add rax, r8
    rax = v9297;

    // 0x180eb533a: sub rdx, r8
    rdx = v9313;

    // 0x180eb533d: mov r14, qword ptr [rbp - 0x40]
    r14 = v7842;

    // 0x180eb5345: add rdx, rax
    rdx = v9325;

    // 0x180eb534f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8105;

    // 0x180eb5353: or rcx, r15
    rcx = v9366;

    // 0x180eb5356: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8052;

    // 0x180eb535a: or rcx, rdx
    rcx = v9368;

    // 0x180eb5367: imul rax, rcx
    rax = v9384;

    // 0x180eb5392: imul rax, rcx
    rax = v9426;

    // 0x180eb53a3: imul rcx, r13
    rcx = v9003;

    // 0x180eb53ae: mov rax, qword ptr [rbp - 0x30]
    rax = v6658;

    // 0x180eb53b2: or rax, qword ptr [rbp - 0x148]
    rax = v9457;

    // 0x180eb53b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6372;

    // 0x180eb53c3: mov rax, qword ptr [rbp - 0x90]
    rax = v6490;

    // 0x180eb53cd: or rax, r15
    rax = v9477;

    // 0x180eb53d0: or rax, rdx
    rax = v9484;

    // 0x180eb53dd: imul rcx, rax
    rcx = v9498;

    // 0x180eb53fc: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3974;

    // 0x180eb5403: imul rdi, r9
    rdi = t123;

    // 0x180eb5407: mov rsi, r11
    rsi = v9153;

    // 0x180eb540a: imul rsi, r9
    rsi = v9518;

    // 0x180eb5418: mov rax, rsi
    rax = v9526;

    // 0x180eb541b: imul rax, rcx
    rax = t124;

    // 0x180eb541f: add rax, rdi
    rax = t125;

    // 0x180eb5422: imul rsi, rdx
    rsi = t126;

    // 0x180eb5430: imul rdx, r9
    rdx = t127;

    // 0x180eb5434: add rdx, rsi
    rdx = t128;

    // 0x180eb543b: add rax, rdx
    rax = v9538;

    // 0x180eb543e: sub rsi, rdx
    rsi = v9546;

    // 0x180eb544b: mov r8, qword ptr [rbp - 0x60]
    r8 = v2807;

    // 0x180eb5463: imul rdi, r9
    rdi = t129;

    // 0x180eb5467: imul r9, rcx
    r9 = t130;

    // 0x180eb546b: add rdi, rsi
    rdi = t131;

    // 0x180eb5477: mov r8, qword ptr [rbp - 0x88]
    r8 = v3896;

    // 0x180eb547e: shr r8, cl
    r8 = t132;

    // 0x180eb5481: add r9, rsi
    r9 = t133;

    // 0x180eb5484: add rdx, rdi
    rdx = t134;

    // 0x180eb5487: add r8, rdi
    r8 = t135;

    // 0x180eb548e: add rax, rdx
    rax = v9568;

    // 0x180eb5491: mov rsi, r9
    rsi = v9649;

    // 0x180eb5494: sub rsi, rdx
    rsi = v9685;

    // 0x180eb5497: sub r8, rdx
    r8 = v9665;

    // 0x180eb549a: mov rcx, rsi
    rcx = v9687;

    // 0x180eb54a1: add rax, rcx
    rax = v9677;

    // 0x180eb54a4: sub r8, rcx
    r8 = v9695;

    // 0x180eb54a7: sub rsi, rcx
    rsi = v9687;

    // 0x180eb54aa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7637;

    // 0x180eb54b2: add rax, r8
    rax = v9709;

    // 0x180eb54b5: sub rsi, r8
    rsi = v9725;

    // 0x180eb54bc: add rsi, rax
    rsi = v9739;

    // 0x180eb54c6: mov r14, qword ptr [rbp - 0x70]
    r14 = v2792;

    // 0x180eb54ca: imul r10, r14
    r10 = v9778;

    // 0x180eb54d5: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x180eb54d9: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v4000;

    // 0x180eb54e0: sub r8, rcx
    r8 = v9797;

    // 0x180eb54e3: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4343;

    // 0x180eb54ea: or r10, rdx
    r10 = v9807;

    // 0x180eb5504: mov rdi, rcx
    rdi = v9795;

    // 0x180eb5507: mov r9, rcx
    r9 = v9795;

    // 0x180eb550a: xor rdi, rdx
    rdi = v9833;

    // 0x180eb5511: mov rsi, rdi
    rsi = v9846;

    // 0x180eb551c: mov r11, qword ptr [rbp - 0x48]
    r11 = v7114;

    // 0x180eb5523: or r11, r10
    r11 = v9809;

    // 0x180eb5526: mov rax, rdi
    rax = v9846;

    // 0x180eb5532: or r11, qword ptr [rbp - 0x180]
    r11 = v9872;

    // 0x180eb5539: imul r11, r8
    r11 = v9799;

    // 0x180eb554a: mov r8, r9
    r8 = v9837;

    // 0x180eb554d: xor r9, rdi
    r9 = v9915;

    // 0x180eb5554: mov rsi, r9
    rsi = v9926;

    // 0x180eb5560: mov rdx, r9
    rdx = v9926;

    // 0x180eb5590: add r11, r8
    r11 = v9904;

    // 0x180eb55a0: mov r8, r14
    r8 = v9778;

    // 0x180eb55a9: mov rsi, r14
    rsi = v9778;

    // 0x180eb55b0: mov r9, rax
    r9 = v9992;

    // 0x180eb55d4: mov r9, r8
    r9 = v10030;

    // 0x180eb5614: mov rax, qword ptr [rbp - 0x1d0]
    rax = v3818;

    // 0x180eb561e: mov r15, qword ptr [rbp - 0x1c0]
    r15 = v4234;

    // 0x180eb562c: or r15, rax
    r15 = v10235;

    // 0x180eb5647: mov r12, qword ptr [rbp - 0x118]
    r12 = v5387;

    // 0x180eb564e: mov r9, r12
    r9 = v10257;

    // 0x180eb5651: xor r9, rdi
    r9 = v10255;

    // 0x180eb5658: mov rax, r9
    rax = v10268;

    // 0x180eb5671: mov r10, qword ptr [rbp - 0x128]
    r10 = v4013;

    // 0x180eb5678: add r10, r14
    r10 = t136;

    // 0x180eb567b: mov rdx, r9
    rdx = v10268;

    // 0x180eb5691: mov rcx, r12
    rcx = v10257;

    // 0x180eb5694: xor rcx, rsi
    rcx = v10319;

    // 0x180eb569b: mov rax, rcx
    rax = v10330;

    // 0x180eb569e: mov r12, rcx
    r12 = v10330;

    // 0x180eb56a6: imul r10, r15
    r10 = v10293;

    // 0x180eb56aa: xor rdx, r9
    rdx = v10268;

    // 0x180eb56ad: mov r9, r12
    r9 = v10336;

    // 0x180eb56bd: xor r9, r12
    r9 = v10336;

    // 0x180eb56e1: add r11, r10
    r11 = t137;

    // 0x180eb56f5: mov rdx, r8
    rdx = v10030;

    // 0x180eb56fc: mov r15, rax
    r15 = v10409;

    // 0x180eb5732: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v3643;

    // 0x180eb5739: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7844;

    // 0x180eb5744: mov rsi, qword ptr [rbp - 0x188]
    rsi = v8074;

    // 0x180eb5750: mov rsi, qword ptr [rbp - 0x168]
    rsi = v8302;

    // 0x180eb575c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8589;

    // 0x180eb5768: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9347;

    // 0x180eb5777: mov rsi, qword ptr [rbp - 0x80]
    rsi = v9411;

    // 0x180eb5783: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9442;

    // 0x180eb5792: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9780;

    // 0x180eb57a1: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9759;

    // 0x180eb57b0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10000;

    // 0x180eb57fb: sub rcx, r10
    rcx = t138;

    // 0x180eb57fe: mov r9, qword ptr [rbp - 0x40]
    r9 = v7842;

    // 0x180eb5806: add rcx, r11
    rcx = v10417;

    // 0x180eb5811: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2950;

    // 0x180eb5818: mov rax, qword ptr [rbp - 0x1f0]
    rax = v4100;

    // 0x180eb581f: sub rsi, rax
    rsi = v10805;

    // 0x180eb5822: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3398;

    // 0x180eb582d: add rsi, rax
    rsi = v10807;

    // 0x180eb583a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x180eb5842: sub rcx, rsi
    rcx = v10833;

    // 0x180eb5845: mov rdx, rcx
    rdx = v10839;

    // 0x180eb5848: mov r14, qword ptr [rbp - 0x58]
    r14 = v6306;

    // 0x180eb5850: sub rax, rsi
    rax = v10835;

    // 0x180eb5853: sub rax, rdx
    rax = v10855;

    // 0x180eb5856: mov r15, qword ptr [rbp - 0x18]
    r15 = v6703;

    // 0x180eb585e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4514;

    // 0x180eb5865: sub rdi, rsi
    rdi = v10877;

    // 0x180eb5868: sub rdi, rdx
    rdi = v10879;

    // 0x180eb586b: sub rdi, rax
    rdi = v10887;

    // 0x180eb586e: add rax, rdx
    rax = v10851;

    // 0x180eb5871: mov r10, qword ptr [rbp - 0x38]
    r10 = v7236;

    // 0x180eb5879: sub rcx, rax
    rcx = v10839;

    // 0x180eb587c: sub rcx, rdi
    rcx = v10917;

    // 0x180eb5884: add rax, rsi
    rax = v10823;

    // 0x180eb5887: add rax, rdi
    rax = v10913;

    // 0x180eb588a: add rax, rcx
    rax = v10933;

    // 0x180eb589e: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v4126;

    // 0x180eb58ad: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4294;

    // 0x180eb58b4: mov rax, qword ptr [rbp - 0x60]
    rax = v2807;

    // 0x180eb58bc: mov rdx, rcx
    rdx = v11008;

    // 0x180eb58bf: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6372;

    // 0x180eb58c9: mov rax, qword ptr [rbp - 0x148]
    rax = v2835;

    // 0x180eb58da: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6490;

    // 0x180eb58ee: or rcx, rdx
    rcx = v11015;

    // 0x180eb590a: or rcx, r10
    rcx = v10911;

    // 0x180eb590d: mov rdi, r10
    rdi = v10911;

    // 0x180eb5910: or rcx, rax
    rcx = v11089;

    // 0x180eb5913: mov rax, rcx
    rax = v11105;

    // 0x180eb591d: mov rsi, qword ptr [rbp - 0x210]
    rsi = v3435;

    // 0x180eb5928: add rdx, rsi
    rdx = v11121;

    // 0x180eb592b: add rax, qword ptr [rbp - 0x1d8]
    rax = v4920;

    // 0x180eb5960: add rax, qword ptr [rbp - 0x140]
    rax = v3064;

    // 0x180eb596f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6752;

    // 0x180eb5976: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7206;

    // 0x180eb598d: mov r8, qword ptr [rbp - 0x28]
    r8 = v7582;

    // 0x180eb5995: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7734;

    // 0x180eb599f: sub rcx, rax
    rcx = v11230;

    // 0x180eb59a2: mov rsi, rcx
    rsi = v11238;

    // 0x180eb59b9: add rdx, rax
    rdx = v11258;

    // 0x180eb59cd: mov r10, r9
    r10 = v10780;

    // 0x180eb59d0: add rax, rcx
    rax = v11276;

    // 0x180eb59f3: add rax, rcx
    rax = v11315;

    // 0x180eb59f6: imul rax, r14
    rax = v11317;

    // 0x180eb5a0e: sub rcx, rdx
    rcx = v11329;

    // 0x180eb5a22: sub rcx, rsi
    rcx = v11351;

    // 0x180eb5a36: sub rcx, rdi
    rcx = v11373;

    // 0x180eb5a4b: sub rcx, r8
    rcx = v11395;

    // 0x180eb5a66: add rax, rdx
    rax = v11439;

    // 0x180eb5a69: add rax, rsi
    rax = v11447;

    // 0x180eb5a6c: add rax, rdi
    rax = v11455;

    // 0x180eb5a6f: add rax, r8
    rax = v11463;

    // 0x180eb5a72: add rax, r9
    rax = v11471;

    // 0x180eb5a8c: pop rbp
    rbp = v2057;

    // 0x1803b3a8b: mov rsp, r12
    rsp = v10563;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10578;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10591;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10604;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10617;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10630;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10643;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10669;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10682;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10786;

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
    rax = v10953;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11181;

    // 0x18006d77f: mov rsi, rcx
    rsi = v11545;

    // 0x18006d796: mov r8, rdx
    r8 = v11547;

    // 0x18006d799: imul r8, rax
    r8 = t139;

    // 0x18006d79d: mov r15, r8
    r15 = v11709;

    // 0x18006d7a0: shr r15, 0x20
    r15 = t140;

    // 0x18006d7a4: mov rcx, r8
    rcx = v11709;

    // 0x18006d7a7: shr rcx, 0x3c
    rcx = t141;

    // 0x18006d7ab: shr r15, cl
    r15 = t142;

    // 0x18006d7ae: xor r15, r8
    r15 = t143;

    // 0x18006d7b1: imul r15, rax
    r15 = t144;

    // 0x18006d7b5: xor r15, rdx
    r15 = t145;

    // 0x18006d7d3: imul rax, r15
    rax = t146;

    // 0x18006d7e1: xor rdi, rdx
    rdi = t147;

    // 0x18006d7e4: xor rdi, rax
    rdi = t148;

    // 0x18006d7f1: imul rax, r15
    rax = t149;

    // 0x18006d7ff: xor rbx, rax
    rbx = t150;

    // 0x18006d83f: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18006d846: shr r9, 9
    r9 = 0x0;

    // 0x18006d84a: imul r15, r14
    r15 = t151;

    // 0x18006d855: sub rax, r15
    rax = t152;

    // 0x18006d858: mov rcx, rdi
    rcx = v11788;

    // 0x18006d85b: mov rdx, rbx
    rdx = v11803;

    // 0x18006d862: pop rbx
    rbx = v11565;

    // 0x18006d863: pop rdi
    rdi = v11531;

    // 0x18006d864: pop rsi
    rsi = v11573;

    // 0x18006d865: pop r12
    r12 = v11567;

    // 0x18006d867: pop r13
    r13 = v11577;

    // 0x18006d869: pop r14
    r14 = v11557;

    // 0x18006d86b: pop r15
    r15 = v11553;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee7f = t160;
    *(uint8_t*)0x7fff001fee7e = t161;
    *(uint8_t*)0x7fff001fee7d = t162;
    *(uint8_t*)0x7fff001fee7c = t163;
    *(uint8_t*)0x7fff001fee7b = t164;
    *(uint8_t*)0x7fff001fee7a = t165;
    *(uint8_t*)0x7fff001fee79 = t166;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t167;
    *(uint8_t*)0x7fff001fee26 = t168;
    *(uint8_t*)0x7fff001fee25 = t169;
    *(uint8_t*)0x7fff001fee24 = t170;
    *(uint8_t*)0x7fff001fee23 = t171;
    *(uint8_t*)0x7fff001fee22 = t172;
    *(uint8_t*)0x7fff001fee21 = t173;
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
    *(uint8_t*)0x7fff001feebf = t174;
    *(uint8_t*)0x7fff001feebe = t175;
    *(uint8_t*)0x7fff001feebd = t176;
    *(uint8_t*)0x7fff001feebc = t177;
    *(uint8_t*)0x7fff001feebb = t178;
    *(uint8_t*)0x7fff001feeba = t179;
    *(uint8_t*)0x7fff001feeb9 = t180;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t181;
    *(uint8_t*)0x7fff001feec6 = t182;
    *(uint8_t*)0x7fff001feec5 = t183;
    *(uint8_t*)0x7fff001feec4 = t184;
    *(uint8_t*)0x7fff001feec3 = t185;
    *(uint8_t*)0x7fff001feec2 = t186;
    *(uint8_t*)0x7fff001feec1 = t187;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t188;
    *(uint8_t*)0x7fff001feee6 = t189;
    *(uint8_t*)0x7fff001feee5 = t190;
    *(uint8_t*)0x7fff001feee4 = t191;
    *(uint8_t*)0x7fff001feee3 = t192;
    *(uint8_t*)0x7fff001feee2 = t193;
    *(uint8_t*)0x7fff001feee1 = t194;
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
    *(uint8_t*)0x7fff001feeff = t195;
    *(uint8_t*)0x7fff001feefe = t196;
    *(uint8_t*)0x7fff001feefd = t197;
    *(uint8_t*)0x7fff001feefc = t198;
    *(uint8_t*)0x7fff001feefb = t199;
    *(uint8_t*)0x7fff001feefa = t200;
    *(uint8_t*)0x7fff001feef9 = t201;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t202;
    *(uint8_t*)0x7fff001fef0e = t203;
    *(uint8_t*)0x7fff001fef0d = t204;
    *(uint8_t*)0x7fff001fef0c = t205;
    *(uint8_t*)0x7fff001fef0b = t206;
    *(uint8_t*)0x7fff001fef0a = t207;
    *(uint8_t*)0x7fff001fef09 = t208;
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
    *(uint8_t*)0x7fff001fef37 = t209;
    *(uint8_t*)0x7fff001fef36 = t210;
    *(uint8_t*)0x7fff001fef35 = t211;
    *(uint8_t*)0x7fff001fef34 = t212;
    *(uint8_t*)0x7fff001fef33 = t213;
    *(uint8_t*)0x7fff001fef32 = t214;
    *(uint8_t*)0x7fff001fef31 = t215;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t216;
    *(uint8_t*)0x7fff001fef66 = t217;
    *(uint8_t*)0x7fff001fef65 = t218;
    *(uint8_t*)0x7fff001fef64 = t219;
    *(uint8_t*)0x7fff001fef63 = t220;
    *(uint8_t*)0x7fff001fef62 = t221;
    *(uint8_t*)0x7fff001fef61 = t222;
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
    *(uint8_t*)0x7fff001fef7f = t223;
    *(uint8_t*)0x7fff001fef7e = t224;
    *(uint8_t*)0x7fff001fef7d = t225;
    *(uint8_t*)0x7fff001fef7c = t226;
    *(uint8_t*)0x7fff001fef7b = t227;
    *(uint8_t*)0x7fff001fef7a = t228;
    *(uint8_t*)0x7fff001fef79 = t229;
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
    *(uint8_t*)0x7fff001fefbf = t230;
    *(uint8_t*)0x7fff001fefbe = t231;
    *(uint8_t*)0x7fff001fefbd = t232;
    *(uint8_t*)0x7fff001fefbc = t233;
    *(uint8_t*)0x7fff001fefbb = t234;
    *(uint8_t*)0x7fff001fefba = t235;
    *(uint8_t*)0x7fff001fefb9 = t236;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fac6e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c95695: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c956a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eb3e19: push rbp
    *(uint8_t*)0x7fff001fee37 = t230;
    *(uint8_t*)0x7fff001fee36 = t231;
    *(uint8_t*)0x7fff001fee35 = t232;
    *(uint8_t*)0x7fff001fee34 = t233;
    *(uint8_t*)0x7fff001fee33 = t234;
    *(uint8_t*)0x7fff001fee32 = t235;
    *(uint8_t*)0x7fff001fee31 = t236;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eb3e34: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x180eb3e59: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1cb46b41907136a5;

    // 0x180eb3e5f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2835;

    // 0x180eb3e73: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1cb46b41907136a6;

    // 0x180eb3e81: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180eb3e88: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x180eb3ea6: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2929;

    // 0x180eb3eb8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v2950;

    // 0x180eb3ecc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2967;

    // 0x180eb3ef5: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3007;

    // 0x180eb3f07: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3030;

    // 0x180eb3f13: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3049;

    // 0x180eb3fa0: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3064;

    // 0x180eb3fde: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3162;

    // 0x180eb4031: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa8f3a6cfa2cc872b;

    // 0x180eb403e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3398;

    // 0x180eb404d: mov qword ptr [rbp - 0x208], r11
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3416;

    // 0x180eb405c: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3435;

    // 0x180eb4087: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x180eb40db: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x93;
    *(uint8_t*)0x7fff001fedd6 = 0x3a;
    *(uint8_t*)0x7fff001fedd5 = 0x62;
    *(uint8_t*)0x7fff001fedd4 = 0xd7;
    *(uint8_t*)0x7fff001fedd3 = 0x82;
    *(uint8_t*)0x7fff001fedd2 = 0xdc;
    *(uint8_t*)0x7fff001fedd1 = 0x4e;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x180eb4138: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3705;

    // 0x180eb4152: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x7f;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v3728;

    // 0x180eb4171: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3758;

    // 0x180eb4193: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb82b2a9ce1820488;

    // 0x180eb4199: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3818;

    // 0x180eb41a3: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180eb41bf: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x54;

    // 0x180eb41c5: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x7f;
    *(uint8_t*)0x7fff001fec4c = 0xff;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x1f;
    *(uint8_t*)0x7fff001fec49 = 0xee;
    *(uint64_t*)0x7fff001fec48 = v3643;

    // 0x180eb41d8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xb3;
    *(uint8_t*)0x7fff001fed06 = 0x54;
    *(uint8_t*)0x7fff001fed05 = 0x9d;
    *(uint8_t*)0x7fff001fed04 = 0x21;
    *(uint8_t*)0x7fff001fed03 = 0x1e;
    *(uint8_t*)0x7fff001fed02 = 0x49;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v3883;

    // 0x180eb41e3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t237;
    *(uint8_t*)0x7fff001fedae = t238;
    *(uint8_t*)0x7fff001fedad = t239;
    *(uint8_t*)0x7fff001fedac = t240;
    *(uint8_t*)0x7fff001fedab = t241;
    *(uint8_t*)0x7fff001fedaa = t242;
    *(uint8_t*)0x7fff001feda9 = t243;
    *(uint64_t*)0x7fff001feda8 = v3896;

    // 0x180eb41ee: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t244;
    *(uint8_t*)0x7fff001fed66 = t245;
    *(uint8_t*)0x7fff001fed65 = t246;
    *(uint8_t*)0x7fff001fed64 = t247;
    *(uint8_t*)0x7fff001fed63 = t248;
    *(uint8_t*)0x7fff001fed62 = t249;
    *(uint8_t*)0x7fff001fed61 = t250;
    *(uint64_t*)0x7fff001fed60 = v3909;

    // 0x180eb41f9: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t251;
    *(uint8_t*)0x7fff001fed46 = t252;
    *(uint8_t*)0x7fff001fed45 = t253;
    *(uint8_t*)0x7fff001fed44 = t254;
    *(uint8_t*)0x7fff001fed43 = t255;
    *(uint8_t*)0x7fff001fed42 = t256;
    *(uint8_t*)0x7fff001fed41 = t257;
    *(uint64_t*)0x7fff001fed40 = v3922;

    // 0x180eb4207: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t258;
    *(uint8_t*)0x7fff001fed86 = t259;
    *(uint8_t*)0x7fff001fed85 = t260;
    *(uint8_t*)0x7fff001fed84 = t261;
    *(uint8_t*)0x7fff001fed83 = t262;
    *(uint8_t*)0x7fff001fed82 = t263;
    *(uint8_t*)0x7fff001fed81 = t264;
    *(uint64_t*)0x7fff001fed80 = v3935;

    // 0x180eb4215: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3948;

    // 0x180eb4223: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t265;
    *(uint8_t*)0x7fff001fec96 = t266;
    *(uint8_t*)0x7fff001fec95 = t267;
    *(uint8_t*)0x7fff001fec94 = t268;
    *(uint8_t*)0x7fff001fec93 = t269;
    *(uint8_t*)0x7fff001fec92 = t270;
    *(uint8_t*)0x7fff001fec91 = t271;
    *(uint64_t*)0x7fff001fec90 = v3961;

    // 0x180eb4231: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t272;
    *(uint8_t*)0x7fff001fed3e = t273;
    *(uint8_t*)0x7fff001fed3d = t274;
    *(uint8_t*)0x7fff001fed3c = t275;
    *(uint8_t*)0x7fff001fed3b = t276;
    *(uint8_t*)0x7fff001fed3a = t277;
    *(uint8_t*)0x7fff001fed39 = t278;
    *(uint64_t*)0x7fff001fed38 = v3974;

    // 0x180eb423f: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t279;
    *(uint8_t*)0x7fff001fec8e = t280;
    *(uint8_t*)0x7fff001fec8d = t281;
    *(uint8_t*)0x7fff001fec8c = t282;
    *(uint8_t*)0x7fff001fec8b = t283;
    *(uint8_t*)0x7fff001fec8a = t284;
    *(uint8_t*)0x7fff001fec89 = t285;
    *(uint64_t*)0x7fff001fec88 = v3987;

    // 0x180eb424d: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x60;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x4;
    *(uint64_t*)0x7fff001fec78 = v4000;

    // 0x180eb425b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t286;
    *(uint8_t*)0x7fff001fed0e = t287;
    *(uint8_t*)0x7fff001fed0d = t288;
    *(uint8_t*)0x7fff001fed0c = t289;
    *(uint8_t*)0x7fff001fed0b = t290;
    *(uint8_t*)0x7fff001fed0a = t291;
    *(uint8_t*)0x7fff001fed09 = t292;
    *(uint64_t*)0x7fff001fed08 = v4013;

    // 0x180eb42a2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x8493e0b45d4f05f1;

    // 0x180eb42b3: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4100;

    // 0x180eb42bd: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4113;

    // 0x180eb42c7: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4126;

    // 0x180eb431c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x62d558b5ab2ca04;

    // 0x180eb4322: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4234;

    // 0x180eb4331: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180eb4358: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd18ae5e68726f6c2;

    // 0x180eb435e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4294;

    // 0x180eb4371: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xee594dc4a13176ac;

    // 0x180eb4384: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xee594dc4a13176ab;

    // 0x180eb438e: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4343;

    // 0x180eb43bd: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x180eb4411: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xb;
    *(uint8_t*)0x7fff001fed16 = 0x1d;
    *(uint8_t*)0x7fff001fed15 = 0x8;
    *(uint8_t*)0x7fff001fed14 = 0x92;
    *(uint8_t*)0x7fff001fed13 = 0x25;
    *(uint8_t*)0x7fff001fed12 = 0x62;
    *(uint8_t*)0x7fff001fed11 = 0x3;
    *(uint64_t*)0x7fff001fed10 = v4514;

    // 0x180eb4422: mov qword ptr [rdi + rcx], rax
    *(uint64_t*)0x7fff001fecd0 = v4514;

    // 0x180eb4482: mov qword ptr [r9 + rdi], r8
    *(uint64_t*)0x7fff001fecd0 = v4628;

    // 0x180eb451a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4273;

    // 0x180eb4533: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t293;
    *(uint8_t*)0x7fff001feda6 = t294;
    *(uint8_t*)0x7fff001feda5 = t295;
    *(uint8_t*)0x7fff001feda4 = t296;
    *(uint8_t*)0x7fff001feda3 = t297;
    *(uint8_t*)0x7fff001feda2 = t298;
    *(uint8_t*)0x7fff001feda1 = t299;
    *(uint64_t*)0x7fff001feda0 = v4844;

    // 0x180eb4548: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4873;

    // 0x180eb454f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4324;

    // 0x180eb4576: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4920;

    // 0x180eb4581: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4939;

    // 0x180eb458b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4958;

    // 0x180eb4592: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4977;

    // 0x180eb4639: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t300;
    *(uint8_t*)0x7fff001fed5e = t301;
    *(uint8_t*)0x7fff001fed5d = t302;
    *(uint8_t*)0x7fff001fed5c = t303;
    *(uint8_t*)0x7fff001fed5b = t304;
    *(uint8_t*)0x7fff001fed5a = t305;
    *(uint8_t*)0x7fff001fed59 = t306;
    *(uint64_t*)0x7fff001fed58 = v5177;

    // 0x180eb4698: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5284;

    // 0x180eb46cc: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5346;

    // 0x180eb46e3: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5367;

    // 0x180eb477c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5387;

    // 0x180eb4790: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x180eb47b7: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5503;

    // 0x180eb47d9: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180eb480d: mov qword ptr [rcx + r13], r14
    *(uint8_t*)0x7fff001fecd7 = 0xb;
    *(uint8_t*)0x7fff001fecd6 = 0x1d;
    *(uint8_t*)0x7fff001fecd5 = 0x8;
    *(uint8_t*)0x7fff001fecd4 = 0x92;
    *(uint64_t*)0x7fff001fecd0 = v5704;

    // 0x180eb4831: cmp r8, rax
    *(bytes<0>*)<sym> = 0x79def9bb60a29930;

    // 0x180eb4841: mov dword ptr [rbp - 0xfc], eax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180eb4852: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5778;

    // 0x180eb4863: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x6a;
    *(uint8_t*)0x7fff001fec9e = 0x1d;
    *(uint8_t*)0x7fff001fec9d = 0x92;
    *(uint8_t*)0x7fff001fec9c = 0x77;
    *(uint8_t*)0x7fff001fec9b = 0x8f;
    *(uint8_t*)0x7fff001fec9a = 0x5d;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v5804;

    // 0x180eb487b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5841;

    // 0x180eb49fc: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6268;

    // 0x180eb4a1b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6306;

    // 0x180eb4a30: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6334;

    // 0x180eb4a49: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6372;

    // 0x180eb4a8f: movups xmmword ptr [r9 + rcx], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x180eb4ab1: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6490;

    // 0x180eb4af6: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v6544;

    // 0x180eb4b1b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xb;
    *(uint8_t*)0x7fff001fecbe = 0x1d;
    *(uint8_t*)0x7fff001fecbd = 0x8;
    *(uint8_t*)0x7fff001fecbc = 0x92;
    *(uint8_t*)0x7fff001fecbb = 0x25;
    *(uint8_t*)0x7fff001fecba = 0x62;
    *(uint8_t*)0x7fff001fecb9 = 0x3;
    *(uint64_t*)0x7fff001fecb8 = v6579;

    // 0x180eb4b2d: mov dword ptr [rsi + rcx], eax
    *(uint8_t*)0x7fff001fecd3 = 0x3c;
    *(uint8_t*)0x7fff001fecd2 = 0x9;
    *(uint8_t*)0x7fff001fecd1 = 0xae;
    *(uint32_t*)0x7fff001fecd0 = 0x3c09aed6;

    // 0x180eb4b4f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x721a3fe87a5e48d6;

    // 0x180eb4b64: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6658;

    // 0x180eb4b94: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6703;

    // 0x180eb4bb1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x12;
    *(uint8_t*)0x7fff001fed56 = 0x76;
    *(uint8_t*)0x7fff001fed55 = 0x6f;
    *(uint8_t*)0x7fff001fed54 = 0xd8;
    *(uint8_t*)0x7fff001fed53 = 0xef;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x12;
    *(uint64_t*)0x7fff001fed50 = v6752;

    // 0x180eb4bbf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6774;

    // 0x180eb4ca8: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0xb7;
    *(uint8_t*)0x7fff001feca6 = 0xfd;
    *(uint8_t*)0x7fff001feca5 = 0x5f;
    *(uint8_t*)0x7fff001feca4 = 0xdf;
    *(uint8_t*)0x7fff001feca3 = 0xa7;
    *(uint8_t*)0x7fff001feca2 = 0xaf;
    *(uint8_t*)0x7fff001feca1 = 0x75;
    *(uint64_t*)0x7fff001feca0 = v7038;

    // 0x180eb4cdb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7114;

    // 0x180eb4d20: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x66;
    *(uint8_t*)0x7fff001fed5e = 0xb1;
    *(uint8_t*)0x7fff001fed5d = 0x95;
    *(uint8_t*)0x7fff001fed5c = 0x22;
    *(uint8_t*)0x7fff001fed5b = 0x39;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0x9a;
    *(uint64_t*)0x7fff001fed58 = v7206;

    // 0x180eb4d3e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7236;

    // 0x180eb4dd6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xb;
    *(uint8_t*)0x7fff001fecc6 = 0x1d;
    *(uint8_t*)0x7fff001fecc5 = 0x8;
    *(uint8_t*)0x7fff001fecc4 = 0x92;
    *(uint8_t*)0x7fff001fecc3 = 0x3c;
    *(uint8_t*)0x7fff001fecc2 = 0x9;
    *(uint8_t*)0x7fff001fecc1 = 0xae;
    *(uint64_t*)0x7fff001fecc0 = v7278;

    // 0x180eb4e69: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7582;

    // 0x180eb4e99: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7637;

    // 0x180eb4ead: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180eb4eed: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0xf8;
    *(uint8_t*)0x7fff001fed6e = 0x50;
    *(uint8_t*)0x7fff001fed6d = 0x47;
    *(uint8_t*)0x7fff001fed6c = 0x50;
    *(uint8_t*)0x7fff001fed6b = 0xc2;
    *(uint8_t*)0x7fff001fed6a = 0x33;
    *(uint8_t*)0x7fff001fed69 = 0xb0;
    *(uint64_t*)0x7fff001fed68 = v7734;

    // 0x180eb4f3b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x67;
    *(uint8_t*)0x7fff001fed7e = 0x33;
    *(uint8_t*)0x7fff001fed7d = 0x20;
    *(uint8_t*)0x7fff001fed7c = 0x21;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xe0;
    *(uint8_t*)0x7fff001fed79 = 0x91;
    *(uint64_t*)0x7fff001fed78 = v7844;

    // 0x180eb4feb: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8032;

    // 0x180eb4ff9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8052;

    // 0x180eb5004: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = t307;
    *(uint8_t*)0x7fff001fecae = t308;
    *(uint8_t*)0x7fff001fecad = t309;
    *(uint8_t*)0x7fff001fecac = t310;
    *(uint8_t*)0x7fff001fecab = t311;
    *(uint8_t*)0x7fff001fecaa = t312;
    *(uint8_t*)0x7fff001feca9 = t313;
    *(uint64_t*)0x7fff001feca8 = v8074;

    // 0x180eb502a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8105;

    // 0x180eb50a6: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7842;

    // 0x180eb50ad: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t314;
    *(uint8_t*)0x7fff001fecce = t315;
    *(uint8_t*)0x7fff001feccd = t316;
    *(uint8_t*)0x7fff001feccc = t317;
    *(uint8_t*)0x7fff001feccb = t318;
    *(uint8_t*)0x7fff001fecca = t319;
    *(uint8_t*)0x7fff001fecc9 = t320;
    *(uint64_t*)0x7fff001fecc8 = v8302;

    // 0x180eb511e: movzx ecx, r12w
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x180eb5179: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t323;
    *(uint8_t*)0x7fff001fed46 = t324;
    *(uint8_t*)0x7fff001fed45 = t325;
    *(uint8_t*)0x7fff001fed44 = t326;
    *(uint8_t*)0x7fff001fed43 = t327;
    *(uint8_t*)0x7fff001fed42 = t328;
    *(uint8_t*)0x7fff001fed41 = t329;
    *(uint64_t*)0x7fff001fed40 = v8589;

    // 0x180eb5192: mov edx, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x180eb5195: and edx, ecx
    *(bytes<0>*)<sym> = t331;

    // 0x180eb519a: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x7a;

    // 0x180eb51a3: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t332;

    // 0x180eb51ac: mov edx, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x180eb51af: and edx, r13d
    *(bytes<0>*)<sym> = t333;

    // 0x180eb51b2: add ecx, r12d
    *(bytes<0>*)<sym> = t334;

    // 0x180eb51b5: and ecx, r13d
    *(bytes<0>*)<sym> = t335;

    // 0x180eb51b8: neg eax
    *(bytes<0>*)<sym> = t336;

    // 0x180eb51ba: lea r11d, [r12 + rax]
    *(bytes<0>*)<sym> = t337;

    // 0x180eb51be: add r11d, 0xb30ae
    *(bytes<0>*)<sym> = t338;

    // 0x180eb51c5: and r11d, r13d
    *(bytes<0>*)<sym> = t339;

    // 0x180eb51cf: mov r9d, esi
    *(bytes<0>*)<sym> = t340;

    // 0x180eb51d2: and r9d, r13d
    *(bytes<0>*)<sym> = t341;

    // 0x180eb51dc: and eax, 0x2f6c0
    *(bytes<0>*)<sym> = t342;

    // 0x180eb51e4: cmp r11d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x180eb51eb: cmp ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x180eb51ed: adc esi, 0x17b60
    *(bytes<0>*)<sym> = t345;

    // 0x180eb51f5: sub ecx, eax
    *(bytes<0>*)<sym> = t346;

    // 0x180eb51f7: sub ecx, r8d
    *(bytes<0>*)<sym> = t347;

    // 0x180eb5203: and edi, r13d
    *(bytes<0>*)<sym> = t348;

    // 0x180eb520d: mov r15d, r10d
    *(bytes<0>*)<sym> = t349;

    // 0x180eb5210: and r15d, r13d
    *(bytes<0>*)<sym> = t350;

    // 0x180eb521a: and r14d, 0x181ddc
    *(bytes<0>*)<sym> = t351;

    // 0x180eb5221: and esi, r13d
    *(bytes<0>*)<sym> = t352;

    // 0x180eb5226: or eax, r8d
    *(bytes<0>*)<sym> = t353;

    // 0x180eb522c: mov eax, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x180eb522e: and eax, r8d
    *(bytes<0>*)<sym> = t355;

    // 0x180eb5233: cmp edi, esi
    *(bytes<0>*)<sym> = t356;

    // 0x180eb5238: or eax, edx
    *(bytes<0>*)<sym> = t357;

    // 0x180eb523a: cmp esi, r9d
    *(bytes<0>*)<sym> = t358;

    // 0x180eb523d: adc r10d, 0xc0eee
    *(bytes<0>*)<sym> = t359;

    // 0x180eb5254: sub edi, r14d
    *(bytes<0>*)<sym> = t360;

    // 0x180eb5257: sub edi, eax
    *(bytes<0>*)<sym> = t361;

    // 0x180eb5263: and r9d, r13d
    *(bytes<0>*)<sym> = t362;

    // 0x180eb5266: and r10d, r13d
    *(bytes<0>*)<sym> = t363;

    // 0x180eb5273: cmp r15d, r10d
    *(bytes<0>*)<sym> = t364;

    // 0x180eb5282: or eax, r14d
    *(bytes<0>*)<sym> = t365;

    // 0x180eb5285: neg eax
    *(bytes<0>*)<sym> = t366;

    // 0x180eb5287: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t367;

    // 0x180eb5291: cmp r9d, r10d
    *(bytes<0>*)<sym> = t368;

    // 0x180eb529c: movzx eax, cl
    *(bytes<0>*)<sym> = t369;
    *(bytes<0>*)<sym> = t370;

    // 0x180eb5348: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t371;
    *(uint8_t*)0x7fff001fed86 = t372;
    *(uint8_t*)0x7fff001fed85 = t373;
    *(uint8_t*)0x7fff001fed84 = t374;
    *(uint8_t*)0x7fff001fed83 = t375;
    *(uint8_t*)0x7fff001fed82 = t376;
    *(uint8_t*)0x7fff001fed81 = t377;
    *(uint64_t*)0x7fff001fed80 = v9347;

    // 0x180eb536b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9377;

    // 0x180eb5384: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9411;

    // 0x180eb53a7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t378;
    *(uint8_t*)0x7fff001fed4e = t379;
    *(uint8_t*)0x7fff001fed4d = t380;
    *(uint8_t*)0x7fff001fed4c = t381;
    *(uint8_t*)0x7fff001fed4b = t382;
    *(uint8_t*)0x7fff001fed4a = t383;
    *(uint8_t*)0x7fff001fed49 = t384;
    *(uint64_t*)0x7fff001fed48 = v9442;

    // 0x180eb54bf: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t385;
    *(uint8_t*)0x7fff001fed3e = t386;
    *(uint8_t*)0x7fff001fed3d = t387;
    *(uint8_t*)0x7fff001fed3c = t388;
    *(uint8_t*)0x7fff001fed3b = t389;
    *(uint8_t*)0x7fff001fed3a = t390;
    *(uint8_t*)0x7fff001fed39 = t391;
    *(uint64_t*)0x7fff001fed38 = v9759;

    // 0x180eb54ce: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v9780;

    // 0x180eb54ef: cmp qword ptr [rbp - 0x190], 0
    *(bytes<0>*)<sym> = v7038;

    // 0x180eb5593: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v10000;

    // 0x180eb55bf: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180eb55e4: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffc00080;

    // 0x180eb55ed: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x180eb570b: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180eb572f: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x200;

    // 0x180eb5740: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x67;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0x20;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0xe0;
    *(uint8_t*)0x7fff001fee41 = 0x91;
    *(uint64_t*)0x7fff001fee40 = v10565;

    // 0x180eb574b: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
    *(uint64_t*)0x7fff001fee48 = v10578;

    // 0x180eb5757: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t399;
    *(uint8_t*)0x7fff001fee7e = t400;
    *(uint8_t*)0x7fff001fee7d = t401;
    *(uint8_t*)0x7fff001fee7c = t402;
    *(uint8_t*)0x7fff001fee7b = t403;
    *(uint8_t*)0x7fff001fee7a = t404;
    *(uint8_t*)0x7fff001fee79 = t405;
    *(uint64_t*)0x7fff001fee78 = v10591;

    // 0x180eb5763: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t406;
    *(uint8_t*)0x7fff001feebe = t407;
    *(uint8_t*)0x7fff001feebd = t408;
    *(uint8_t*)0x7fff001feebc = t409;
    *(uint8_t*)0x7fff001feebb = t410;
    *(uint8_t*)0x7fff001feeba = t411;
    *(uint8_t*)0x7fff001feeb9 = t412;
    *(uint64_t*)0x7fff001feeb8 = v10604;

    // 0x180eb576f: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t413;
    *(uint8_t*)0x7fff001feec6 = t414;
    *(uint8_t*)0x7fff001feec5 = t415;
    *(uint8_t*)0x7fff001feec4 = t416;
    *(uint8_t*)0x7fff001feec3 = t417;
    *(uint8_t*)0x7fff001feec2 = t418;
    *(uint8_t*)0x7fff001feec1 = t419;
    *(uint64_t*)0x7fff001feec0 = v10617;

    // 0x180eb577b: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v10630;

    // 0x180eb578a: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t420;
    *(uint8_t*)0x7fff001feefe = t421;
    *(uint8_t*)0x7fff001feefd = t422;
    *(uint8_t*)0x7fff001feefc = t423;
    *(uint8_t*)0x7fff001feefb = t424;
    *(uint8_t*)0x7fff001feefa = t425;
    *(uint8_t*)0x7fff001feef9 = t426;
    *(uint64_t*)0x7fff001feef8 = v10643;

    // 0x180eb5799: mov qword ptr [r12 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10656;

    // 0x180eb57a8: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t427;
    *(uint8_t*)0x7fff001fef0e = t428;
    *(uint8_t*)0x7fff001fef0d = t429;
    *(uint8_t*)0x7fff001fef0c = t430;
    *(uint8_t*)0x7fff001fef0b = t431;
    *(uint8_t*)0x7fff001fef0a = t432;
    *(uint8_t*)0x7fff001fef09 = t433;
    *(uint64_t*)0x7fff001fef08 = v10669;

    // 0x180eb57b4: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10682;

    // 0x180eb57c3: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x180eb5809: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
    *(uint64_t*)0x7fff001fef60 = v10786;

    // 0x180eb588d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10953;

    // 0x180eb5939: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v11133;

    // 0x180eb5941: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11141;

    // 0x180eb5967: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v11181;

    // 0x180eb59d3: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11290;

    // 0x1803b3a8e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3a93;

    // 0x1803b3a9b: call 0x18006d770
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x1803b3aa0;

    // 0x18006d770: push r15
    *(uint8_t*)0x7fff001feff7 = t441;
    *(uint8_t*)0x7fff001feff6 = t442;
    *(uint8_t*)0x7fff001feff5 = t443;
    *(uint8_t*)0x7fff001feff4 = t444;
    *(uint8_t*)0x7fff001feff3 = t445;
    *(uint8_t*)0x7fff001feff2 = t446;
    *(uint8_t*)0x7fff001feff1 = t447;
    *(uint64_t*)0x7fff001feff0 = v11553;

    // 0x18006d772: push r14
    *(uint8_t*)0x7fff001fefef = t448;
    *(uint8_t*)0x7fff001fefee = t449;
    *(uint8_t*)0x7fff001fefed = t450;
    *(uint8_t*)0x7fff001fefec = t451;
    *(uint8_t*)0x7fff001fefeb = t452;
    *(uint8_t*)0x7fff001fefea = t453;
    *(uint8_t*)0x7fff001fefe9 = t454;
    *(uint64_t*)0x7fff001fefe8 = v11557;

    // 0x18006d774: push r13
    *(uint8_t*)0x7fff001fefe7 = t455;
    *(uint8_t*)0x7fff001fefe6 = t456;
    *(uint8_t*)0x7fff001fefe5 = t457;
    *(uint8_t*)0x7fff001fefe4 = t458;
    *(uint8_t*)0x7fff001fefe3 = t459;
    *(uint8_t*)0x7fff001fefe2 = t460;
    *(uint8_t*)0x7fff001fefe1 = t461;
    *(uint64_t*)0x7fff001fefe0 = v11577;

    // 0x18006d776: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11567;

    // 0x18006d778: push rsi
    *(uint8_t*)0x7fff001fefd7 = t462;
    *(uint8_t*)0x7fff001fefd6 = t463;
    *(uint8_t*)0x7fff001fefd5 = t464;
    *(uint8_t*)0x7fff001fefd4 = t465;
    *(uint8_t*)0x7fff001fefd3 = t466;
    *(uint8_t*)0x7fff001fefd2 = t467;
    *(uint8_t*)0x7fff001fefd1 = t468;
    *(uint64_t*)0x7fff001fefd0 = v11573;

    // 0x18006d779: push rdi
    *(uint8_t*)0x7fff001fefcf = t469;
    *(uint8_t*)0x7fff001fefce = t470;
    *(uint8_t*)0x7fff001fefcd = t471;
    *(uint8_t*)0x7fff001fefcc = t472;
    *(uint8_t*)0x7fff001fefcb = t473;
    *(uint8_t*)0x7fff001fefca = t474;
    *(uint8_t*)0x7fff001fefc9 = t475;
    *(uint64_t*)0x7fff001fefc8 = v11531;

    // 0x18006d77a: push rbx
    *(uint8_t*)0x7fff001fefc7 = t476;
    *(uint8_t*)0x7fff001fefc6 = t477;
    *(uint8_t*)0x7fff001fefc5 = t478;
    *(uint8_t*)0x7fff001fefc4 = t479;
    *(uint8_t*)0x7fff001fefc3 = t480;
    *(uint8_t*)0x7fff001fefc2 = t481;
    *(uint8_t*)0x7fff001fefc1 = t482;
    *(uint64_t*)0x7fff001fefc0 = v11565;

    // 0x18006d7bf: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18006d802: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xae0cea6c12c975a1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t483;
    *(uint8_t*)0xae0cea6c12c975a1 = t483;

    // 0xae0cea6c12c975a3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t484;
    *(uint8_t*)0xae0cea6c12c975a1 = t484;

    // 0xae0cea6c12c975a5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t485;
    *(uint8_t*)0xae0cea6c12c975a1 = t485;

    // 0xae0cea6c12c975a7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t486;
    *(uint8_t*)0xae0cea6c12c975a1 = t486;

    // 0xae0cea6c12c975a9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t487;
    *(uint8_t*)0xae0cea6c12c975a1 = t487;

    // 0xae0cea6c12c975ab: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t488;
    *(uint8_t*)0xae0cea6c12c975a1 = t488;

    // 0xae0cea6c12c975ad: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t489;
    *(uint8_t*)0xae0cea6c12c975a1 = t489;

    // 0xae0cea6c12c975af: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t490;
    *(uint8_t*)0xae0cea6c12c975a1 = t490;

    // 0xae0cea6c12c975b1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t491;
    *(uint8_t*)0xae0cea6c12c975a1 = t491;

    // 0xae0cea6c12c975b3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t492;
    *(uint8_t*)0xae0cea6c12c975a1 = t492;

    // 0xae0cea6c12c975b5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t493;
    *(uint8_t*)0xae0cea6c12c975a1 = t493;

    // 0xae0cea6c12c975b7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t494;
    *(uint8_t*)0xae0cea6c12c975a1 = t494;

    // 0xae0cea6c12c975b9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t495;
    *(uint8_t*)0xae0cea6c12c975a1 = t495;

    // 0xae0cea6c12c975bb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t496;
    *(uint8_t*)0xae0cea6c12c975a1 = t496;

    // 0xae0cea6c12c975bd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t497;
    *(uint8_t*)0xae0cea6c12c975a1 = t497;

    // 0xae0cea6c12c975bf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t498;
    *(uint8_t*)0xae0cea6c12c975a1 = t498;

    // 0xae0cea6c12c975c1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t499;
    *(uint8_t*)0xae0cea6c12c975a1 = t499;

    // 0xae0cea6c12c975c3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t500;
    *(uint8_t*)0xae0cea6c12c975a1 = t500;

    // 0xae0cea6c12c975c5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t501;
    *(uint8_t*)0xae0cea6c12c975a1 = t501;

    // 0xae0cea6c12c975c7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t502;
    *(uint8_t*)0xae0cea6c12c975a1 = t502;

    // 0xae0cea6c12c975c9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t503;
    *(uint8_t*)0xae0cea6c12c975a1 = t503;

    // 0xae0cea6c12c975cb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t504;
    *(uint8_t*)0xae0cea6c12c975a1 = t504;

    // 0xae0cea6c12c975cd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t505;
    *(uint8_t*)0xae0cea6c12c975a1 = t505;

    // 0xae0cea6c12c975cf: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t506;
    *(uint8_t*)0xae0cea6c12c975a1 = t506;

    // 0xae0cea6c12c975d1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t507;
    *(uint8_t*)0xae0cea6c12c975a1 = t507;

    // 0xae0cea6c12c975d3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t508;
    *(uint8_t*)0xae0cea6c12c975a1 = t508;

    // 0xae0cea6c12c975d5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t509;
    *(uint8_t*)0xae0cea6c12c975a1 = t509;

    // 0xae0cea6c12c975d7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t510;
    *(uint8_t*)0xae0cea6c12c975a1 = t510;

    // 0xae0cea6c12c975d9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t511;
    *(uint8_t*)0xae0cea6c12c975a1 = t511;

    // 0xae0cea6c12c975db: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t512;
    *(uint8_t*)0xae0cea6c12c975a1 = t512;

    // 0xae0cea6c12c975dd: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t513;
    *(uint8_t*)0xae0cea6c12c975a1 = t513;

    // 0xae0cea6c12c975df: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t514;
    *(uint8_t*)0xae0cea6c12c975a1 = t514;

    // 0xae0cea6c12c975e1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t515;
    *(uint8_t*)0xae0cea6c12c975a1 = t515;

    // 0xae0cea6c12c975e3: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t516;
    *(uint8_t*)0xae0cea6c12c975a1 = t516;

    // 0xae0cea6c12c975e5: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t517;
    *(uint8_t*)0xae0cea6c12c975a1 = t517;

    // 0xae0cea6c12c975e7: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t518;
    *(uint8_t*)0xae0cea6c12c975a1 = t518;

    // 0xae0cea6c12c975e9: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t519;
    *(uint8_t*)0xae0cea6c12c975a1 = t519;

    // 0xae0cea6c12c975eb: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t520;
    *(uint8_t*)0xae0cea6c12c975a1 = t520;

    // 0xae0cea6c12c975ed: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t521;
    *(uint8_t*)0xae0cea6c12c975a1 = t521;

    // 0xae0cea6c12c975ef: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t522;
    *(uint8_t*)0xae0cea6c12c975a1 = t522;

    // 0xae0cea6c12c975f1: add byte ptr [rax], al
    *(uint8_t*)0xae0cea6c12c975a1 = t523;
    *(uint8_t*)0xae0cea6c12c975a1 = t523;
```
