# Devirtualized pseudocode — chain driver_140484aca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140484aca` |
| seed | `0x17db20d7619f0325` |
| insns_emulated | `3880` |
| expected_insns | `1206` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc776ea9533c5d7b7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 6544 |
| stmts after lifting | 2529 |
| constant-only writes before fold | 1361 |
| constant-only writes after fold  | 1361 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 740 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xc776ea9533c5c34f
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc776ea9533c5d7b9
```

## CSE common sub-expressions

```
    t1 = (v3111 + v3177)
    t2 = (v5535 ^ v5531)
    t3 = (v5537 * v5531)
    t4 = (v5548 >> 0x3c)
    t5 = (v5557 >> 0x20)
    t6 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
    t7 = (v5575 ^ v5573)
    t8 = (v5579 * v5573)
    t9 = (v5590 >> 0x3c)
   t10 = (v5599 >> 0x20)
   t11 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t12 = (v5566 ^ v5544)
   t13 = (v5615 * v5531)
   t14 = (v5608 ^ v5586)
   t15 = (v5626 * v5573)
   t16 = (v5633 ^ v5622)
   t17 = (v5644 + v5637)
   t18 = (v5656 ^ v5654)
   t19 = (v5658 * v5654)
   t20 = (v5669 >> 0x3c)
   t21 = (v5678 >> 0x20)
   t22 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
   t23 = (v5687 ^ v5665)
   t24 = (v5694 * v5654)
   t25 = (v5701 ^ v5622)
   t26 = (v5712 ^ v5705)
   t27 = (v5723 ^ v5721)
   t28 = (v5725 * v5721)
   t29 = (v5736 >> 0x3c)
   t30 = (v5745 >> 0x20)
   t31 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t32 = (v5754 ^ v5732)
   t33 = (v5761 * v5721)
   t34 = (v5768 ^ v5622)
   t35 = (v5779 ^ v5772)
   t36 = (v5781 | v5714)
   t37 = concat(0x0, ((v5800 == 1) ? 0x1 : 0x0))
   t38 = (v5806 ^ v5804)
   t39 = (v5808 * v5804)
   t40 = (v5819 >> 0x3c)
   t41 = (v5828 >> 0x20)
   t42 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t43 = (v5837 ^ v5815)
   t44 = (v5844 * v5804)
   t45 = (v5851 ^ v5622)
   t46 = concat(0x0, ((v5870 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5876)
   t48 = (v5646 * v5884)
   t49 = (v6110 - v6082)
   t50 = (v6120 + v6082)
   t51 = (v6287 - v6294)
   t52 = (v6314 ^ v6310)
   t53 = (v6316 * v6310)
   t54 = (v6327 >> 0x3c)
   t55 = (v6336 >> 0x20)
   t56 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t57 = (v6352 + v6302)
   t58 = (v6345 ^ v6323)
   t59 = (v6362 * v6310)
   t60 = (v6375 ^ v6373)
   t61 = (v6377 * v6373)
   t62 = (v6388 >> 0x3c)
   t63 = (v6397 >> 0x20)
   t64 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t65 = (v6406 ^ v6384)
   t66 = (v6413 * v6373)
   t67 = (v6369 ^ v6420)
   t68 = (v6435 ^ v6428)
   t69 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
   t70 = (v6466 ^ v6464)
   t71 = (v6470 * v6464)
   t72 = (v6481 >> 0x3c)
   t73 = (v6490 >> 0x20)
   t74 = (v6492 >> (zext<64>(extract<7:0>(v6483)) & 0x3f))
   t75 = (v6499 ^ v6477)
   t76 = (v6506 * v6464)
   t77 = (v6513 ^ v6420)
   t78 = (v6524 ^ v6517)
   t79 = (v6526 | v6444)
   t80 = (v6546 ^ v6544)
   t81 = (v6548 * v6544)
   t82 = (v6559 >> 0x3c)
   t83 = (v6568 >> 0x20)
   t84 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
   t85 = (v6577 ^ v6555)
   t86 = (v6584 * v6544)
   t87 = (v6591 ^ v6420)
   t88 = (v6602 ^ v6595)
   t89 = concat(0x0, ((v6616 == 1) ? 0x1 : 0x0))
   t90 = (v6611 | v6537)
   t91 = concat(0x0, ((v6632 == 0) ? 0x1 : 0x0))
   t92 = zext<?>(v6648)
   t93 = (v6747 - v6638)
   t94 = (v6749 * v6656)
   t95 = (v6740 - v6638)
   t96 = (v6761 - v6757)
   t97 = (v6779 ^ v6777)
   t98 = (v6781 * v6777)
   t99 = (v6792 >> 0x3c)
  t100 = (v6801 >> 0x20)
  t101 = (v6803 >> (zext<64>(extract<7:0>(v6794)) & 0x3f))
  t102 = (v6817 + v6769)
  t103 = (v6810 ^ v6788)
  t104 = (v6827 * v6777)
  t105 = (v6840 ^ v6838)
  t106 = (v6842 * v6838)
  t107 = (v6853 >> 0x3c)
  t108 = (v6862 >> 0x20)
  t109 = (v6864 >> (zext<64>(extract<7:0>(v6855)) & 0x3f))
  t110 = (v6871 ^ v6849)
  t111 = (v6878 * v6838)
  t112 = (v6904 + v6638)
  t113 = (v6914 - v6906)
  t114 = (v6885 ^ v6834)
  t115 = concat(0x0, ((v6963 == 1) ? 0x1 : 0x0))
  t116 = (v6976 ^ v6974)
  t117 = (v6978 * v6974)
  t118 = (v6989 >> 0x3c)
  t119 = (v6998 >> 0x20)
  t120 = (v7000 >> (zext<64>(extract<7:0>(v6991)) & 0x3f))
  t121 = (v7007 ^ v6985)
  t122 = (v7014 * v6974)
  t123 = (v7021 ^ v6834)
  t124 = concat(0xbb991c6d93a8bb, ((v7040 == 1) ? 0x1 : 0x0))
  t125 = (v7050 ^ v7048)
  t126 = (v7052 * v7048)
  t127 = (v7063 >> 0x3c)
  t128 = (v7072 >> 0x20)
  t129 = (v7074 >> (zext<64>(extract<7:0>(v7065)) & 0x3f))
  t130 = (v7081 ^ v7059)
  t131 = (v7088 * v7048)
  t132 = zext<?>(v7099)
  t133 = concat(extract<63:8>(v7100), (((v6963 == 1) ? 0x1 : 0x0) & ((v7040 == 1) ? 0x1 : 0x0)))
  t134 = concat(extract<63:8>(v7100), ((((v6963 == 1) ? 0x1 : 0x0) & ((v7040 == 1) ? 0x1 : 0x0)) & 0x1))
  t135 = (v7095 ^ v6834)
  t136 = concat(0x0, ((v7138 == 1) ? 0x1 : 0x0))
  t137 = (v7151 ^ v7149)
  t138 = (v7153 * v7149)
  t139 = (v7164 >> 0x3c)
  t140 = (v7173 >> 0x20)
  t141 = (v7175 >> (zext<64>(extract<7:0>(v7166)) & 0x3f))
  t142 = (v7182 ^ v7160)
  t143 = (v7206 * v7149)
  t144 = (v7213 ^ v6834)
  t145 = (v7235 - v6638)
  t146 = (v7237 - v6757)
  t147 = (v7253 - v6937)
  t148 = (v7269 + v7261)
  t149 = (v6906 + v2792)
  t150 = (v7279 + v6937)
  t151 = (v7295 + v7287)
  t152 = zext<?>(v7306)
  t153 = zext<?>(v7309)
  t154 = (v7271 * v7310)
  t155 = (v7297 + v7328)
  t156 = (v7351 * v7353)
  t157 = (v7353 - v7359)
  t158 = (v7369 * v7361)
  t159 = (v7359 + v7371)
  t160 = (v7355 - v7375)
  t161 = (v7371 + v7396)
  t162 = (v7361 - v7400)
  t163 = zext<?>(v7418)
  t164 = zext<?>(v7421)
  t165 = zext<?>(v7429)
  t166 = zext<?>(v7438)
  t167 = zext<?>(v7443)
  t168 = (v7452 >> 0x1d)
  t169 = zext<?>(v7470)
  t170 = (v7408 * v7480)
  t171 = zext<?>(v7513)
  t172 = zext<?>(v7521)
  t173 = (v7529 >> 0x1e)
  t174 = zext<?>(v7547)
  t175 = concat(0x0, (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((~(v7583) & ~(v7587)) == 1) ? 0x1 : 0x0))
  t177 = zext<?>(v7591)
  t178 = zext<?>(v7602)
  t179 = zext<?>(v7610)
  t180 = zext<?>(v7619)
  t181 = zext<?>(v7630)
  t182 = (v7620 << 0x1e)
  t183 = (v7638 | v7522)
  t184 = (v7416 >> 0x3b)
  t185 = (v7661 >> 0x3c)
  t186 = concat(0x180, (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7701)
  t188 = concat(extract<63:8>(v7702), ((v7715 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, ((((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0) & ((v7715 == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, (((((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0) & ((v7715 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0)))
  t191 = concat(0x180, (((~(v7735) & ~(v7739)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7743)
  t193 = zext<?>(v7752)
  t194 = concat(extract<63:8>(v7603), ((v7766 == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, ((((~(v7583) & ~(v7587)) == 1) ? 0x1 : 0x0) & ((v7766 == 1) ? 0x1 : 0x0)))
  t196 = concat(0x0, (((((~(v7583) & ~(v7587)) == 1) ? 0x1 : 0x0) & ((v7766 == 1) ? 0x1 : 0x0)) | (((~(v7735) & ~(v7739)) == 1) ? 0x1 : 0x0)))
  t197 = concat(0x0, extract<7:0>(v7677))
  t198 = concat(0x0, (extract<7:0>(v7677) + (((((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0) & ((v7715 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0))))
  t199 = concat(0x0, ((extract<7:0>(v7677) + (((((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0) & ((v7715 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0))) - (((((~(v7583) & ~(v7587)) == 1) ? 0x1 : 0x0) & ((v7766 == 1) ? 0x1 : 0x0)) | (((~(v7735) & ~(v7739)) == 1) ? 0x1 : 0x0))))
  t200 = (v7816 & v7645)
  t201 = zext<?>(v7826)
  t202 = (v7827 << 0x3c)
  t203 = (v7818 - v7836)
  t204 = (v7838 - v7396)
  t205 = (v7846 + v7829)
  t206 = (v7864 - v7836)
  t207 = (v7866 - v7396)
  t208 = (v7396 + v7836)
  t209 = (v7854 - v7498)
  t210 = (v7874 - v7498)
  t211 = (v7882 + v7498)
  t212 = (v7936 | v6924)
  t213 = (v7920 * v7938)
  t214 = (v7928 + v7945)
  t215 = (v7993 - v7862)
  t216 = -(v7862)
  t217 = (v8017 | v8019)
  t218 = (v8021 | v8028)
  t219 = (v7995 * v8041)
  t220 = (v8013 + v8048)
  t221 = (v8005 - v8048)
  t222 = (v8060 * v7938)
  t223 = (v8068 + v8052)
  t224 = (v8091 * v8093)
  t225 = (v8093 - v8099)
  t226 = (v8101 + v8109)
  t227 = (v8119 * v8111)
  t228 = (v8095 - v8121)
  t229 = (v8125 - v8099)
  t230 = (v8133 + v8109)
  t231 = (v8111 - v8149)
  t232 = (v8162 - v8121)
  t233 = (v8170 * v8155)
  t234 = (v8182 - v8149)
  t235 = (v8184 - v8121)
  t236 = (v8121 + v3391)
  t237 = (v8200 + v8149)
  t238 = (v8192 - v8178)
  t239 = (v8208 + v8178)
  t240 = (v8216 * v7938)
  t241 = (v8224 + v8232)
  t242 = (v8259 * v8041)
  t243 = (v8257 + v8267)
  t244 = (v8279 - v8267)
  t245 = (v8281 * v7938)
  t246 = (v8289 + v8271)
  t247 = (v8323 - v8316)
  t248 = (v8333 + v8325)
  t249 = zext<?>(v8375)
  t250 = concat(0xda3816348515a, ((v6531 == 1) ? 0x1 : 0x0))
  t251 = concat(extract<63:8>(v8376), (((v6449 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0)))
  t252 = zext<?>(v8388)
  t253 = zext<?>(v8391)
  t254 = zext<?>(v8394)
  t255 = zext<?>(v8411)
  t256 = (v8412 | v7938)
  t257 = (v8335 * v8419)
  t258 = (v8345 + v8426)
  t259 = (v8449 - v8451)
  t260 = (v8453 * v8419)
  t261 = (v8461 + v8451)
  t262 = -(v8484)
  t263 = (v8486 * v7938)
  t264 = (v8494 + v8484)
  t265 = zext<?>(v8557)
  t266 = concat(extract<63:8>(v8558), (((v7138 == 1) ? 0x1 : 0x0) & ((v7040 == 1) ? 0x1 : 0x0)))
  t267 = concat(extract<63:8>(v8558), ((((v7138 == 1) ? 0x1 : 0x0) & ((v7040 == 1) ? 0x1 : 0x0)) & 0x1))
  t268 = zext<?>(v8577)
  t269 = zext<?>(v8580)
  t270 = zext<?>(v8583)
  t271 = zext<?>(v8602)
  t272 = concat(extract<63:8>(v8392), (((v6616 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0)))
  t273 = zext<?>(v8618)
  t274 = zext<?>(v8621)
  t275 = zext<?>(v8636)
  t276 = zext<?>(v8644)
  t277 = (v8652 * v8541)
  t278 = extract<127:64>((zext<?>(v8652) * 0xb8d1534fc91f12d6))
  t279 = (v8549 * v8645)
  t280 = (v8655 | v8659)
  t281 = (v8654 + v3561)
  t282 = (v8663 + zext<?>(v8672))
  t283 = (v8030 * v3196)
  t284 = (v8721 - v8708)
  t285 = (v8708 + v3157)
  t286 = (v8714 - v8731)
  t287 = (v8763 + v8753)
  t288 = (v8765 * v7938)
  t289 = (v8785 + v8777)
  t290 = (v8787 + v8773)
  t291 = (v8814 + v7217)
  t292 = (v8824 * v8826)
  t293 = (v8816 + v8828)
  t294 = (v8840 * v8826)
  t295 = (v8842 + v2792)
  t296 = (v8854 + v8846)
  t297 = (v8832 * v8864)
  t298 = (v8856 + v8866)
  t299 = (v8889 * v8891)
  t300 = (v8897 * v8891)
  t301 = (v8903 + v8899)
  t302 = (v8899 - v8913)
  t303 = (v8925 + v8917)
  t304 = (v8947 + v8939)
  t305 = (v8949 * v8826)
  t306 = (v8939 - v8957)
  t307 = (v8969 + v8961)
  t308 = (v8991 + v8983)
  t309 = (v8983 - v9001)
  t310 = (v9013 + v9005)
  t311 = (v9015 * v8864)
  t312 = (v8893 + v2994)
  t313 = (v9027 + v8913)
  t314 = (v9043 + v8957)
  t315 = (v9059 + v9001)
  t316 = (v9067 + v9023)
  t317 = (v9083 + v9075)
  t318 = (v9085 + v7332)
  t319 = zext<?>(v9183)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v2805)
  t405 = extract<55:48>(v2805)
  t406 = extract<47:40>(v2805)
  t407 = extract<39:32>(v2805)
  t408 = extract<31:24>(v2805)
  t409 = extract<23:16>(v2805)
  t410 = extract<15:8>(v2805)
  t411 = extract<63:56>(v2818)
  t412 = extract<55:48>(v2818)
  t413 = extract<47:40>(v2818)
  t414 = extract<39:32>(v2818)
  t415 = extract<31:24>(v2818)
  t416 = extract<23:16>(v2818)
  t417 = extract<15:8>(v2818)
  t418 = extract<63:56>(v2968)
  t419 = extract<55:48>(v2968)
  t420 = extract<47:40>(v2968)
  t421 = extract<39:32>(v2968)
  t422 = extract<31:24>(v2968)
  t423 = extract<23:16>(v2968)
  t424 = extract<15:8>(v2968)
  t425 = extract<63:56>(v2981)
  t426 = extract<55:48>(v2981)
  t427 = extract<47:40>(v2981)
  t428 = extract<39:32>(v2981)
  t429 = extract<31:24>(v2981)
  t430 = extract<23:16>(v2981)
  t431 = extract<15:8>(v2981)
  t432 = extract<63:56>(v3007)
  t433 = extract<55:48>(v3007)
  t434 = extract<47:40>(v3007)
  t435 = extract<39:32>(v3007)
  t436 = extract<31:24>(v3007)
  t437 = extract<23:16>(v3007)
  t438 = extract<15:8>(v3007)
  t439 = extract<63:56>(v3033)
  t440 = extract<55:48>(v3033)
  t441 = extract<47:40>(v3033)
  t442 = extract<39:32>(v3033)
  t443 = extract<31:24>(v3033)
  t444 = extract<23:16>(v3033)
  t445 = extract<15:8>(v3033)
  t446 = extract<63:56>(v3046)
  t447 = extract<55:48>(v3046)
  t448 = extract<47:40>(v3046)
  t449 = extract<39:32>(v3046)
  t450 = extract<31:24>(v3046)
  t451 = extract<23:16>(v3046)
  t452 = extract<15:8>(v3046)
  t453 = extract<63:56>(v3059)
  t454 = extract<55:48>(v3059)
  t455 = extract<47:40>(v3059)
  t456 = extract<39:32>(v3059)
  t457 = extract<31:24>(v3059)
  t458 = extract<23:16>(v3059)
  t459 = extract<15:8>(v3059)
  t460 = extract<63:56>(v3072)
  t461 = extract<55:48>(v3072)
  t462 = extract<47:40>(v3072)
  t463 = extract<39:32>(v3072)
  t464 = extract<31:24>(v3072)
  t465 = extract<23:16>(v3072)
  t466 = extract<15:8>(v3072)
  t467 = extract<63:56>(v3196)
  t468 = extract<55:48>(v3196)
  t469 = extract<47:40>(v3196)
  t470 = extract<39:32>(v3196)
  t471 = extract<31:24>(v3196)
  t472 = extract<23:16>(v3196)
  t473 = extract<15:8>(v3196)
  t474 = (v5855 - v5862)
  t475 = (extract<31:0>(v5874) & extract<31:0>(v5802))
  t476 = extract<63:56>(v5877)
  t477 = extract<55:48>(v5877)
  t478 = extract<47:40>(v5877)
  t479 = extract<39:32>(v5877)
  t480 = extract<31:24>(v5876)
  t481 = extract<23:16>(v5876)
  t482 = extract<15:8>(v5876)
  t483 = ((v6531 == 1) ? 0x1 : 0x0)
  t484 = ((v6616 == 1) ? 0x1 : 0x0)
  t485 = extract<31:0>(v6618)
  t486 = (extract<31:0>(v6636) & 0x1)
  t487 = extract<63:56>(v6649)
  t488 = extract<55:48>(v6649)
  t489 = extract<47:40>(v6649)
  t490 = extract<39:32>(v6649)
  t491 = extract<31:24>(v6648)
  t492 = extract<23:16>(v6648)
  t493 = extract<15:8>(v6648)
  t494 = (v6941 - v6948)
  t495 = extract<31:0>(v6965)
  t496 = (v7025 - v7032)
  t497 = ((v7040 == 1) ? 0x1 : 0x0)
  t498 = (v7116 - v7123)
  t499 = ((v7138 == 1) ? 0x1 : 0x0)
  t500 = extract<31:0>(v7140)
  t501 = extract<63:56>(v7217)
  t502 = extract<55:48>(v7217)
  t503 = extract<47:40>(v7217)
  t504 = extract<39:32>(v7217)
  t505 = extract<31:24>(v7217)
  t506 = extract<23:16>(v7217)
  t507 = extract<15:8>(v7217)
  t508 = ((((v6963 == 1) ? 0x1 : 0x0) & ((v7040 == 1) ? 0x1 : 0x0)) & 0x1)
  t509 = zext<?>(v7305)
  t510 = (v7306 & extract<31:0>(v7140))
  t511 = extract<63:56>(v7310)
  t512 = extract<55:48>(v7310)
  t513 = extract<47:40>(v7310)
  t514 = extract<39:32>(v7310)
  t515 = extract<31:24>(v7309)
  t516 = extract<23:16>(v7309)
  t517 = extract<15:8>(v7309)
  t518 = extract<63:56>(v7332)
  t519 = extract<55:48>(v7332)
  t520 = extract<47:40>(v7332)
  t521 = extract<39:32>(v7332)
  t522 = extract<31:24>(v7332)
  t523 = extract<23:16>(v7332)
  t524 = extract<15:8>(v7332)
  t525 = extract<63:56>(v7375)
  t526 = extract<55:48>(v7375)
  t527 = extract<47:40>(v7375)
  t528 = extract<39:32>(v7375)
  t529 = extract<31:24>(v7375)
  t530 = extract<23:16>(v7375)
  t531 = extract<15:8>(v7375)
  t532 = extract<31:0>(v7416)
  t533 = (v7418 & 0x400)
  t534 = (v7421 + v7421)
  t535 = extract<31:0>((v7416 + v7359))
  t536 = (v7438 - v7429)
  t537 = (0x30000 & extract<31:0>(v7454))
  t538 = extract<63:56>(v7480)
  t539 = extract<55:48>(v7480)
  t540 = extract<47:40>(v7480)
  t541 = extract<39:32>(v7480)
  t542 = (v7438 & 0x3fffffff)
  t543 = (v7443 & 0x3fffffff)
  t544 = extract<31:0>((v7531 + v7540))
  t545 = (0x400 - v7513)
  t546 = (v7521 - v7513)
  t547 = (v7547 + extract<31:0>(v7572))
  t548 = (v7591 & 0x3fffffff)
  t549 = (v7591 - v7470)
  t550 = (v7610 - extract<31:0>(v7589))
  t551 = (v7619 & 0x3fffffff)
  t552 = (0x18000 - v7602)
  t553 = (extract<31:0>(v7531) + extract<31:0>(v7572))
  t554 = (v7701 & 0x3fffffff)
  t555 = (v7630 - v7602)
  t556 = (v7470 + extract<31:0>(v7589))
  t557 = -(v7743)
  t558 = (v7752 & 0x3fffffff)
  t559 = ((extract<7:0>(v7677) + (((((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0) & ((v7715 == 1) ? 0x1 : 0x0)) | (((~(v7693) & ~(v7697)) == 1) ? 0x1 : 0x0))) - (((((~(v7583) & ~(v7587)) == 1) ? 0x1 : 0x0) & ((v7766 == 1) ? 0x1 : 0x0)) | (((~(v7735) & ~(v7739)) == 1) ? 0x1 : 0x0)))
  t560 = zext<?>(v7825)
  t561 = extract<63:56>(v7959)
  t562 = extract<55:48>(v7959)
  t563 = extract<47:40>(v7959)
  t564 = extract<39:32>(v7959)
  t565 = extract<31:24>(v7959)
  t566 = extract<23:16>(v7959)
  t567 = extract<15:8>(v7959)
  t568 = extract<63:56>(v7949)
  t569 = extract<55:48>(v7949)
  t570 = extract<47:40>(v7949)
  t571 = extract<39:32>(v7949)
  t572 = extract<31:24>(v7949)
  t573 = extract<23:16>(v7949)
  t574 = extract<15:8>(v7949)
  t575 = extract<63:56>(v8072)
  t576 = extract<55:48>(v8072)
  t577 = extract<47:40>(v8072)
  t578 = extract<39:32>(v8072)
  t579 = extract<31:24>(v8072)
  t580 = extract<23:16>(v8072)
  t581 = extract<15:8>(v8072)
  t582 = extract<63:56>(v8236)
  t583 = extract<55:48>(v8236)
  t584 = extract<47:40>(v8236)
  t585 = extract<39:32>(v8236)
  t586 = extract<31:24>(v8236)
  t587 = extract<23:16>(v8236)
  t588 = extract<15:8>(v8236)
  t589 = extract<63:56>(v8293)
  t590 = extract<55:48>(v8293)
  t591 = extract<47:40>(v8293)
  t592 = extract<39:32>(v8293)
  t593 = extract<31:24>(v8293)
  t594 = extract<23:16>(v8293)
  t595 = extract<15:8>(v8293)
  t596 = extract<31:0>(v8373)
  t597 = (((v6449 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0))
  t598 = zext<?>(v8387)
  t599 = (v8388 & v8391)
  t600 = (v8394 & 0x1)
  t601 = extract<63:56>(v8430)
  t602 = extract<55:48>(v8430)
  t603 = extract<47:40>(v8430)
  t604 = extract<39:32>(v8430)
  t605 = extract<31:24>(v8430)
  t606 = extract<23:16>(v8430)
  t607 = extract<15:8>(v8430)
  t608 = extract<63:56>(v8465)
  t609 = extract<55:48>(v8465)
  t610 = extract<47:40>(v8465)
  t611 = extract<39:32>(v8465)
  t612 = extract<31:24>(v8465)
  t613 = extract<23:16>(v8465)
  t614 = extract<15:8>(v8465)
  t615 = extract<63:56>(v8498)
  t616 = extract<55:48>(v8498)
  t617 = extract<47:40>(v8498)
  t618 = extract<39:32>(v8498)
  t619 = extract<31:24>(v8498)
  t620 = extract<23:16>(v8498)
  t621 = extract<15:8>(v8498)
  t622 = ((((v7138 == 1) ? 0x1 : 0x0) & ((v7040 == 1) ? 0x1 : 0x0)) & 0x1)
  t623 = zext<?>(v8576)
  t624 = (v8580 & v8577)
  t625 = (v8583 | 0x1)
  t626 = (((v6616 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0))
  t627 = zext<?>(v8617)
  t628 = (extract<31:0>(v8373) & v8618)
  t629 = (v8621 & 0x1)
  t630 = (v8636 | v8602)
  t631 = extract<63:56>(v8678)
  t632 = extract<55:48>(v8678)
  t633 = extract<47:40>(v8678)
  t634 = extract<39:32>(v8678)
  t635 = extract<31:24>(v8678)
  t636 = extract<23:16>(v8678)
  t637 = extract<15:8>(v8678)
  t638 = extract<63:56>(v8670)
  t639 = extract<55:48>(v8670)
  t640 = extract<47:40>(v8670)
  t641 = extract<39:32>(v8670)
  t642 = extract<31:24>(v8670)
  t643 = extract<23:16>(v8670)
  t644 = extract<15:8>(v8670)
  t645 = extract<63:56>(v8795)
  t646 = extract<55:48>(v8795)
  t647 = extract<47:40>(v8795)
  t648 = extract<39:32>(v8795)
  t649 = extract<31:24>(v8795)
  t650 = extract<23:16>(v8795)
  t651 = extract<15:8>(v8795)
  t652 = extract<63:56>(v8870)
  t653 = extract<55:48>(v8870)
  t654 = extract<47:40>(v8870)
  t655 = extract<39:32>(v8870)
  t656 = extract<31:24>(v8870)
  t657 = extract<23:16>(v8870)
  t658 = extract<15:8>(v8870)
  t659 = concat(v8687, v8688, v8689, v8690, v8691, v8692, v8693, v8694, v8698, v8699, v8700, v8701, v8702, v8703, v8704, v8705)
  t660 = extract<7:0>(v9161)
  t661 = (0x2 * extract<7:0>(v9161))
  t662 = (0x3 * extract<7:0>(v9161))
  t663 = (0x4 * extract<7:0>(v9161))
  t664 = (0x5 * extract<7:0>(v9161))
  t665 = (0x6 * extract<7:0>(v9161))
  t666 = (0x7 * extract<7:0>(v9161))
  t667 = (0x8 * extract<7:0>(v9161))
  t668 = (0x9 * extract<7:0>(v9161))
  t669 = (0xa * extract<7:0>(v9161))
  t670 = (0xb * extract<7:0>(v9161))
  t671 = (0xc * extract<7:0>(v9161))
  t672 = (0xd * extract<7:0>(v9161))
  t673 = (0xe * extract<7:0>(v9161))
  t674 = (0xf * extract<7:0>(v9161))
  t675 = (0x10 * extract<7:0>(v9161))
  t676 = (0x11 * extract<7:0>(v9161))
  t677 = (0x12 * extract<7:0>(v9161))
  t678 = (0x13 * extract<7:0>(v9161))
  t679 = (0x14 * extract<7:0>(v9161))
  t680 = (0x15 * extract<7:0>(v9161))
  t681 = (0x16 * extract<7:0>(v9161))
  t682 = (0x17 * extract<7:0>(v9161))
  t683 = (0x18 * extract<7:0>(v9161))
  t684 = (0x19 * extract<7:0>(v9161))
  t685 = (0x1a * extract<7:0>(v9161))
  t686 = (0x1b * extract<7:0>(v9161))
  t687 = (0x1c * extract<7:0>(v9161))
  t688 = (0x1d * extract<7:0>(v9161))
  t689 = (0x1e * extract<7:0>(v9161))
  t690 = (0x1f * extract<7:0>(v9161))
  t691 = (0x20 * extract<7:0>(v9161))
  t692 = (0x21 * extract<7:0>(v9161))
  t693 = (0x22 * extract<7:0>(v9161))
  t694 = (0x23 * extract<7:0>(v9161))
  t695 = (0x24 * extract<7:0>(v9161))
  t696 = (0x25 * extract<7:0>(v9161))
  t697 = (0x26 * extract<7:0>(v9161))
  t698 = (0x27 * extract<7:0>(v9161))
  t699 = (0x28 * extract<7:0>(v9161))
  t700 = (0x29 * extract<7:0>(v9161))
  t701 = (0x2a * extract<7:0>(v9161))
  t702 = (0x2b * extract<7:0>(v9161))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a40ec6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141626d5f: mov rbp, rsp
    rbp = v2770;

    // 0x141626d69: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141626d74: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141626d7d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141626d95: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141626d9d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141626dc5: mov rdi, rsi
    rdi = v2874;

    // 0x141626dd2: mov rcx, r15
    rcx = v2880;

    // 0x141626de5: imul rsi, rdi
    rsi = v2900;

    // 0x141626de9: mov rdx, rdi
    rdx = v2876;

    // 0x141626e13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141626e1f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141626e2e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141626e3d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141626e4c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141626e5b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141626e6a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141626e79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141626e88: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141626eb2: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141626ed5: mov rsi, r15
    rsi = v2880;

    // 0x141626f10: add rdi, r9
    rdi = t1;

    // 0x141626f1a: imul rcx, rdx
    rcx = v3147;

    // 0x141626f31: mov r9, rdi
    r9 = v3236;

    // 0x141626f5a: imul rdi, r9
    rdi = v3267;

    // 0x141626fa0: mov rcx, rsi
    rcx = v3353;

    // 0x141626fa3: imul rcx, r9
    rcx = v3372;

    // 0x141626fff: mov rdi, r15
    rdi = v2880;

    // 0x141627018: imul r8, rdx
    r8 = v3495;

    // 0x141627090: mov rcx, r15
    rcx = v2880;

    // 0x1416270a3: mov r8, rdx
    r8 = v3510;

    // 0x1416270a6: imul rsi, rdx
    rsi = v3660;

    // 0x1416270cc: mov rcx, r15
    rcx = v2880;

    // 0x1416270df: imul rsi, rdx
    rsi = v3732;

    // 0x141627104: mov rax, r15
    rax = v2880;

    // 0x141627117: imul rcx, r8
    rcx = v3785;

    // 0x141627139: mov r11, r13
    r11 = v2844;

    // 0x14162714c: mov r10, rbx
    r10 = v3762;

    // 0x141627156: mov rcx, r10
    rcx = v3864;

    // 0x14162715d: mov rdi, r10
    rdi = v3864;

    // 0x141627185: mov r9, rbx
    r9 = v3762;

    // 0x14162718f: mov rcx, r9
    rcx = v3925;

    // 0x141627196: mov rax, r9
    rax = v3925;

    // 0x14162719d: shr rax, cl
    rax = v3940;

    // 0x1416271c1: mov r10, rbx
    r10 = v3762;

    // 0x1416271cf: mov rcx, r10
    rcx = v4003;

    // 0x1416271d6: mov rdi, r10
    rdi = v4003;

    // 0x1416271f8: mov r10, rbx
    r10 = v3762;

    // 0x141627202: mov rcx, r10
    rcx = v4072;

    // 0x141627209: mov rbx, r10
    rbx = v4072;

    // 0x14162726b: sub rax, rdx
    rax = v4197;

    // 0x14162726e: imul rax, r8
    rax = v4205;

    // 0x141627293: add rdx, rdi
    rdx = v4195;

    // 0x1416272c1: imul r15, qword ptr [rbp - 0x20]
    r15 = v4304;

    // 0x1416272d0: add rax, rsi
    rax = v4336;

    // 0x1416272d6: imul rax, qword ptr [rbp - 0x10]
    rax = v4344;

    // 0x141627301: imul rsi, qword ptr [rbp - 0x80]
    rsi = v4391;

    // 0x141627312: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3020;

    // 0x141627319: mov r9, rsi
    r9 = v4440;

    // 0x141627334: mov r13, r12
    r13 = v4476;

    // 0x141627346: add r13, rax
    r13 = v4489;

    // 0x141627350: mov rax, r14
    rax = v4512;

    // 0x141627357: add rax, r13
    rax = v4504;

    // 0x141627398: mov rdi, rax
    rdi = v4525;

    // 0x1416273a7: mov rcx, rax
    rcx = v4525;

    // 0x1416273fa: mov r11, qword ptr [rbp - 0x90]
    r11 = v3020;

    // 0x141627401: mov rdx, r11
    rdx = v4784;

    // 0x141627414: mov rdx, r15
    rdx = v4542;

    // 0x1416274b8: mov rdx, r11
    rdx = v4784;

    // 0x1416274be: mov r12, r11
    r12 = v4784;

    // 0x1416274d6: mov rdi, r9
    rdi = v5094;

    // 0x1416274dd: add rdi, rsi
    rdi = v5090;

    // 0x1416274e7: mov r8, r10
    r8 = v5115;

    // 0x1416274ee: add r8, rdi
    r8 = v5107;

    // 0x1416274fe: add rbx, rbx
    rbx = v5138;

    // 0x14162750b: add rcx, r8
    rcx = v5153;

    // 0x14162750e: mov rdx, rcx
    rdx = v5155;

    // 0x141627511: sub rcx, rbx
    rcx = v5155;

    // 0x141627530: mov r11, r12
    r11 = v5074;

    // 0x141627544: imul rax, qword ptr [rbp - 0x10]
    rax = v5055;

    // 0x141627549: mov r9, rdi
    r9 = v5107;

    // 0x14162756c: mov r15, r10
    r15 = v5255;

    // 0x1416275af: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3805;

    // 0x1416275bb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3177;

    // 0x1416275c2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4213;

    // 0x1416275c6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4255;

    // 0x1416275f7: mov r14, qword ptr [rbp - 0x80]
    r14 = v3238;

    // 0x1416275fb: imul r15, r14
    r15 = v5490;

    // 0x141627610: mov r13, qword ptr [rbp - 0x18]
    r13 = v3072;

    // 0x141627614: mov rsi, r13
    rsi = v5533;

    // 0x141627617: xor rsi, rax
    rsi = t2;

    // 0x14162761a: imul rsi, rax
    rsi = t3;

    // 0x14162761e: mov rcx, rsi
    rcx = v5544;

    // 0x141627621: shr rcx, 0x3c
    rcx = t4;

    // 0x141627625: mov rdx, rsi
    rdx = v5544;

    // 0x141627628: shr rdx, 0x20
    rdx = t5;

    // 0x14162762c: shr rdx, cl
    rdx = t6;

    // 0x141627639: mov r8, r13
    r8 = v5533;

    // 0x14162763c: mov r15, r13
    r15 = v5533;

    // 0x14162763f: xor r8, rdi
    r8 = t7;

    // 0x141627642: imul r8, rdi
    r8 = t8;

    // 0x141627646: mov rcx, r8
    rcx = v5586;

    // 0x141627649: shr rcx, 0x3c
    rcx = t9;

    // 0x14162764d: mov r9, r8
    r9 = v5586;

    // 0x141627650: shr r9, 0x20
    r9 = t10;

    // 0x141627654: shr r9, cl
    r9 = t11;

    // 0x141627657: xor rdx, rsi
    rdx = t12;

    // 0x14162765a: imul rdx, rax
    rdx = t13;

    // 0x14162765e: xor r9, r8
    r9 = t14;

    // 0x141627661: imul r9, rdi
    r9 = t15;

    // 0x141627665: xor r9, rdx
    r9 = t16;

    // 0x141627672: add rax, r9
    rax = t17;

    // 0x14162767f: mov rdi, r13
    rdi = v5533;

    // 0x141627682: xor rdi, rsi
    rdi = t18;

    // 0x141627685: imul rdi, rsi
    rdi = t19;

    // 0x141627689: mov rcx, rdi
    rcx = v5665;

    // 0x14162768c: shr rcx, 0x3c
    rcx = t20;

    // 0x141627690: mov r8, rdi
    r8 = v5665;

    // 0x141627693: shr r8, 0x20
    r8 = t21;

    // 0x141627697: shr r8, cl
    r8 = t22;

    // 0x14162769a: xor r8, rdi
    r8 = t23;

    // 0x14162769d: imul r8, rsi
    r8 = t24;

    // 0x1416276a1: xor r8, rdx
    r8 = t25;

    // 0x1416276ae: xor rdi, r8
    rdi = t26;

    // 0x1416276bb: mov r8, r13
    r8 = v5533;

    // 0x1416276be: xor r8, rsi
    r8 = t27;

    // 0x1416276c1: imul r8, rsi
    r8 = t28;

    // 0x1416276c5: mov rcx, r8
    rcx = v5732;

    // 0x1416276c8: shr rcx, 0x3c
    rcx = t29;

    // 0x1416276cc: mov r9, r8
    r9 = v5732;

    // 0x1416276cf: shr r9, 0x20
    r9 = t30;

    // 0x1416276d3: shr r9, cl
    r9 = t31;

    // 0x1416276d6: xor r9, r8
    r9 = t32;

    // 0x1416276d9: imul r9, rsi
    r9 = t33;

    // 0x1416276dd: xor r9, rdx
    r9 = t34;

    // 0x1416276ea: xor rcx, r9
    rcx = t35;

    // 0x1416276ef: or rcx, rdi
    rcx = t36;

    // 0x1416276f2: sete sil
    rsi = t37;

    // 0x141627700: mov r8, r13
    r8 = v5533;

    // 0x141627703: xor r8, rdi
    r8 = t38;

    // 0x141627706: imul r8, rdi
    r8 = t39;

    // 0x14162770a: mov rcx, r8
    rcx = v5815;

    // 0x14162770d: shr rcx, 0x3c
    rcx = t40;

    // 0x141627711: mov r9, r8
    r9 = v5815;

    // 0x141627714: shr r9, 0x20
    r9 = t41;

    // 0x141627718: shr r9, cl
    r9 = t42;

    // 0x14162771b: xor r9, r8
    r9 = t43;

    // 0x14162771e: imul r9, rdi
    r9 = t44;

    // 0x141627722: xor r9, rdx
    r9 = t45;

    // 0x141627737: sete cl
    rcx = t46;

    // 0x14162773a: and ecx, esi
    rcx = t47;

    // 0x14162773c: mov r11, rcx
    r11 = v5877;

    // 0x14162774d: mov rdi, r12
    rdi = v5074;

    // 0x141627750: xor rdi, rdx
    rdi = v5897;

    // 0x141627757: mov rcx, rdi
    rcx = v5908;

    // 0x14162775e: mov rsi, rdi
    rsi = v5908;

    // 0x141627772: mov r9, r12
    r9 = v5074;

    // 0x141627775: xor r9, r8
    r9 = v5937;

    // 0x14162777c: mov rcx, r9
    rcx = v5948;

    // 0x141627783: mov r10, r9
    r10 = v5948;

    // 0x1416277b5: mov r8, r12
    r8 = v5074;

    // 0x1416277b8: xor r8, rdx
    r8 = v6015;

    // 0x1416277bf: mov rcx, r8
    rcx = v6026;

    // 0x1416277c6: mov r9, r8
    r9 = v6026;

    // 0x1416277e7: imul rax, r11
    rax = t48;

    // 0x1416277eb: mov r11, qword ptr [rbp - 0x88]
    r11 = v2846;

    // 0x1416277f5: mov r10, qword ptr [rbp - 0x20]
    r10 = v2876;

    // 0x14162780a: sub rdx, rax
    rdx = t49;

    // 0x14162780d: imul rdx, r8
    rdx = v6112;

    // 0x141627821: mov r8, r12
    r8 = v5074;

    // 0x141627824: xor r8, rdi
    r8 = v6133;

    // 0x14162782b: mov rcx, r8
    rcx = v6144;

    // 0x141627832: mov r9, r8
    r9 = v6144;

    // 0x141627843: mov rdi, r10
    rdi = v6090;

    // 0x14162786a: mov rbx, r8
    rbx = v6216;

    // 0x14162787b: mov r9, r12
    r9 = v5074;

    // 0x14162787e: xor r9, r8
    r9 = v6236;

    // 0x141627885: mov rcx, r9
    rcx = v6247;

    // 0x14162788c: mov rdi, r9
    rdi = v6247;

    // 0x141627893: shr rdi, cl
    rdi = v6262;

    // 0x1416278a0: add rdx, rax
    rdx = t50;

    // 0x1416278a3: sub rdi, rdx
    rdi = t51;

    // 0x1416278b0: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3059;

    // 0x1416278b7: mov r8, r10
    r8 = v6312;

    // 0x1416278ba: xor r8, rax
    r8 = t52;

    // 0x1416278bd: imul r8, rax
    r8 = t53;

    // 0x1416278c1: mov rcx, r8
    rcx = v6323;

    // 0x1416278c4: shr rcx, 0x3c
    rcx = t54;

    // 0x1416278c8: mov rsi, r8
    rsi = v6323;

    // 0x1416278cb: shr rsi, 0x20
    rsi = t55;

    // 0x1416278cf: shr rsi, cl
    rsi = t56;

    // 0x1416278dc: add r13, rdi
    r13 = t57;

    // 0x1416278df: xor rsi, r8
    rsi = t58;

    // 0x1416278e2: imul rsi, rax
    rsi = t59;

    // 0x1416278f0: mov r8, r10
    r8 = v6312;

    // 0x1416278f3: xor r8, rdi
    r8 = t60;

    // 0x1416278f6: imul r8, rdi
    r8 = t61;

    // 0x1416278fa: mov rcx, r8
    rcx = v6384;

    // 0x1416278fd: shr rcx, 0x3c
    rcx = t62;

    // 0x141627901: mov rax, r8
    rax = v6384;

    // 0x141627904: shr rax, 0x20
    rax = t63;

    // 0x141627908: shr rax, cl
    rax = t64;

    // 0x14162790b: xor rax, r8
    rax = t65;

    // 0x14162790e: imul rax, rdi
    rax = t66;

    // 0x141627916: xor rsi, rax
    rsi = t67;

    // 0x141627925: xor rdi, rsi
    rdi = t68;

    // 0x141627928: sete cl
    rcx = t69;

    // 0x14162793c: mov r8, r10
    r8 = v6312;

    // 0x14162793f: mov rbx, r10
    rbx = v6312;

    // 0x141627942: xor r8, rsi
    r8 = t70;

    // 0x141627945: imul r8, rsi
    r8 = t71;

    // 0x141627949: mov rcx, r8
    rcx = v6477;

    // 0x14162794c: shr rcx, 0x3c
    rcx = t72;

    // 0x141627950: mov r10, r8
    r10 = v6477;

    // 0x141627953: shr r10, 0x20
    r10 = t73;

    // 0x141627957: shr r10, cl
    r10 = t74;

    // 0x14162795a: xor r10, r8
    r10 = t75;

    // 0x14162795d: imul r10, rsi
    r10 = t76;

    // 0x141627961: xor r10, rax
    r10 = t77;

    // 0x14162796e: xor rsi, r10
    rsi = t78;

    // 0x141627975: or rsi, rdi
    rsi = t79;

    // 0x141627982: mov r8, rbx
    r8 = v6468;

    // 0x141627985: xor r8, rdi
    r8 = t80;

    // 0x141627988: imul r8, rdi
    r8 = t81;

    // 0x14162798c: mov rcx, r8
    rcx = v6555;

    // 0x14162798f: shr rcx, 0x3c
    rcx = t82;

    // 0x141627993: mov r10, r8
    r10 = v6555;

    // 0x141627996: shr r10, 0x20
    r10 = t83;

    // 0x14162799a: shr r10, cl
    r10 = t84;

    // 0x14162799d: xor r10, r8
    r10 = t85;

    // 0x1416279a0: imul r10, rdi
    r10 = t86;

    // 0x1416279a4: xor r10, rax
    r10 = t87;

    // 0x1416279b3: xor rax, r10
    rax = t88;

    // 0x1416279b6: sete cl
    rcx = t89;

    // 0x1416279bf: or rax, rsi
    rax = t90;

    // 0x1416279c7: setne cl
    rcx = t91;

    // 0x1416279ca: add r13, rdx
    r13 = v6294;

    // 0x1416279cd: mov rax, qword ptr [rbp - 0x10]
    rax = v3444;

    // 0x1416279d1: and ecx, eax
    rcx = t92;

    // 0x1416279d3: mov rdi, rcx
    rdi = v6649;

    // 0x1416279da: mov r9, qword ptr [rbp - 0x48]
    r9 = v4171;

    // 0x1416279ef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3762;

    // 0x1416279fa: mov rcx, rsi
    rcx = v6700;

    // 0x141627a01: mov rdx, rsi
    rdx = v6700;

    // 0x141627a20: sub r8, r13
    r8 = t93;

    // 0x141627a23: imul r8, rdi
    r8 = t94;

    // 0x141627a27: sub rdx, r13
    rdx = t95;

    // 0x141627a2a: sub rdx, r8
    rdx = t96;

    // 0x141627a37: mov r10, r15
    r10 = v5577;

    // 0x141627a3a: xor r10, rsi
    r10 = t97;

    // 0x141627a3d: imul r10, rsi
    r10 = t98;

    // 0x141627a41: mov rcx, r10
    rcx = v6788;

    // 0x141627a44: shr rcx, 0x3c
    rcx = t99;

    // 0x141627a48: mov rax, r10
    rax = v6788;

    // 0x141627a4b: shr rax, 0x20
    rax = t100;

    // 0x141627a4f: shr rax, cl
    rax = t101;

    // 0x141627a5c: add rdi, rdx
    rdi = t102;

    // 0x141627a5f: xor rax, r10
    rax = t103;

    // 0x141627a62: imul rax, rsi
    rax = t104;

    // 0x141627a70: mov rsi, r15
    rsi = v5577;

    // 0x141627a73: xor rsi, rdx
    rsi = t105;

    // 0x141627a76: imul rsi, rdx
    rsi = t106;

    // 0x141627a7a: mov rcx, rsi
    rcx = v6849;

    // 0x141627a7d: shr rcx, 0x3c
    rcx = t107;

    // 0x141627a81: mov r10, rsi
    r10 = v6849;

    // 0x141627a84: shr r10, 0x20
    r10 = t108;

    // 0x141627a88: shr r10, cl
    r10 = t109;

    // 0x141627a8b: xor r10, rsi
    r10 = t110;

    // 0x141627a8e: imul r10, rdx
    r10 = t111;

    // 0x141627a99: mov r12, r14
    r12 = v5506;

    // 0x141627a9f: lea rdx, [r8 + rdi]
    rdx = v6757;

    // 0x141627aa3: add rdx, r13
    rdx = t112;

    // 0x141627ab0: sub rsi, rdx
    rsi = t113;

    // 0x141627aba: imul rsi, rcx
    rsi = v6916;

    // 0x141627abe: xor r10, rax
    r10 = t114;

    // 0x141627ad1: sete r9b
    r9 = t115;

    // 0x141627ae3: mov r11, r15
    r11 = v5577;

    // 0x141627ae6: xor r11, r10
    r11 = t116;

    // 0x141627ae9: imul r11, r10
    r11 = t117;

    // 0x141627aed: mov rcx, r11
    rcx = v6985;

    // 0x141627af0: shr rcx, 0x3c
    rcx = t118;

    // 0x141627af4: mov rbx, r11
    rbx = v6985;

    // 0x141627af7: shr rbx, 0x20
    rbx = t119;

    // 0x141627afb: shr rbx, cl
    rbx = t120;

    // 0x141627afe: xor rbx, r11
    rbx = t121;

    // 0x141627b01: imul rbx, r10
    rbx = t122;

    // 0x141627b05: xor rbx, rax
    rbx = t123;

    // 0x141627b15: sete r10b
    r10 = t124;

    // 0x141627b27: mov r11, r15
    r11 = v5577;

    // 0x141627b2a: xor r11, r14
    r11 = t125;

    // 0x141627b2d: imul r11, r14
    r11 = t126;

    // 0x141627b31: mov rcx, r11
    rcx = v7059;

    // 0x141627b34: shr rcx, 0x3c
    rcx = t127;

    // 0x141627b38: mov rbx, r11
    rbx = v7059;

    // 0x141627b3b: shr rbx, 0x20
    rbx = t128;

    // 0x141627b3f: shr rbx, cl
    rbx = t129;

    // 0x141627b42: xor rbx, r11
    rbx = t130;

    // 0x141627b45: imul rbx, r14
    rbx = t131;

    // 0x141627b49: mov r14d, r9d
    r14 = t132;

    // 0x141627b4c: and r14b, r10b
    r14 = t133;

    // 0x141627b4f: and r14b, r12b
    r14 = t134;

    // 0x141627b52: xor rbx, rax
    rbx = t135;

    // 0x141627b65: sete r15b
    r15 = t136;

    // 0x141627b7a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3072;

    // 0x141627b7e: xor r11, r10
    r11 = t137;

    // 0x141627b81: imul r11, r10
    r11 = t138;

    // 0x141627b85: mov rcx, r11
    rcx = v7160;

    // 0x141627b88: shr rcx, 0x3c
    rcx = t139;

    // 0x141627b8c: mov r12, r11
    r12 = v7160;

    // 0x141627b8f: shr r12, 0x20
    r12 = t140;

    // 0x141627b93: shr r12, cl
    r12 = t141;

    // 0x141627ba0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4419;

    // 0x141627ba4: mov r9, qword ptr [rbp - 0x50]
    r9 = v5512;

    // 0x141627bac: xor r12, r11
    r12 = t142;

    // 0x141627baf: imul r12, r10
    r12 = t143;

    // 0x141627bb3: xor r12, rax
    r12 = t144;

    // 0x141627bba: mov rax, r12
    rax = v7217;

    // 0x141627bbd: sub rax, r13
    rax = t145;

    // 0x141627bc0: sub rax, r8
    rax = t146;

    // 0x141627bc3: sub rax, rdi
    rax = v7245;

    // 0x141627bc6: sub rax, rsi
    rax = t147;

    // 0x141627bd3: add rcx, rax
    rcx = t148;

    // 0x141627bd6: add rdx, qword ptr [rbp - 0xb8]
    rdx = t149;

    // 0x141627bdd: add rdx, rsi
    rdx = t150;

    // 0x141627bea: add rax, rdx
    rax = t151;

    // 0x141627bed: movzx edx, r14b
    rdx = t152;

    // 0x141627bf1: and edx, r15d
    rdx = t153;

    // 0x141627bf8: imul rcx, rdx
    rcx = t154;

    // 0x141627bfc: add rax, rcx
    rax = t155;

    // 0x141627c0d: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x141627c11: imul r15, r12
    r15 = t156;

    // 0x141627c15: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2831;

    // 0x141627c1c: sub r12, rdi
    r12 = t157;

    // 0x141627c1f: mov rax, qword ptr [rbp - 0x30]
    rax = v5877;

    // 0x141627c23: imul rax, r12
    rax = t158;

    // 0x141627c27: lea rcx, [rdi + rax]
    rcx = t159;

    // 0x141627c2f: sub r15, rcx
    r15 = t160;

    // 0x141627c32: imul r15, qword ptr [rbp - 0x28]
    r15 = v7388;

    // 0x141627c37: add rax, r15
    rax = t161;

    // 0x141627c3a: sub r12, rax
    r12 = t162;

    // 0x141627c3d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2981;

    // 0x141627c44: mov ecx, r11d
    rcx = t163;

    // 0x141627c47: and ecx, edi
    rcx = t164;

    // 0x141627c49: add ecx, ecx
    rcx = t165;

    // 0x141627c4b: lea eax, [r11 + rdi]
    rax = t166;

    // 0x141627c4f: mov r10d, eax
    r10 = t166;

    // 0x141627c52: sub eax, ecx
    rax = t167;

    // 0x141627c54: mov rcx, r11
    rcx = v7416;

    // 0x141627c57: shr rcx, 0x1d
    rcx = t168;

    // 0x141627c5b: mov r8, rdi
    r8 = v7359;

    // 0x141627c62: and r8d, ecx
    r8 = t169;

    // 0x141627c65: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6649;

    // 0x141627c69: or rcx, qword ptr [rbp - 0x20]
    rcx = v7478;

    // 0x141627c71: imul r12, rcx
    r12 = t170;

    // 0x141627c80: and r10d, r14d
    r10 = t171;

    // 0x141627c83: and eax, r14d
    rax = t172;

    // 0x141627c86: mov rsi, r11
    rsi = v7416;

    // 0x141627c89: shr rsi, 0x1e
    rsi = t173;

    // 0x141627c8d: mov rcx, rdi
    rcx = v7359;

    // 0x141627c94: lea edx, [rsi + rcx]
    rdx = t174;

    // 0x141627ca0: seta r9b
    r9 = t175;

    // 0x141627caa: seta r13b
    r13 = t176;

    // 0x141627cae: add edx, r9d
    rdx = t177;

    // 0x141627cb1: mov ebx, edx
    rbx = t177;

    // 0x141627cb3: and ebx, r14d
    rbx = t178;

    // 0x141627cb6: sub edx, r8d
    rdx = t179;

    // 0x141627cb9: sub edx, r13d
    rdx = t180;

    // 0x141627cbc: mov r10d, edx
    r10 = t180;

    // 0x141627cbf: and r10d, r14d
    r10 = t181;

    // 0x141627cc2: shl rdx, 0x1e
    rdx = t182;

    // 0x141627cc6: or rdx, rax
    rdx = t183;

    // 0x141627cc9: mov rax, rdi
    rax = v7359;

    // 0x141627cd0: mov r14, r11
    r14 = v7416;

    // 0x141627cd3: shr r11, 0x3b
    r11 = t184;

    // 0x141627cda: shr r14, 0x3c
    r14 = t185;

    // 0x141627ce4: seta cl
    rcx = t186;

    // 0x141627ce7: add esi, r9d
    rsi = t187;

    // 0x141627cf0: sete sil
    rsi = t188;

    // 0x141627cf4: and r9b, sil
    r9 = t189;

    // 0x141627cf7: or r9b, cl
    r9 = t190;

    // 0x141627cfd: seta cl
    rcx = t191;

    // 0x141627d00: add r8d, r13d
    r8 = t192;

    // 0x141627d03: neg r8d
    r8 = t193;

    // 0x141627d0d: sete bl
    rbx = t194;

    // 0x141627d10: and r13b, bl
    r13 = t195;

    // 0x141627d13: or r13b, cl
    r13 = t196;

    // 0x141627d16: add r13b, r11b
    r13 = t196;

    // 0x141627d19: add al, r14b
    rax = t197;

    // 0x141627d1c: add al, r9b
    rax = t198;

    // 0x141627d1f: sub al, r13b
    rax = t199;

    // 0x141627d2c: and rcx, rdx
    rcx = t200;

    // 0x141627d2f: movzx eax, al
    rax = t201;

    // 0x141627d32: shl rax, 0x3c
    rax = t202;

    // 0x141627d36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7375;

    // 0x141627d3a: sub rcx, rsi
    rcx = t203;

    // 0x141627d3d: sub rcx, r15
    rcx = t204;

    // 0x141627d40: add rcx, rax
    rcx = t205;

    // 0x141627d43: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2968;

    // 0x141627d4a: mov rax, rdx
    rax = v7862;

    // 0x141627d4d: sub rax, rsi
    rax = t206;

    // 0x141627d50: sub rax, r15
    rax = t207;

    // 0x141627d53: add r15, rsi
    r15 = t208;

    // 0x141627d56: sub rcx, r12
    rcx = t209;

    // 0x141627d59: sub rax, r12
    rax = t210;

    // 0x141627d5c: add r15, r12
    r15 = t211;

    // 0x141627d5f: mov r8, qword ptr [rbp - 0x48]
    r8 = v6671;

    // 0x141627d67: sub rax, rcx
    rax = v7898;

    // 0x141627d6a: add r15, rcx
    r15 = v7906;

    // 0x141627d6d: mov r14, qword ptr [rbp - 0x38]
    r14 = v7310;

    // 0x141627d71: or r14, qword ptr [rbp - 0x10]
    r14 = t212;

    // 0x141627d75: imul rax, r14
    rax = t213;

    // 0x141627d79: add r15, rax
    r15 = t214;

    // 0x141627d7c: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x141627d83: mov rax, qword ptr [rbp - 0x18]
    rax = v7332;

    // 0x141627da0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2818;

    // 0x141627da7: sub rdi, rdx
    rdi = t215;

    // 0x141627daa: mov rax, rcx
    rax = v7985;

    // 0x141627dad: sub rax, rdx
    rax = t216;

    // 0x141627db0: mov rsi, rdx
    rsi = v7862;

    // 0x141627db3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6092;

    // 0x141627db7: mov r15, rbx
    r15 = v8015;

    // 0x141627dba: mov r11, qword ptr [rbp - 0x30]
    r11 = v5877;

    // 0x141627dbe: or r15, r11
    r15 = t217;

    // 0x141627dc1: mov r12, qword ptr [rbp - 0x78]
    r12 = v7480;

    // 0x141627dc5: or r15, r12
    r15 = t218;

    // 0x141627dc8: mov rdx, r8
    rdx = v7914;

    // 0x141627dcb: mov r9, r8
    r9 = v7914;

    // 0x141627dce: or rdx, r15
    rdx = v8030;

    // 0x141627dd1: imul rdi, rdx
    rdi = t219;

    // 0x141627dd5: add rsi, rdi
    rsi = t220;

    // 0x141627dd8: sub rax, rdi
    rax = t221;

    // 0x141627ddb: imul rax, r14
    rax = t222;

    // 0x141627ddf: add rax, rsi
    rax = t223;

    // 0x141627df0: mov rax, qword ptr [rbp - 0x118]
    rax = v3007;

    // 0x141627df7: imul rsi, rax
    rsi = t224;

    // 0x141627dfb: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3305;

    // 0x141627e02: sub rax, r10
    rax = t225;

    // 0x141627e0f: add rax, r8
    rax = t226;

    // 0x141627e12: mov rdi, r11
    rdi = v8019;

    // 0x141627e15: imul rdi, rax
    rdi = t227;

    // 0x141627e19: sub rsi, rdi
    rsi = t228;

    // 0x141627e1c: sub rsi, r10
    rsi = t229;

    // 0x141627e1f: add rsi, r8
    rsi = t230;

    // 0x141627e22: imul rsi, rbx
    rsi = v8141;

    // 0x141627e26: mov r8, r12
    r8 = v8028;

    // 0x141627e29: or r8, r9
    r8 = v8153;

    // 0x141627e2c: sub rax, rsi
    rax = t231;

    // 0x141627e2f: sub rax, rdi
    rax = t232;

    // 0x141627e32: imul rax, r8
    rax = t233;

    // 0x141627e36: mov r8, qword ptr [rbp - 0x108]
    r8 = v3353;

    // 0x141627e3d: sub r8, rsi
    r8 = t234;

    // 0x141627e40: sub r8, rdi
    r8 = t235;

    // 0x141627e43: add rdi, qword ptr [rbp - 0x110]
    rdi = t236;

    // 0x141627e4a: add rdi, rsi
    rdi = t237;

    // 0x141627e4d: sub r8, rax
    r8 = t238;

    // 0x141627e50: add rdi, rax
    rdi = t239;

    // 0x141627e53: imul r8, r14
    r8 = t240;

    // 0x141627e57: add rdi, r8
    rdi = t241;

    // 0x141627e61: mov rax, qword ptr [rbp - 0x90]
    rax = v3020;

    // 0x141627e68: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5021;

    // 0x141627e72: imul rax, rdx
    rax = t242;

    // 0x141627e76: add rsi, rax
    rsi = t243;

    // 0x141627e79: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5471;

    // 0x141627e7d: sub rdx, rax
    rdx = t244;

    // 0x141627e80: imul rdx, r14
    rdx = t245;

    // 0x141627e84: add rdx, rsi
    rdx = t246;

    // 0x141627e98: mov r12, qword ptr [rbp - 0x88]
    r12 = v2846;

    // 0x141627ea2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3033;

    // 0x141627ea9: sub rsi, rax
    rsi = t247;

    // 0x141627eb6: add rdx, rsi
    rdx = t248;

    // 0x141627ed7: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6451;

    // 0x141627ede: mov eax, r11d
    rax = t249;

    // 0x141627ee1: mov r10b, byte ptr [rbp - 2]
    r10 = t250;

    // 0x141627ee5: and al, r10b
    rax = t251;

    // 0x141627ee8: movzx edi, al
    rdi = t252;

    // 0x141627eeb: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t253;

    // 0x141627ef2: and edi, r9d
    rdi = t254;

    // 0x141627ef5: or edi, ebx
    rdi = t254;

    // 0x141627efb: and edi, r8d
    rdi = t255;

    // 0x141627efe: or rdi, r14
    rdi = t256;

    // 0x141627f01: imul rdx, rdi
    rdx = t257;

    // 0x141627f05: add rsi, rdx
    rsi = t258;

    // 0x141627f0f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3046;

    // 0x141627f16: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5400;

    // 0x141627f1a: sub rdx, rsi
    rdx = t259;

    // 0x141627f1d: imul rdx, rdi
    rdx = t260;

    // 0x141627f21: add rdx, rsi
    rdx = t261;

    // 0x141627f2b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3059;

    // 0x141627f32: sub rcx, rdx
    rcx = t262;

    // 0x141627f35: imul rcx, r14
    rcx = t263;

    // 0x141627f39: add rcx, rdx
    rcx = t264;

    // 0x141627f43: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3098;

    // 0x141627f5b: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3085;

    // 0x141627f75: mov eax, dword ptr [rbp - 0x9c]
    rax = t265;

    // 0x141627f7b: and al, byte ptr [rbp - 1]
    rax = t266;

    // 0x141627f7e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3238;

    // 0x141627f82: and al, dil
    rax = t267;

    // 0x141627f85: movzx edx, al
    rdx = t268;

    // 0x141627f88: mov eax, dword ptr [rbp - 0x58]
    rax = t269;

    // 0x141627f8b: and eax, edx
    rax = t270;

    // 0x141627f8f: mov rdi, r12
    rdi = v8314;

    // 0x141627f94: or eax, edx
    rax = t271;

    // 0x141627f96: and r9b, r10b
    r9 = t272;

    // 0x141627f99: movzx edx, r9b
    rdx = t273;

    // 0x141627f9d: and r11d, edx
    r11 = t274;

    // 0x141627fa0: or r11d, ebx
    r11 = t274;

    // 0x141627fa3: and r11d, r8d
    r11 = t275;

    // 0x141627fa6: or r11d, eax
    r11 = t276;

    // 0x141627fa9: mov rax, r11
    rax = v8645;

    // 0x141627fac: mul rcx
    rax = t277;
    rdx = t278;

    // 0x141627faf: imul rsi, r11
    rsi = t279;

    // 0x141627fb3: or rdx, rsi
    rdx = t280;

    // 0x141627fb6: add rax, qword ptr [rbp - 0x130]
    rax = t281;

    // 0x141627fbd: adc rdx, qword ptr [rbp - 0x138]
    rdx = t282;

    // 0x141627fd2: imul r15, qword ptr [rbp - 0x160]
    r15 = t283;

    // 0x141627fe7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5419;

    // 0x141627fee: sub rcx, r15
    rcx = t284;

    // 0x141627ff1: add r15, qword ptr [rbp - 0x168]
    r15 = t285;

    // 0x141627ff8: mov r9, qword ptr [rbp - 0x48]
    r9 = v6671;

    // 0x141628000: sub rax, r15
    rax = t286;

    // 0x141628003: sub rax, rcx
    rax = v8745;

    // 0x141628006: mov rdx, rcx
    rdx = v8741;

    // 0x141628013: add rcx, rax
    rcx = t287;

    // 0x141628016: imul rcx, r14
    rcx = t288;

    // 0x14162801a: add r15, rdx
    r15 = v8731;

    // 0x141628027: add rax, r15
    rax = t289;

    // 0x14162802a: add rax, rcx
    rax = t290;

    // 0x14162803e: add rax, qword ptr [rbp - 0x60]
    rax = t291;

    // 0x14162804c: mov r8, qword ptr [rbp - 0x40]
    r8 = v6649;

    // 0x141628050: imul rcx, r8
    rcx = t292;

    // 0x141628054: add rax, rcx
    rax = t293;

    // 0x141628061: imul rcx, r8
    rcx = t294;

    // 0x141628065: add rcx, qword ptr [rbp - 0xb8]
    rcx = t295;

    // 0x141628076: add rdx, rcx
    rdx = t296;

    // 0x141628079: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7310;

    // 0x14162807d: imul rax, rbx
    rax = t297;

    // 0x141628081: add rdx, rax
    rdx = t298;

    // 0x141628095: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5877;

    // 0x141628099: imul rax, rcx
    rax = t299;

    // 0x1416280a7: imul rdx, rcx
    rdx = t300;

    // 0x1416280b5: add rcx, rdx
    rcx = t301;

    // 0x1416280b8: imul rcx, qword ptr [rbp - 0x28]
    rcx = v8905;

    // 0x1416280bd: sub rdx, rcx
    rdx = t302;

    // 0x1416280ca: add rsi, rdx
    rsi = t303;

    // 0x1416280d2: sub rdx, rsi
    rdx = v8917;

    // 0x1416280df: add rdi, rdx
    rdi = t304;

    // 0x1416280e2: imul rdi, r8
    rdi = t305;

    // 0x1416280e6: sub rdx, rdi
    rdx = t306;

    // 0x1416280f3: add r8, rdx
    r8 = t307;

    // 0x1416280fa: sub rdx, r8
    rdx = v8961;

    // 0x141628107: add r9, rdx
    r9 = t308;

    // 0x14162810a: imul r9, qword ptr [rbp - 0x10]
    r9 = v8993;

    // 0x14162810f: sub rdx, r9
    rdx = t309;

    // 0x14162811c: add r10, rdx
    r10 = t310;

    // 0x14162811f: imul r10, rbx
    r10 = t311;

    // 0x141628123: add rax, qword ptr [rbp - 0xc0]
    rax = t312;

    // 0x14162812a: add rax, rcx
    rax = t313;

    // 0x14162812d: add rax, rsi
    rax = v9035;

    // 0x141628130: add rax, rdi
    rax = t314;

    // 0x141628133: add rax, r8
    rax = v9051;

    // 0x141628136: add rax, r9
    rax = t315;

    // 0x141628139: add rax, r10
    rax = t316;

    // 0x141628146: add rcx, rax
    rcx = t317;

    // 0x141628149: add rcx, qword ptr [rbp - 0x18]
    rcx = t318;

    // 0x14162814d: mov r12, r13
    r12 = v7957;

    // 0x141628157: pop rbp
    rbp = v2057;

    // 0x1403ca89f: mov rsp, r12
    rsp = v9101;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7949;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8072;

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
    r9 = v8236;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8293;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8430;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8465;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8498;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t319;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8795;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ca8af: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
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
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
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

    // 0x140484ae1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a40ed7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a40ee8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141626d5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141626d6d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0xd;
    *(uint8_t*)0x7fff001fed7d = 0x91;
    *(uint8_t*)0x7fff001fed7c = 0x7;
    *(uint8_t*)0x7fff001fed7b = 0x68;
    *(uint8_t*)0x7fff001fed7a = 0x6a;
    *(uint8_t*)0x7fff001fed79 = 0x6f;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141626d79: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t404;
    *(uint8_t*)0x7fff001fedbe = t405;
    *(uint8_t*)0x7fff001fedbd = t406;
    *(uint8_t*)0x7fff001fedbc = t407;
    *(uint8_t*)0x7fff001fedbb = t408;
    *(uint8_t*)0x7fff001fedba = t409;
    *(uint8_t*)0x7fff001fedb9 = t410;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141626d82: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t411;
    *(uint8_t*)0x7fff001fed0e = t412;
    *(uint8_t*)0x7fff001fed0d = t413;
    *(uint8_t*)0x7fff001fed0c = t414;
    *(uint8_t*)0x7fff001fed0b = t415;
    *(uint8_t*)0x7fff001fed0a = t416;
    *(uint8_t*)0x7fff001fed09 = t417;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x141626d8e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x141626dbe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x82985a524c3347b2;

    // 0x141626dec: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x141626e18: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t418;
    *(uint8_t*)0x7fff001fed36 = t419;
    *(uint8_t*)0x7fff001fed35 = t420;
    *(uint8_t*)0x7fff001fed34 = t421;
    *(uint8_t*)0x7fff001fed33 = t422;
    *(uint8_t*)0x7fff001fed32 = t423;
    *(uint8_t*)0x7fff001fed31 = t424;
    *(uint64_t*)0x7fff001fed30 = v2968;

    // 0x141626e27: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t425;
    *(uint8_t*)0x7fff001fed56 = t426;
    *(uint8_t*)0x7fff001fed55 = t427;
    *(uint8_t*)0x7fff001fed54 = t428;
    *(uint8_t*)0x7fff001fed53 = t429;
    *(uint8_t*)0x7fff001fed52 = t430;
    *(uint8_t*)0x7fff001fed51 = t431;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x141626e36: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2994;

    // 0x141626e45: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t432;
    *(uint8_t*)0x7fff001fed1e = t433;
    *(uint8_t*)0x7fff001fed1d = t434;
    *(uint8_t*)0x7fff001fed1c = t435;
    *(uint8_t*)0x7fff001fed1b = t436;
    *(uint8_t*)0x7fff001fed1a = t437;
    *(uint8_t*)0x7fff001fed19 = t438;
    *(uint64_t*)0x7fff001fed18 = v3007;

    // 0x141626e54: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3020;

    // 0x141626e63: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t439;
    *(uint8_t*)0x7fff001fecf6 = t440;
    *(uint8_t*)0x7fff001fecf5 = t441;
    *(uint8_t*)0x7fff001fecf4 = t442;
    *(uint8_t*)0x7fff001fecf3 = t443;
    *(uint8_t*)0x7fff001fecf2 = t444;
    *(uint8_t*)0x7fff001fecf1 = t445;
    *(uint64_t*)0x7fff001fecf0 = v3033;

    // 0x141626e72: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t446;
    *(uint8_t*)0x7fff001fecee = t447;
    *(uint8_t*)0x7fff001feced = t448;
    *(uint8_t*)0x7fff001fecec = t449;
    *(uint8_t*)0x7fff001feceb = t450;
    *(uint8_t*)0x7fff001fecea = t451;
    *(uint8_t*)0x7fff001fece9 = t452;
    *(uint64_t*)0x7fff001fece8 = v3046;

    // 0x141626e81: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t453;
    *(uint8_t*)0x7fff001fed86 = t454;
    *(uint8_t*)0x7fff001fed85 = t455;
    *(uint8_t*)0x7fff001fed84 = t456;
    *(uint8_t*)0x7fff001fed83 = t457;
    *(uint8_t*)0x7fff001fed82 = t458;
    *(uint8_t*)0x7fff001fed81 = t459;
    *(uint64_t*)0x7fff001fed80 = v3059;

    // 0x141626e90: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v3072;

    // 0x141626e9c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3085;

    // 0x141626eab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3098;

    // 0x141626ec4: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fecb0 = v2960;

    // 0x141626ef5: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xfd;
    *(uint8_t*)0x7fff001fecce = 0x14;
    *(uint8_t*)0x7fff001feccd = 0x91;
    *(uint8_t*)0x7fff001feccc = 0x9e;
    *(uint8_t*)0x7fff001feccb = 0xf3;
    *(uint8_t*)0x7fff001fecca = 0xaf;
    *(uint8_t*)0x7fff001fecc9 = 0x35;
    *(uint64_t*)0x7fff001fecc8 = v3157;

    // 0x141626f09: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3177;

    // 0x141626f13: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t467;
    *(uint8_t*)0x7fff001fecd6 = t468;
    *(uint8_t*)0x7fff001fecd5 = t469;
    *(uint8_t*)0x7fff001fecd4 = t470;
    *(uint8_t*)0x7fff001fecd3 = t471;
    *(uint8_t*)0x7fff001fecd2 = t472;
    *(uint8_t*)0x7fff001fecd1 = t473;
    *(uint64_t*)0x7fff001fecd0 = v3196;

    // 0x141626f2a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x156ac5994412d910;

    // 0x141626f6e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xd;
    *(uint8_t*)0x7fff001fed3e = 0xa3;
    *(uint8_t*)0x7fff001fed3d = 0x81;
    *(uint8_t*)0x7fff001fed3c = 0x63;
    *(uint8_t*)0x7fff001fed3b = 0x48;
    *(uint8_t*)0x7fff001fed3a = 0x51;
    *(uint8_t*)0x7fff001fed39 = 0x5a;
    *(uint64_t*)0x7fff001fed38 = v3305;

    // 0x141626f82: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xbf;
    *(uint8_t*)0x7fff001fed46 = 0xe3;
    *(uint8_t*)0x7fff001fed45 = 0xee;
    *(uint8_t*)0x7fff001fed44 = 0x9f;
    *(uint8_t*)0x7fff001fed43 = 0xe3;
    *(uint8_t*)0x7fff001fed42 = 0xe8;
    *(uint8_t*)0x7fff001fed41 = 0x1d;
    *(uint64_t*)0x7fff001fed40 = v3325;

    // 0x141626f99: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xe1;
    *(uint8_t*)0x7fff001fed2e = 0x40;
    *(uint8_t*)0x7fff001fed2d = 0xd9;
    *(uint8_t*)0x7fff001fed2c = 0x77;
    *(uint8_t*)0x7fff001fed2b = 0xd1;
    *(uint8_t*)0x7fff001fed2a = 0x38;
    *(uint8_t*)0x7fff001fed29 = 0xac;
    *(uint64_t*)0x7fff001fed28 = v3353;

    // 0x141626fa7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3238;

    // 0x141626fb8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x1e;
    *(uint8_t*)0x7fff001fed26 = 0xbf;
    *(uint8_t*)0x7fff001fed25 = 0x26;
    *(uint8_t*)0x7fff001fed24 = 0x88;
    *(uint8_t*)0x7fff001fed23 = 0x2e;
    *(uint8_t*)0x7fff001fed22 = 0xc7;
    *(uint8_t*)0x7fff001fed21 = 0x53;
    *(uint64_t*)0x7fff001fed20 = v3391;

    // 0x141626fdc: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4dd3ce01b28cd5a0;

    // 0x141626fe3: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3444;

    // 0x141626ff3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x4dd3ce01b28cd59f;

    // 0x141626ff9: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14162702f: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xee;
    *(uint8_t*)0x7fff001fed16 = 0xf0;
    *(uint8_t*)0x7fff001fed15 = 0x85;
    *(uint8_t*)0x7fff001fed14 = 0x14;
    *(uint8_t*)0x7fff001fed13 = 0x1f;
    *(uint8_t*)0x7fff001fed12 = 0x9d;
    *(uint8_t*)0x7fff001fed11 = 0x92;
    *(uint64_t*)0x7fff001fed10 = v3534;

    // 0x141627046: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x47;
    *(uint8_t*)0x7fff001fed06 = 0x2e;
    *(uint8_t*)0x7fff001fed05 = 0xac;
    *(uint8_t*)0x7fff001fed04 = 0xb0;
    *(uint8_t*)0x7fff001fed03 = 0x36;
    *(uint8_t*)0x7fff001fed02 = 0xe0;
    *(uint8_t*)0x7fff001fed01 = 0xed;
    *(uint64_t*)0x7fff001fed00 = v3561;

    // 0x141627051: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3580;

    // 0x141627062: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3410;

    // 0x1416270ba: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x47;
    *(uint8_t*)0x7fff001fecb6 = 0x2e;
    *(uint8_t*)0x7fff001fecb5 = 0xac;
    *(uint8_t*)0x7fff001fecb4 = 0xb0;
    *(uint8_t*)0x7fff001fecb3 = 0x36;
    *(uint8_t*)0x7fff001fecb2 = 0xe0;
    *(uint8_t*)0x7fff001fecb1 = 0xed;
    *(uint128_t*)0x7fff001fecb0 = 0x472eacb036e0ed2a;

    // 0x141627121: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3805;

    // 0x1416271c4: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3762;

    // 0x1416271ea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x27;
    *(uint8_t*)0x7fff001fedde = 0x4c;
    *(uint8_t*)0x7fff001feddd = 0x3f;
    *(uint8_t*)0x7fff001feddc = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v3961;

    // 0x141627237: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xb10cad796c2f1214;

    // 0x14162723e: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14162724b: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141627256: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4171;

    // 0x141627272: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4213;

    // 0x141627296: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4255;

    // 0x1416272a7: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0x7e;
    *(uint8_t*)0x7fff001fedad = 0x7d;
    *(uint8_t*)0x7fff001fedac = 0x7;
    *(uint8_t*)0x7fff001fedab = 0xc7;
    *(uint8_t*)0x7fff001fedaa = 0xcd;
    *(uint8_t*)0x7fff001feda9 = 0x21;
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x141627309: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4419;

    // 0x141627326: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141627342: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4489;

    // 0x1416273a4: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1416273b6: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416273bc: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x6cdb7f7;

    // 0x14162741e: cmp qword ptr [rbp - 0x68], r13
    *(bytes<0>*)<sym> = v4489;

    // 0x14162742b: cmp r13, r15
    *(bytes<0>*)<sym> = v4535;

    // 0x141627444: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141627452: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141627467: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x759cf25;

    // 0x141627575: cmp rsi, r9
    *(bytes<0>*)<sym> = v5090;

    // 0x14162757b: cmp r10, r9
    *(bytes<0>*)<sym> = v5255;

    // 0x141627596: cmp rdx, r8
    *(bytes<0>*)<sym> = v5271;

    // 0x14162759f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416275b7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x47;
    *(uint8_t*)0x7fff001fedc6 = 0x2e;
    *(uint8_t*)0x7fff001fedc5 = 0xac;
    *(uint8_t*)0x7fff001fedc4 = 0xb0;
    *(uint8_t*)0x7fff001fedc3 = 0x36;
    *(uint8_t*)0x7fff001fedc2 = 0xe0;
    *(uint8_t*)0x7fff001fedc1 = 0xed;
    *(uint64_t*)0x7fff001fedc0 = v5400;

    // 0x1416275ce: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x68;
    *(uint8_t*)0x7fff001fed9e = 0x6d;
    *(uint8_t*)0x7fff001fed9d = 0x65;
    *(uint8_t*)0x7fff001fed9c = 0x37;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0xa6;
    *(uint8_t*)0x7fff001fed99 = 0x21;
    *(uint64_t*)0x7fff001fed98 = v5419;

    // 0x1416275e3: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0x2e;
    *(uint8_t*)0x7fff001fed62 = 0xcd;
    *(uint8_t*)0x7fff001fed61 = 0xb7;
    *(uint64_t*)0x7fff001fed60 = v5021;

    // 0x1416275ed: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x35;
    *(uint8_t*)0x7fff001fedce = 0x3c;
    *(uint8_t*)0x7fff001fedcd = 0x1c;
    *(uint8_t*)0x7fff001fedcc = 0x1c;
    *(uint8_t*)0x7fff001fedcb = 0x4;
    *(uint8_t*)0x7fff001fedca = 0xf8;
    *(uint8_t*)0x7fff001fedc9 = 0xb;
    *(uint64_t*)0x7fff001fedc8 = v5471;

    // 0x141627602: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v5512;

    // 0x14162772f: cmp r9, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x14162773a: and ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x14162773f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t476;
    *(uint8_t*)0x7fff001fee06 = t477;
    *(uint8_t*)0x7fff001fee05 = t478;
    *(uint8_t*)0x7fff001fee04 = t479;
    *(uint8_t*)0x7fff001fee03 = t480;
    *(uint8_t*)0x7fff001fee02 = t481;
    *(uint8_t*)0x7fff001fee01 = t482;
    *(uint64_t*)0x7fff001fee00 = v5877;

    // 0x1416277fc: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6092;

    // 0x141627856: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2f2312666ee945ef;

    // 0x14162786d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6216;

    // 0x14162792b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6451;

    // 0x141627971: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t483;
    *(uint8_t*)0x7fff001fee2e = t483;

    // 0x1416279b9: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t484;
    *(uint32_t*)0x7fff001fed90 = t485;

    // 0x1416279d1: and ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1416279d6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t487;
    *(uint8_t*)0x7fff001fedf6 = t488;
    *(uint8_t*)0x7fff001fedf5 = t489;
    *(uint8_t*)0x7fff001fedf4 = t490;
    *(uint8_t*)0x7fff001fedf3 = t491;
    *(uint8_t*)0x7fff001fedf2 = t492;
    *(uint8_t*)0x7fff001fedf1 = t493;
    *(uint64_t*)0x7fff001fedf0 = v6649;

    // 0x1416279e1: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6671;

    // 0x141627ab6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6924;

    // 0x141627ace: cmp r10, rcx
    *(bytes<0>*)<sym> = t494;

    // 0x141627ad5: mov dword ptr [rbp - 0x58], r9d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t495;

    // 0x141627b12: cmp rbx, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x141627b19: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t497;
    *(uint8_t*)0x7fff001fee2f = t497;

    // 0x141627b49: mov r14d, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x141627b62: cmp rbx, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x141627b69: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t499;
    *(uint32_t*)0x7fff001fed94 = t500;

    // 0x141627ba8: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0xc7;
    *(uint8_t*)0x7fff001ff00e = 0x76;
    *(uint8_t*)0x7fff001ff00d = 0xea;
    *(uint8_t*)0x7fff001ff00c = 0x95;
    *(uint8_t*)0x7fff001ff00b = 0x33;
    *(uint8_t*)0x7fff001ff00a = 0xc5;
    *(uint8_t*)0x7fff001ff009 = 0xc3;
    *(uint64_t*)0x7fff001ff008 = v7193;

    // 0x141627bb6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t501;
    *(uint8_t*)0x7fff001fedd6 = t502;
    *(uint8_t*)0x7fff001fedd5 = t503;
    *(uint8_t*)0x7fff001fedd4 = t504;
    *(uint8_t*)0x7fff001fedd3 = t505;
    *(uint8_t*)0x7fff001fedd2 = t506;
    *(uint8_t*)0x7fff001fedd1 = t507;
    *(uint64_t*)0x7fff001fedd0 = v7217;

    // 0x141627bed: movzx edx, r14b
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x141627bf1: and edx, r15d
    *(bytes<0>*)<sym> = t510;

    // 0x141627bf4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v7310;

    // 0x141627bff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t518;
    *(uint8_t*)0x7fff001fee1e = t519;
    *(uint8_t*)0x7fff001fee1d = t520;
    *(uint8_t*)0x7fff001fee1c = t521;
    *(uint8_t*)0x7fff001fee1b = t522;
    *(uint8_t*)0x7fff001fee1a = t523;
    *(uint8_t*)0x7fff001fee19 = t524;
    *(uint64_t*)0x7fff001fee18 = v7332;

    // 0x141627c2b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint8_t*)0x7fff001fede3 = t529;
    *(uint8_t*)0x7fff001fede2 = t530;
    *(uint8_t*)0x7fff001fede1 = t531;
    *(uint64_t*)0x7fff001fede0 = v7375;

    // 0x141627c44: mov ecx, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x141627c47: and ecx, edi
    *(bytes<0>*)<sym> = t533;

    // 0x141627c49: add ecx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141627c4b: lea eax, [r11 + rdi]
    *(bytes<0>*)<sym> = t535;

    // 0x141627c52: sub eax, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x141627c62: and r8d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141627c6d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t538;
    *(uint8_t*)0x7fff001fedbe = t539;
    *(uint8_t*)0x7fff001fedbd = t540;
    *(uint8_t*)0x7fff001fedbc = t541;
    *(uint8_t*)0x7fff001fedbb = t491;
    *(uint8_t*)0x7fff001fedba = t492;
    *(uint8_t*)0x7fff001fedb9 = t493;
    *(uint64_t*)0x7fff001fedb8 = v7480;

    // 0x141627c80: and r10d, r14d
    *(bytes<0>*)<sym> = t542;

    // 0x141627c83: and eax, r14d
    *(bytes<0>*)<sym> = t543;

    // 0x141627c94: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t544;

    // 0x141627c9d: cmp ebx, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x141627ca7: cmp eax, r10d
    *(bytes<0>*)<sym> = t546;

    // 0x141627cae: add edx, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x141627cb3: and ebx, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x141627cb6: sub edx, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x141627cb9: sub edx, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x141627cbf: and r10d, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x141627ce2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x141627ce7: add esi, r9d
    *(bytes<0>*)<sym> = t553;

    // 0x141627cea: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x141627cfa: cmp r10d, ebx
    *(bytes<0>*)<sym> = t555;

    // 0x141627d00: add r8d, r13d
    *(bytes<0>*)<sym> = t556;

    // 0x141627d03: neg r8d
    *(bytes<0>*)<sym> = t557;

    // 0x141627d06: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t558;

    // 0x141627d2f: movzx eax, al
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x141627d87: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t561;
    *(uint8_t*)0x7fff001fee46 = t562;
    *(uint8_t*)0x7fff001fee45 = t563;
    *(uint8_t*)0x7fff001fee44 = t564;
    *(uint8_t*)0x7fff001fee43 = t565;
    *(uint8_t*)0x7fff001fee42 = t566;
    *(uint8_t*)0x7fff001fee41 = t567;
    *(uint64_t*)0x7fff001fee40 = v7959;

    // 0x141627d8b: mov qword ptr [r13 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t568;
    *(uint8_t*)0x7fff001fee4e = t569;
    *(uint8_t*)0x7fff001fee4d = t570;
    *(uint8_t*)0x7fff001fee4c = t571;
    *(uint8_t*)0x7fff001fee4b = t572;
    *(uint8_t*)0x7fff001fee4a = t573;
    *(uint8_t*)0x7fff001fee49 = t574;
    *(uint64_t*)0x7fff001fee48 = v7949;

    // 0x141627de2: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t575;
    *(uint8_t*)0x7fff001fee76 = t576;
    *(uint8_t*)0x7fff001fee75 = t577;
    *(uint8_t*)0x7fff001fee74 = t578;
    *(uint8_t*)0x7fff001fee73 = t579;
    *(uint8_t*)0x7fff001fee72 = t580;
    *(uint8_t*)0x7fff001fee71 = t581;
    *(uint64_t*)0x7fff001fee70 = v8072;

    // 0x141627e5a: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t582;
    *(uint8_t*)0x7fff001fef2e = t583;
    *(uint8_t*)0x7fff001fef2d = t584;
    *(uint8_t*)0x7fff001fef2c = t585;
    *(uint8_t*)0x7fff001fef2b = t586;
    *(uint8_t*)0x7fff001fef2a = t587;
    *(uint8_t*)0x7fff001fef29 = t588;
    *(uint64_t*)0x7fff001fef28 = v8236;

    // 0x141627e87: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t589;
    *(uint8_t*)0x7fff001fef36 = t590;
    *(uint8_t*)0x7fff001fef35 = t591;
    *(uint8_t*)0x7fff001fef34 = t592;
    *(uint8_t*)0x7fff001fef33 = t593;
    *(uint8_t*)0x7fff001fef32 = t594;
    *(uint8_t*)0x7fff001fef31 = t595;
    *(uint64_t*)0x7fff001fef30 = v8293;

    // 0x141627ede: mov eax, r11d
    *(bytes<0>*)<sym> = t596;

    // 0x141627ee8: movzx edi, al
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x141627eeb: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t485;

    // 0x141627ef2: and edi, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x141627efb: and edi, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x141627f08: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t601;
    *(uint8_t*)0x7fff001fef3e = t602;
    *(uint8_t*)0x7fff001fef3d = t603;
    *(uint8_t*)0x7fff001fef3c = t604;
    *(uint8_t*)0x7fff001fef3b = t605;
    *(uint8_t*)0x7fff001fef3a = t606;
    *(uint8_t*)0x7fff001fef39 = t607;
    *(uint64_t*)0x7fff001fef38 = v8430;

    // 0x141627f24: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t608;
    *(uint8_t*)0x7fff001fef66 = t609;
    *(uint8_t*)0x7fff001fef65 = t610;
    *(uint8_t*)0x7fff001fef64 = t611;
    *(uint8_t*)0x7fff001fef63 = t612;
    *(uint8_t*)0x7fff001fef62 = t613;
    *(uint8_t*)0x7fff001fef61 = t614;
    *(uint64_t*)0x7fff001fef60 = v8465;

    // 0x141627f3c: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t615;
    *(uint8_t*)0x7fff001fef96 = t616;
    *(uint8_t*)0x7fff001fef95 = t617;
    *(uint8_t*)0x7fff001fef94 = t618;
    *(uint8_t*)0x7fff001fef93 = t619;
    *(uint8_t*)0x7fff001fef92 = t620;
    *(uint8_t*)0x7fff001fef91 = t621;
    *(uint64_t*)0x7fff001fef90 = v8498;

    // 0x141627f75: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t500;

    // 0x141627f85: movzx edx, al
    *(bytes<0>*)<sym> = t622;
    *(bytes<0>*)<sym> = t623;

    // 0x141627f88: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t495;

    // 0x141627f8b: and eax, edx
    *(bytes<0>*)<sym> = t624;

    // 0x141627f94: or eax, edx
    *(bytes<0>*)<sym> = t625;

    // 0x141627f99: movzx edx, r9b
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x141627f9d: and r11d, edx
    *(bytes<0>*)<sym> = t628;

    // 0x141627fa3: and r11d, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x141627fa6: or r11d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x141627fc4: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t631;
    *(uint8_t*)0x7fff001fefae = t632;
    *(uint8_t*)0x7fff001fefad = t633;
    *(uint8_t*)0x7fff001fefac = t634;
    *(uint8_t*)0x7fff001fefab = t635;
    *(uint8_t*)0x7fff001fefaa = t636;
    *(uint8_t*)0x7fff001fefa9 = t637;
    *(uint64_t*)0x7fff001fefa8 = v8678;

    // 0x141627fcb: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t638;
    *(uint8_t*)0x7fff001fefa6 = t639;
    *(uint8_t*)0x7fff001fefa5 = t640;
    *(uint8_t*)0x7fff001fefa4 = t641;
    *(uint8_t*)0x7fff001fefa3 = t642;
    *(uint8_t*)0x7fff001fefa2 = t643;
    *(uint8_t*)0x7fff001fefa1 = t644;
    *(uint64_t*)0x7fff001fefa0 = v8670;

    // 0x14162802d: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t645;
    *(uint8_t*)0x7fff001fefb6 = t646;
    *(uint8_t*)0x7fff001fefb5 = t647;
    *(uint8_t*)0x7fff001fefb4 = t648;
    *(uint8_t*)0x7fff001fefb3 = t649;
    *(uint8_t*)0x7fff001fefb2 = t650;
    *(uint8_t*)0x7fff001fefb1 = t651;
    *(uint64_t*)0x7fff001fefb0 = v8795;

    // 0x141628084: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t652;
    *(uint8_t*)0x7fff001fefde = t653;
    *(uint8_t*)0x7fff001fefdd = t654;
    *(uint8_t*)0x7fff001fefdc = t655;
    *(uint8_t*)0x7fff001fefdb = t656;
    *(uint8_t*)0x7fff001fefda = t657;
    *(uint8_t*)0x7fff001fefd9 = t658;
    *(uint64_t*)0x7fff001fefd8 = v8870;

    // 0x1403ca8a2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca8a7;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t659;

    // 0x1403ca8af: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca8b3;

    // 0xc776ea9533c5c34f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t660;
    *(uint8_t*)0xc776ea9533c5c34f = t660;

    // 0xc776ea9533c5c351: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t661;
    *(uint8_t*)0xc776ea9533c5c34f = t661;

    // 0xc776ea9533c5c353: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t662;
    *(uint8_t*)0xc776ea9533c5c34f = t662;

    // 0xc776ea9533c5c355: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t663;
    *(uint8_t*)0xc776ea9533c5c34f = t663;

    // 0xc776ea9533c5c357: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t664;
    *(uint8_t*)0xc776ea9533c5c34f = t664;

    // 0xc776ea9533c5c359: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t665;
    *(uint8_t*)0xc776ea9533c5c34f = t665;

    // 0xc776ea9533c5c35b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t666;
    *(uint8_t*)0xc776ea9533c5c34f = t666;

    // 0xc776ea9533c5c35d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t667;
    *(uint8_t*)0xc776ea9533c5c34f = t667;

    // 0xc776ea9533c5c35f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t668;
    *(uint8_t*)0xc776ea9533c5c34f = t668;

    // 0xc776ea9533c5c361: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t669;
    *(uint8_t*)0xc776ea9533c5c34f = t669;

    // 0xc776ea9533c5c363: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t670;
    *(uint8_t*)0xc776ea9533c5c34f = t670;

    // 0xc776ea9533c5c365: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t671;
    *(uint8_t*)0xc776ea9533c5c34f = t671;

    // 0xc776ea9533c5c367: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t672;
    *(uint8_t*)0xc776ea9533c5c34f = t672;

    // 0xc776ea9533c5c369: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t673;
    *(uint8_t*)0xc776ea9533c5c34f = t673;

    // 0xc776ea9533c5c36b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t674;
    *(uint8_t*)0xc776ea9533c5c34f = t674;

    // 0xc776ea9533c5c36d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t675;
    *(uint8_t*)0xc776ea9533c5c34f = t675;

    // 0xc776ea9533c5c36f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t676;
    *(uint8_t*)0xc776ea9533c5c34f = t676;

    // 0xc776ea9533c5c371: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t677;
    *(uint8_t*)0xc776ea9533c5c34f = t677;

    // 0xc776ea9533c5c373: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t678;
    *(uint8_t*)0xc776ea9533c5c34f = t678;

    // 0xc776ea9533c5c375: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t679;
    *(uint8_t*)0xc776ea9533c5c34f = t679;

    // 0xc776ea9533c5c377: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t680;
    *(uint8_t*)0xc776ea9533c5c34f = t680;

    // 0xc776ea9533c5c379: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t681;
    *(uint8_t*)0xc776ea9533c5c34f = t681;

    // 0xc776ea9533c5c37b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t682;
    *(uint8_t*)0xc776ea9533c5c34f = t682;

    // 0xc776ea9533c5c37d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t683;
    *(uint8_t*)0xc776ea9533c5c34f = t683;

    // 0xc776ea9533c5c37f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t684;
    *(uint8_t*)0xc776ea9533c5c34f = t684;

    // 0xc776ea9533c5c381: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t685;
    *(uint8_t*)0xc776ea9533c5c34f = t685;

    // 0xc776ea9533c5c383: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t686;
    *(uint8_t*)0xc776ea9533c5c34f = t686;

    // 0xc776ea9533c5c385: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t687;
    *(uint8_t*)0xc776ea9533c5c34f = t687;

    // 0xc776ea9533c5c387: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t688;
    *(uint8_t*)0xc776ea9533c5c34f = t688;

    // 0xc776ea9533c5c389: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t689;
    *(uint8_t*)0xc776ea9533c5c34f = t689;

    // 0xc776ea9533c5c38b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t690;
    *(uint8_t*)0xc776ea9533c5c34f = t690;

    // 0xc776ea9533c5c38d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t691;
    *(uint8_t*)0xc776ea9533c5c34f = t691;

    // 0xc776ea9533c5c38f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t692;
    *(uint8_t*)0xc776ea9533c5c34f = t692;

    // 0xc776ea9533c5c391: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t693;
    *(uint8_t*)0xc776ea9533c5c34f = t693;

    // 0xc776ea9533c5c393: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t694;
    *(uint8_t*)0xc776ea9533c5c34f = t694;

    // 0xc776ea9533c5c395: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t695;
    *(uint8_t*)0xc776ea9533c5c34f = t695;

    // 0xc776ea9533c5c397: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t696;
    *(uint8_t*)0xc776ea9533c5c34f = t696;

    // 0xc776ea9533c5c399: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t697;
    *(uint8_t*)0xc776ea9533c5c34f = t697;

    // 0xc776ea9533c5c39b: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t698;
    *(uint8_t*)0xc776ea9533c5c34f = t698;

    // 0xc776ea9533c5c39d: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t699;
    *(uint8_t*)0xc776ea9533c5c34f = t699;

    // 0xc776ea9533c5c39f: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t700;
    *(uint8_t*)0xc776ea9533c5c34f = t700;

    // 0xc776ea9533c5c3a1: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t701;
    *(uint8_t*)0xc776ea9533c5c34f = t701;

    // 0xc776ea9533c5c3a3: add byte ptr [rax], al
    *(uint8_t*)0xc776ea9533c5c34f = t702;
    *(uint8_t*)0xc776ea9533c5c34f = t702;
```
