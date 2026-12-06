# Devirtualized pseudocode — chain driver_1403fb5ad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fb5ad` |
| seed | `0x5d2203772d0e8956` |
| insns_emulated | `3950` |
| expected_insns | `1300` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x76f44b1bc104e994` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1231 |
| raw mem_writes | 6621 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1511 |
| constant-only writes after fold  | 1511 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 852 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x187bf93ce5080596
   rcx = 0x52599dc69b9824a3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x76f44b1bc104e996
```

## CSE common sub-expressions

```
    t1 = (v5686 ^ v5684)
    t2 = (v5688 * v5684)
    t3 = (v5699 >> 0x3c)
    t4 = (v5708 >> 0x20)
    t5 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
    t6 = (v5726 ^ v5724)
    t7 = (v5728 * v5724)
    t8 = (v5739 >> 0x3c)
    t9 = (v5748 >> 0x20)
   t10 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t11 = (v5717 ^ v5695)
   t12 = (v5764 * v5684)
   t13 = (v5757 ^ v5735)
   t14 = (v5775 * v5724)
   t15 = (v5771 ^ v5782)
   t16 = concat(0x0, ((v5910 == 1) ? 0x1 : 0x0))
   t17 = (v5924 ^ v5922)
   t18 = (v5926 * v5922)
   t19 = (v5937 >> 0x3c)
   t20 = (v5946 >> 0x20)
   t21 = (v5948 >> (zext<64>(extract<7:0>(v5939)) & 0x3f))
   t22 = (v5955 ^ v5933)
   t23 = (v5962 * v5922)
   t24 = (v5969 ^ v5782)
   t25 = concat(0x9da9689b2ea2ee, ((v5988 == 1) ? 0x1 : 0x0))
   t26 = (v6002 ^ v6000)
   t27 = (v6004 * v6000)
   t28 = (v6015 >> 0x3c)
   t29 = (v6024 >> 0x20)
   t30 = (v6026 >> (zext<64>(extract<7:0>(v6017)) & 0x3f))
   t31 = (v6033 ^ v6011)
   t32 = (v6040 * v6000)
   t33 = (v6047 ^ v5782)
   t34 = zext<?>(v6058)
   t35 = concat(extract<63:8>(v6059), (((v5988 == 1) ? 0x1 : 0x0) & ((v5910 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, ((v6083 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v6087)
   t38 = (v6103 ^ v6101)
   t39 = (v6105 * v6101)
   t40 = (v6116 >> 0x3c)
   t41 = (v6125 >> 0x20)
   t42 = (v6127 >> (zext<64>(extract<7:0>(v6118)) & 0x3f))
   t43 = (v6143 ^ v6141)
   t44 = (v6147 * v6141)
   t45 = (v6158 >> 0x3c)
   t46 = (v6167 >> 0x20)
   t47 = (v6169 >> (zext<64>(extract<7:0>(v6160)) & 0x3f))
   t48 = (v6134 ^ v6112)
   t49 = (v6183 * v6101)
   t50 = (v6176 ^ v6154)
   t51 = (v6194 * v6141)
   t52 = zext<?>(v6206)
   t53 = zext<?>(v6211)
   t54 = (v6190 ^ v6201)
   t55 = concat(extract<63:8>(v6219), ((v6234 == 1) ? 0x1 : 0x0))
   t56 = (v6255 ^ v6242)
   t57 = (v6257 * v6242)
   t58 = (v6268 >> 0x3c)
   t59 = (v6277 >> 0x20)
   t60 = (v6279 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
   t61 = (v6286 ^ v6264)
   t62 = (v6293 * v6242)
   t63 = (v6300 ^ v6201)
   t64 = concat(0xe4cb751d28b45c, ((v6319 == 1) ? 0x1 : 0x0))
   t65 = (v6329 ^ v6327)
   t66 = (v6331 * v6327)
   t67 = (v6342 >> 0x3c)
   t68 = (v6351 >> 0x20)
   t69 = (v6353 >> (zext<64>(extract<7:0>(v6344)) & 0x3f))
   t70 = (v6360 ^ v6338)
   t71 = (v6367 * v6327)
   t72 = (v6374 ^ v6201)
   t73 = concat(0xe4cb751d28b45c, (((v6319 == 1) ? 0x1 : 0x0) & ((v6234 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, ((v6407 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v6416)
   t76 = zext<?>(v6426)
   t77 = zext<?>(v6434)
   t78 = (v6444 ^ v6442)
   t79 = (v6446 * v6442)
   t80 = (v6457 >> 0x3c)
   t81 = (v6466 >> 0x20)
   t82 = (v6468 >> (zext<64>(extract<7:0>(v6459)) & 0x3f))
   t83 = (v6475 ^ v6453)
   t84 = (v6491 ^ v6489)
   t85 = (v6493 * v6489)
   t86 = (v6504 >> 0x3c)
   t87 = (v6513 >> 0x20)
   t88 = (v6515 >> (zext<64>(extract<7:0>(v6506)) & 0x3f))
   t89 = (v6482 * v6442)
   t90 = (v6522 ^ v6500)
   t91 = (v6533 * v6489)
   t92 = (v6529 ^ v6540)
   t93 = (v6551 ^ v6544)
   t94 = concat(0x0, ((v6565 == 1) ? 0x1 : 0x0))
   t95 = (v6578 ^ v6576)
   t96 = (v6591 * v6576)
   t97 = (v6602 >> 0x3c)
   t98 = (v6611 >> 0x20)
   t99 = (v6613 >> (zext<64>(extract<7:0>(v6604)) & 0x3f))
  t100 = (v6620 ^ v6598)
  t101 = (v6627 * v6576)
  t102 = (v6634 ^ v6540)
  t103 = (v6645 ^ v6638)
  t104 = (v6647 | v6560)
  t105 = (v5585 ^ v6665)
  t106 = (v6667 * v6665)
  t107 = (v6678 >> 0x3c)
  t108 = (v6687 >> 0x20)
  t109 = (v6689 >> (zext<64>(extract<7:0>(v6680)) & 0x3f))
  t110 = (v6696 ^ v6674)
  t111 = (v6703 * v6665)
  t112 = (v6710 ^ v6540)
  t113 = (v6721 ^ v6714)
  t114 = (v6723 | v6658)
  t115 = concat(extract<63:8>(v6540), ((v6739 == 0) ? 0x1 : 0x0))
  t116 = concat(extract<63:8>(v6540), (((v6739 == 0) ? 0x1 : 0x0) & v2903))
  t117 = zext<?>(v6793)
  t118 = zext<?>(v6796)
  t119 = (v6891 * v6804)
  t120 = (v6881 - v6899)
  t121 = (v6937 + v6929)
  t122 = zext<?>(v7169)
  t123 = concat(extract<63:8>(v6804), ((v5988 == 1) ? 0x1 : 0x0))
  t124 = concat(extract<63:8>(v6804), (((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)))
  t125 = concat(extract<63:8>(v6804), ((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)))
  t126 = concat(extract<63:8>(v6207), (v6205 & ((v6083 == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, (((v6407 == 1) ? 0x1 : 0x0) & v6423))
  t128 = concat(extract<63:8>(v6207), ((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)))
  t129 = concat(extract<63:8>(v6804), (((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)) & (((v6407 == 1) ? 0x1 : 0x0) & v6423)))
  t130 = zext<?>(v7243)
  t131 = zext<?>(v7253)
  t132 = concat(extract<63:8>(v7254), (((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)) - (((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)) & (((v6407 == 1) ? 0x1 : 0x0) & v6423))))
  t133 = (v7312 - v6899)
  t134 = (v7320 - v6960)
  t135 = (v7336 + v7328)
  t136 = (v7362 + v6899)
  t137 = (v6929 - v6960)
  t138 = (v7370 + v6960)
  t139 = (v7423 + v7415)
  t140 = (v7407 + v7444)
  t141 = concat(0x26cac4313ab42e, (((~(v7534) & ~(v7538)) == 1) ? 0x1 : 0x0))
  t142 = concat(0x26cac4313ab42e, ((((~(v7534) & ~(v7538)) == 1) ? 0x1 : 0x0) - zext<?>(v7544)))
  t143 = concat(0x26cac4313ab42e, (((((~(v7534) & ~(v7538)) == 1) ? 0x1 : 0x0) - zext<?>(v7544)) << 0x5))
  t144 = concat(extract<63:8>(v7254), ((((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)) - (((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)) & (((v6407 == 1) ? 0x1 : 0x0) & v6423))) & 0x1f))
  t145 = concat(extract<63:8>(v7254), (((((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)) - (((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)) & (((v6407 == 1) ? 0x1 : 0x0) & v6423))) & 0x1f) | (((((~(v7534) & ~(v7538)) == 1) ? 0x1 : 0x0) - zext<?>(v7544)) << 0x5)))
  t146 = (v7680 - v7477)
  t147 = (v7748 | v7755)
  t148 = (v7682 * v7757)
  t149 = (v7775 + v7477)
  t150 = (v7477 & v7798)
  t151 = zext<?>(v7808)
  t152 = (v7809 | v7800)
  t153 = (v7831 ^ v3112)
  t154 = (v7846 * v7811)
  t155 = (v7866 - v7862)
  t156 = (v7874 - v7862)
  t157 = (v7481 - v7900)
  t158 = (v7884 * v7755)
  t159 = (v7882 + v7916)
  t160 = (v7892 - v7916)
  t161 = (v7908 - v7916)
  t162 = (v7922 + v7948)
  t163 = (v7938 - v7948)
  t164 = (v8037 - v8039)
  t165 = (v8085 | v7920)
  t166 = (v8041 * v8092)
  t167 = (v8101 + v8039)
  t168 = (v8137 - v8139)
  t169 = (v8141 * v7757)
  t170 = (v8149 + v8139)
  t171 = (v8213 * v8099)
  t172 = (v8221 + v8191)
  t173 = (v8197 + v8227)
  t174 = -(v8227)
  t175 = (v8258 + v8235)
  t176 = (v8384 * v8092)
  t177 = zext<?>(v8426)
  t178 = (v8427 | v8419)
  t179 = (v8436 * v8429)
  t180 = (v8442 * v8429)
  t181 = concat(extract<63:8>(v8429), ((v6407 == 0) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v8429), (((v6407 == 0) ? 0x1 : 0x0) | ((v6319 == 0) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v8139), ((v6234 == 0) ? 0x1 : 0x0))
  t184 = concat(extract<63:8>(v8429), ((((v6407 == 0) ? 0x1 : 0x0) | ((v6319 == 0) ? 0x1 : 0x0)) | ((v6234 == 0) ? 0x1 : 0x0)))
  t185 = concat(0x0, ((v5988 == 0) ? 0x1 : 0x0))
  t186 = concat(0x0, ((v6083 == 0) ? 0x1 : 0x0))
  t187 = concat(0x0, (((v5988 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)))
  t188 = concat(0x0, ((v5910 == 0) ? 0x1 : 0x0))
  t189 = concat(0x0, ((((v5988 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5910 == 0) ? 0x1 : 0x0)))
  t190 = zext<?>(v8495)
  t191 = zext<?>(v8499)
  t192 = zext<?>(v8502)
  t193 = concat(0xad488603b8e028, ((v6728 == 1) ? 0x1 : 0x0))
  t194 = concat(0xad488603b8e028, (((v6728 == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0)))
  t195 = zext<?>(v8520)
  t196 = zext<?>(v8525)
  t197 = zext<?>(v8528)
  t198 = (v8529 | v7730)
  t199 = (v8536 | v8503)
  t200 = (v8543 * v8448)
  t201 = (v8550 + v8438)
  t202 = (v8573 - v8575)
  t203 = (v8577 * v7757)
  t204 = (v8585 + v8575)
  t205 = (v8076 | v8225)
  t206 = (v8620 * v8612)
  t207 = concat(extract<63:8>(v8526), (((v6565 == 1) ? 0x1 : 0x0) & v8519))
  t208 = zext<?>(v8769)
  t209 = concat(extract<63:8>(v8139), (((v6234 == 0) ? 0x1 : 0x0) | ((v6407 == 0) ? 0x1 : 0x0)))
  t210 = concat(extract<63:8>(v8139), ((((v6234 == 0) ? 0x1 : 0x0) | ((v6407 == 0) ? 0x1 : 0x0)) | ((v6319 == 0) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((v5910 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((v5910 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5988 == 0) ? 0x1 : 0x0)))
  t213 = concat(0x0, (((((v5910 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5988 == 0) ? 0x1 : 0x0)) & ((((v6234 == 0) ? 0x1 : 0x0) | ((v6407 == 0) ? 0x1 : 0x0)) | ((v6319 == 0) ? 0x1 : 0x0))))
  t214 = concat(0x0, ((((((v5910 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5988 == 0) ? 0x1 : 0x0)) & ((((v6234 == 0) ? 0x1 : 0x0) | ((v6407 == 0) ? 0x1 : 0x0)) | ((v6319 == 0) ? 0x1 : 0x0))) | (((v6565 == 1) ? 0x1 : 0x0) & v8519)))
  t215 = concat(0x0, (((((((v5910 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5988 == 0) ? 0x1 : 0x0)) & ((((v6234 == 0) ? 0x1 : 0x0) | ((v6407 == 0) ? 0x1 : 0x0)) | ((v6319 == 0) ? 0x1 : 0x0))) | (((v6565 == 1) ? 0x1 : 0x0) & v8519)) & 0xe))
  t216 = zext<?>(v8822)
  t217 = (v8823 | v8737)
  t218 = (v8825 * v8674)
  t219 = extract<127:64>((zext<?>(v8825) * 0x86e801fcc8c0575a))
  t220 = (v8836 + v4843)
  t221 = ((v8841 + v4862) + zext<?>(v8850))
  t222 = (v8895 - v8897)
  t223 = (v8913 | v8920)
  t224 = (v8922 * v8899)
  t225 = (v8888 - v8897)
  t226 = (v8933 - v8929)
  t227 = (v8949 + v8941)
  t228 = (v8929 + v8897)
  t229 = (v8899 - v8929)
  t230 = (v8959 + v8971)
  t231 = (v8983 - v8971)
  t232 = (v9068 * v8920)
  t233 = (v9076 - v9092)
  t234 = (v9084 + v9092)
  t235 = (v9114 + v9106)
  t236 = (v9191 * v9096)
  t237 = (v9181 - v9199)
  t238 = (v9211 + v9203)
  t239 = (v9203 - v9221)
  t240 = (v9233 + v9225)
  t241 = (v9247 + v9255)
  t242 = (v9365 + v9199)
  t243 = (v9373 + v9221)
  t244 = (v9397 + v7458)
  t245 = (v9413 + v9405)
  t246 = zext<?>(v9505)
  t247 = (v9580 * v9578)
  t248 = (v9586 >> 0x20)
  t249 = (v9595 >> 0x3c)
  t250 = (v9588 >> (zext<64>(extract<7:0>(v9597)) & 0x3f))
  t251 = (v9604 ^ v9582)
  t252 = (v9611 * v9578)
  t253 = (v9618 ^ v9576)
  t254 = (v9629 * v9622)
  t255 = (v9635 ^ v9576)
  t256 = (v9637 ^ v9631)
  t257 = (v9651 * v9622)
  t258 = (v9657 ^ v9653)
  t259 = (v9666 * v9622)
  t260 = (v9672 - v9668)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v2805)
  t346 = extract<55:48>(v2805)
  t347 = extract<47:40>(v2805)
  t348 = extract<39:32>(v2805)
  t349 = extract<31:24>(v2805)
  t350 = extract<23:16>(v2805)
  t351 = extract<15:8>(v2805)
  t352 = extract<63:56>(v2818)
  t353 = extract<55:48>(v2818)
  t354 = extract<47:40>(v2818)
  t355 = extract<39:32>(v2818)
  t356 = extract<31:24>(v2818)
  t357 = extract<23:16>(v2818)
  t358 = extract<15:8>(v2818)
  t359 = extract<63:56>(v2995)
  t360 = extract<55:48>(v2995)
  t361 = extract<47:40>(v2995)
  t362 = extract<39:32>(v2995)
  t363 = extract<31:24>(v2995)
  t364 = extract<23:16>(v2995)
  t365 = extract<15:8>(v2995)
  t366 = extract<63:56>(v3008)
  t367 = extract<55:48>(v3008)
  t368 = extract<47:40>(v3008)
  t369 = extract<39:32>(v3008)
  t370 = extract<31:24>(v3008)
  t371 = extract<23:16>(v3008)
  t372 = extract<15:8>(v3008)
  t373 = extract<63:56>(v3034)
  t374 = extract<55:48>(v3034)
  t375 = extract<47:40>(v3034)
  t376 = extract<39:32>(v3034)
  t377 = extract<31:24>(v3034)
  t378 = extract<23:16>(v3034)
  t379 = extract<15:8>(v3034)
  t380 = extract<63:56>(v3060)
  t381 = extract<55:48>(v3060)
  t382 = extract<47:40>(v3060)
  t383 = extract<39:32>(v3060)
  t384 = extract<31:24>(v3060)
  t385 = extract<23:16>(v3060)
  t386 = extract<15:8>(v3060)
  t387 = extract<63:56>(v3073)
  t388 = extract<55:48>(v3073)
  t389 = extract<47:40>(v3073)
  t390 = extract<39:32>(v3073)
  t391 = extract<31:24>(v3073)
  t392 = extract<23:16>(v3073)
  t393 = extract<15:8>(v3073)
  t394 = extract<63:56>(v3086)
  t395 = extract<55:48>(v3086)
  t396 = extract<47:40>(v3086)
  t397 = extract<39:32>(v3086)
  t398 = extract<31:24>(v3086)
  t399 = extract<23:16>(v3086)
  t400 = extract<15:8>(v3086)
  t401 = extract<63:56>(v3099)
  t402 = extract<55:48>(v3099)
  t403 = extract<47:40>(v3099)
  t404 = extract<39:32>(v3099)
  t405 = extract<31:24>(v3099)
  t406 = extract<23:16>(v3099)
  t407 = extract<15:8>(v3099)
  t408 = extract<63:56>(v3112)
  t409 = extract<55:48>(v3112)
  t410 = extract<47:40>(v3112)
  t411 = extract<39:32>(v3112)
  t412 = extract<31:24>(v3112)
  t413 = extract<23:16>(v3112)
  t414 = extract<15:8>(v3112)
  t415 = extract<63:56>(v3151)
  t416 = extract<55:48>(v3151)
  t417 = extract<47:40>(v3151)
  t418 = extract<39:32>(v3151)
  t419 = extract<31:24>(v3151)
  t420 = extract<23:16>(v3151)
  t421 = extract<15:8>(v3151)
  t422 = extract<63:56>(v3816)
  t423 = extract<55:48>(v3816)
  t424 = extract<47:40>(v3816)
  t425 = extract<39:32>(v3816)
  t426 = extract<31:24>(v3816)
  t427 = extract<23:16>(v3816)
  t428 = extract<15:8>(v3816)
  t429 = extract<63:56>(v3880)
  t430 = extract<55:48>(v3880)
  t431 = extract<47:40>(v3880)
  t432 = extract<39:32>(v3880)
  t433 = extract<31:24>(v3880)
  t434 = extract<23:16>(v3880)
  t435 = extract<15:8>(v3880)
  t436 = extract<63:56>(v3944)
  t437 = extract<55:48>(v3944)
  t438 = extract<47:40>(v3944)
  t439 = extract<39:32>(v3944)
  t440 = extract<31:24>(v3944)
  t441 = extract<23:16>(v3944)
  t442 = extract<15:8>(v3944)
  t443 = extract<63:56>(v4074)
  t444 = extract<55:48>(v4074)
  t445 = extract<47:40>(v4074)
  t446 = extract<39:32>(v4074)
  t447 = extract<31:24>(v4074)
  t448 = extract<23:16>(v4074)
  t449 = extract<15:8>(v4074)
  t450 = extract<63:56>(v4138)
  t451 = extract<55:48>(v4138)
  t452 = extract<47:40>(v4138)
  t453 = extract<39:32>(v4138)
  t454 = extract<31:24>(v4138)
  t455 = extract<23:16>(v4138)
  t456 = extract<15:8>(v4138)
  t457 = extract<63:56>(v4202)
  t458 = extract<55:48>(v4202)
  t459 = extract<47:40>(v4202)
  t460 = extract<39:32>(v4202)
  t461 = extract<31:24>(v4202)
  t462 = extract<23:16>(v4202)
  t463 = extract<15:8>(v4202)
  t464 = extract<63:56>(v4266)
  t465 = extract<55:48>(v4266)
  t466 = extract<47:40>(v4266)
  t467 = extract<39:32>(v4266)
  t468 = extract<31:24>(v4266)
  t469 = extract<23:16>(v4266)
  t470 = extract<15:8>(v4266)
  t471 = (v5895 - v5902)
  t472 = ((v5910 == 0) ? 0x1 : 0x0)
  t473 = ((v5910 == 1) ? 0x1 : 0x0)
  t474 = (v5973 - v5980)
  t475 = ((v5988 == 1) ? 0x1 : 0x0)
  t476 = extract<31:0>(v5994)
  t477 = (v6051 - v6068)
  t478 = extract<31:0>(v6085)
  t479 = ((v6083 == 1) ? 0x1 : 0x0)
  t480 = ((v6083 == 0) ? 0x1 : 0x0)
  t481 = (((v5988 == 1) ? 0x1 : 0x0) & ((v5910 == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v6205)
  t483 = (v6206 & v6087)
  t484 = (v6219 - v6226)
  t485 = ((v6234 == 0) ? 0x1 : 0x0)
  t486 = extract<63:56>(v6145)
  t487 = extract<55:48>(v6145)
  t488 = extract<47:40>(v6145)
  t489 = extract<39:32>(v6145)
  t490 = extract<31:24>(v6145)
  t491 = extract<23:16>(v6145)
  t492 = extract<15:8>(v6145)
  t493 = (v6304 - v6311)
  t494 = ((v6319 == 0) ? 0x1 : 0x0)
  t495 = (v6378 - v6392)
  t496 = ((v6407 == 0) ? 0x1 : 0x0)
  t497 = (((v6319 == 1) ? 0x1 : 0x0) & ((v6234 == 1) ? 0x1 : 0x0))
  t498 = zext<?>(v6415)
  t499 = extract<31:24>(v6416)
  t500 = extract<23:16>(v6416)
  t501 = extract<15:8>(v6416)
  t502 = (v6416 & extract<31:0>(v6409))
  t503 = (v6426 | v6211)
  t504 = ((v6565 == 1) ? 0x1 : 0x0)
  t505 = extract<31:0>(v6567)
  t506 = extract<63:56>(v5585)
  t507 = extract<55:48>(v5585)
  t508 = extract<47:40>(v5585)
  t509 = extract<39:32>(v5585)
  t510 = extract<31:24>(v5585)
  t511 = extract<23:16>(v5585)
  t512 = extract<15:8>(v5585)
  t513 = ((v6652 == 1) ? 0x1 : 0x0)
  t514 = (((v6739 == 0) ? 0x1 : 0x0) & v2903)
  t515 = zext<?>(v6792)
  t516 = (v6793 & v6434)
  t517 = extract<63:56>(v6797)
  t518 = extract<55:48>(v6797)
  t519 = extract<47:40>(v6797)
  t520 = extract<39:32>(v6797)
  t521 = extract<31:24>(v6796)
  t522 = extract<23:16>(v6796)
  t523 = extract<15:8>(v6796)
  t524 = extract<31:0>(v7221)
  t525 = (((v6407 == 1) ? 0x1 : 0x0) & v6423)
  t526 = extract<31:0>(v7228)
  t527 = extract<63:56>(v7458)
  t528 = extract<55:48>(v7458)
  t529 = extract<47:40>(v7458)
  t530 = extract<39:32>(v7458)
  t531 = extract<31:24>(v7458)
  t532 = extract<23:16>(v7458)
  t533 = extract<15:8>(v7458)
  t534 = ((((v6407 == 1) ? 0x1 : 0x0) & v6423) - ((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)))
  t535 = (((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)) - (((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)) - (((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)) & (((v6407 == 1) ? 0x1 : 0x0) & v6423))))
  t536 = extract<63:56>(v7757)
  t537 = extract<55:48>(v7757)
  t538 = extract<47:40>(v7757)
  t539 = extract<39:32>(v7757)
  t540 = extract<31:24>(v7757)
  t541 = extract<23:16>(v7757)
  t542 = extract<15:8>(v7757)
  t543 = extract<63:56>(v7779)
  t544 = extract<55:48>(v7779)
  t545 = extract<47:40>(v7779)
  t546 = extract<39:32>(v7779)
  t547 = extract<31:24>(v7779)
  t548 = extract<23:16>(v7779)
  t549 = extract<15:8>(v7779)
  t550 = (((((v6205 & ((v6083 == 1) ? 0x1 : 0x0)) + (((v6407 == 1) ? 0x1 : 0x0) & v6423)) - (((((v5988 == 1) ? 0x1 : 0x0) & ((v6083 == 1) ? 0x1 : 0x0)) & ((v5910 == 1) ? 0x1 : 0x0)) & (((v6407 == 1) ? 0x1 : 0x0) & v6423))) & 0x1f) | (((((~(v7534) & ~(v7538)) == 1) ? 0x1 : 0x0) - zext<?>(v7544)) << 0x5))
  t551 = zext<?>(v7807)
  t552 = extract<63:56>(v8013)
  t553 = extract<55:48>(v8013)
  t554 = extract<47:40>(v8013)
  t555 = extract<39:32>(v8013)
  t556 = extract<31:24>(v8013)
  t557 = extract<23:16>(v8013)
  t558 = extract<15:8>(v8013)
  t559 = extract<63:56>(v8003)
  t560 = extract<55:48>(v8003)
  t561 = extract<47:40>(v8003)
  t562 = extract<39:32>(v8003)
  t563 = extract<31:24>(v8003)
  t564 = extract<23:16>(v8003)
  t565 = extract<15:8>(v8003)
  t566 = extract<63:56>(v8105)
  t567 = extract<55:48>(v8105)
  t568 = extract<47:40>(v8105)
  t569 = extract<39:32>(v8105)
  t570 = extract<31:24>(v8105)
  t571 = extract<23:16>(v8105)
  t572 = extract<15:8>(v8105)
  t573 = extract<63:56>(v8124)
  t574 = extract<55:48>(v8124)
  t575 = extract<47:40>(v8124)
  t576 = extract<39:32>(v8124)
  t577 = extract<31:24>(v8124)
  t578 = extract<23:16>(v8124)
  t579 = extract<15:8>(v8124)
  t580 = extract<63:56>(v8153)
  t581 = extract<55:48>(v8153)
  t582 = extract<47:40>(v8153)
  t583 = extract<39:32>(v8153)
  t584 = extract<31:24>(v8153)
  t585 = extract<23:16>(v8153)
  t586 = extract<15:8>(v8153)
  t587 = extract<63:56>(v8262)
  t588 = extract<55:48>(v8262)
  t589 = extract<47:40>(v8262)
  t590 = extract<39:32>(v8262)
  t591 = extract<31:24>(v8262)
  t592 = extract<23:16>(v8262)
  t593 = extract<15:8>(v8262)
  t594 = extract<63:56>(v8396)
  t595 = extract<55:48>(v8396)
  t596 = extract<47:40>(v8396)
  t597 = extract<39:32>(v8396)
  t598 = extract<31:24>(v8396)
  t599 = extract<23:16>(v8396)
  t600 = extract<15:8>(v8396)
  t601 = zext<?>(v7250)
  t602 = ((((v6407 == 0) ? 0x1 : 0x0) | ((v6319 == 0) ? 0x1 : 0x0)) | ((v6234 == 0) ? 0x1 : 0x0))
  t603 = zext<?>(v8494)
  t604 = ((((v5988 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5910 == 0) ? 0x1 : 0x0))
  t605 = zext<?>(v8498)
  t606 = (v8499 & v8495)
  t607 = (((v6728 == 1) ? 0x1 : 0x0) & ((v6652 == 1) ? 0x1 : 0x0))
  t608 = zext<?>(v8519)
  t609 = (v8520 & v8525)
  t610 = extract<63:56>(v8554)
  t611 = extract<55:48>(v8554)
  t612 = extract<47:40>(v8554)
  t613 = extract<39:32>(v8554)
  t614 = extract<31:24>(v8554)
  t615 = extract<23:16>(v8554)
  t616 = extract<15:8>(v8554)
  t617 = extract<63:56>(v8589)
  t618 = extract<55:48>(v8589)
  t619 = extract<47:40>(v8589)
  t620 = extract<39:32>(v8589)
  t621 = extract<31:24>(v8589)
  t622 = extract<23:16>(v8589)
  t623 = extract<15:8>(v8589)
  t624 = extract<63:56>(v8631)
  t625 = extract<55:48>(v8631)
  t626 = extract<47:40>(v8631)
  t627 = extract<39:32>(v8631)
  t628 = extract<31:24>(v8631)
  t629 = extract<23:16>(v8631)
  t630 = extract<15:8>(v8631)
  t631 = extract<31:0>(v8762)
  t632 = (((((((v5910 == 0) ? 0x1 : 0x0) | ((v6083 == 0) ? 0x1 : 0x0)) | ((v5988 == 0) ? 0x1 : 0x0)) & ((((v6234 == 0) ? 0x1 : 0x0) | ((v6407 == 0) ? 0x1 : 0x0)) | ((v6319 == 0) ? 0x1 : 0x0))) | (((v6565 == 1) ? 0x1 : 0x0) & v8519)) & 0xe)
  t633 = zext<?>(v8821)
  t634 = extract<63:56>(v8848)
  t635 = extract<55:48>(v8848)
  t636 = extract<47:40>(v8848)
  t637 = extract<39:32>(v8848)
  t638 = extract<31:24>(v8848)
  t639 = extract<23:16>(v8848)
  t640 = extract<15:8>(v8848)
  t641 = extract<63:56>(v8856)
  t642 = extract<55:48>(v8856)
  t643 = extract<47:40>(v8856)
  t644 = extract<39:32>(v8856)
  t645 = extract<31:24>(v8856)
  t646 = extract<23:16>(v8856)
  t647 = extract<15:8>(v8856)
  t648 = extract<63:56>(v8997)
  t649 = extract<55:48>(v8997)
  t650 = extract<47:40>(v8997)
  t651 = extract<39:32>(v8997)
  t652 = extract<31:24>(v8997)
  t653 = extract<23:16>(v8997)
  t654 = extract<15:8>(v8997)
  t655 = extract<63:56>(v9130)
  t656 = extract<55:48>(v9130)
  t657 = extract<47:40>(v9130)
  t658 = extract<39:32>(v9130)
  t659 = extract<31:24>(v9130)
  t660 = extract<23:16>(v9130)
  t661 = extract<15:8>(v9130)
  t662 = concat(v8876, v8877, v8878, v8879, v8880, v8881, v8882, v8883, v8865, v8866, v8867, v8868, v8869, v8870, v8871, v8872)
  t663 = extract<63:56>(v9471)
  t664 = extract<55:48>(v9471)
  t665 = extract<47:40>(v9471)
  t666 = extract<39:32>(v9471)
  t667 = extract<31:24>(v9471)
  t668 = extract<23:16>(v9471)
  t669 = extract<15:8>(v9471)
  t670 = extract<63:56>(v9503)
  t671 = extract<55:48>(v9503)
  t672 = extract<47:40>(v9503)
  t673 = extract<39:32>(v9503)
  t674 = extract<31:24>(v9503)
  t675 = extract<23:16>(v9503)
  t676 = extract<15:8>(v9503)
  t677 = extract<63:56>(v9501)
  t678 = extract<55:48>(v9501)
  t679 = extract<47:40>(v9501)
  t680 = extract<39:32>(v9501)
  t681 = extract<31:24>(v9501)
  t682 = extract<23:16>(v9501)
  t683 = extract<15:8>(v9501)
  t684 = extract<7:0>(v9668)
  t685 = (0x2 * extract<7:0>(v9668))
  t686 = (0x3 * extract<7:0>(v9668))
  t687 = (0x4 * extract<7:0>(v9668))
  t688 = (0x5 * extract<7:0>(v9668))
  t689 = (0x6 * extract<7:0>(v9668))
  t690 = (0x7 * extract<7:0>(v9668))
  t691 = (0x8 * extract<7:0>(v9668))
  t692 = (0x9 * extract<7:0>(v9668))
  t693 = (0xa * extract<7:0>(v9668))
  t694 = (0xb * extract<7:0>(v9668))
  t695 = (0xc * extract<7:0>(v9668))
  t696 = (0xd * extract<7:0>(v9668))
  t697 = (0xe * extract<7:0>(v9668))
  t698 = (0xf * extract<7:0>(v9668))
  t699 = (0x10 * extract<7:0>(v9668))
  t700 = (0x11 * extract<7:0>(v9668))
  t701 = (0x12 * extract<7:0>(v9668))
  t702 = (0x13 * extract<7:0>(v9668))
  t703 = (0x14 * extract<7:0>(v9668))
  t704 = (0x15 * extract<7:0>(v9668))
  t705 = (0x16 * extract<7:0>(v9668))
  t706 = (0x17 * extract<7:0>(v9668))
  t707 = (0x18 * extract<7:0>(v9668))
  t708 = (0x19 * extract<7:0>(v9668))
  t709 = (0x1a * extract<7:0>(v9668))
  t710 = (0x1b * extract<7:0>(v9668))
  t711 = (0x1c * extract<7:0>(v9668))
  t712 = (0x1d * extract<7:0>(v9668))
  t713 = (0x1e * extract<7:0>(v9668))
  t714 = (0x1f * extract<7:0>(v9668))
  t715 = (0x20 * extract<7:0>(v9668))
  t716 = (0x21 * extract<7:0>(v9668))
  t717 = (0x22 * extract<7:0>(v9668))
  t718 = (0x23 * extract<7:0>(v9668))
  t719 = (0x24 * extract<7:0>(v9668))
  t720 = (0x25 * extract<7:0>(v9668))
  t721 = (0x26 * extract<7:0>(v9668))
  t722 = (0x27 * extract<7:0>(v9668))
  t723 = (0x28 * extract<7:0>(v9668))
  t724 = (0x29 * extract<7:0>(v9668))
  t725 = (0x2a * extract<7:0>(v9668))
  t726 = (0x2b * extract<7:0>(v9668))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429a61ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14259a192: mov rbp, rsp
    rbp = v2770;

    // 0x14259a19c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14259a1a7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14259a1b3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14259a1bf: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14259a1c7: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14259a207: mov rdi, rdx
    rdi = v2891;

    // 0x14259a215: mov rsi, r12
    rsi = v2673;

    // 0x14259a222: mov rcx, rdx
    rcx = v2921;

    // 0x14259a225: mov r12, rdx
    r12 = v2921;

    // 0x14259a240: imul rdx, rdi
    rdx = v2943;

    // 0x14259a251: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x14259a259: mov rcx, qword ptr [rsi + 0x88]
    rcx = v2058;

    // 0x14259a267: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x14259a275: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x14259a283: mov rcx, qword ptr [rsi + 0xf0]
    rcx = v2406;

    // 0x14259a291: mov rcx, qword ptr [rsi + 0xf8]
    rcx = v2053;

    // 0x14259a29c: mov rcx, qword ptr [rsi + 0x100]
    rcx = v2055;

    // 0x14259a2aa: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2057;

    // 0x14259a2b5: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x14259a2c3: mov rcx, qword ptr [rsi + 0x158]
    rcx = v2059;

    // 0x14259a2ea: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x14259a332: mov rax, r8
    rax = v3166;

    // 0x14259a357: mov r14, r8
    r14 = v3166;

    // 0x14259a37a: mov rax, r8
    rax = v3166;

    // 0x14259a37d: xor rax, r11
    rax = v3310;

    // 0x14259a384: mov rcx, rax
    rcx = v3321;

    // 0x14259a38b: mov rsi, rax
    rsi = v3321;

    // 0x14259a3a2: mov rdx, r8
    rdx = v3166;

    // 0x14259a3a5: xor rdx, r9
    rdx = v3357;

    // 0x14259a3ac: mov rcx, rdx
    rcx = v3368;

    // 0x14259a3b3: mov rax, rdx
    rax = v3368;

    // 0x14259a3d5: mov rdi, r8
    rdi = v3166;

    // 0x14259a3d8: mov r9, r8
    r9 = v3166;

    // 0x14259a3e2: xor rdi, rdx
    rdi = v3419;

    // 0x14259a3e9: mov rcx, rdi
    rcx = v3443;

    // 0x14259a3f0: mov r8, rdi
    r8 = v3443;

    // 0x14259a42b: mov rdi, r9
    rdi = v3423;

    // 0x14259a42e: xor rdi, rdx
    rdi = v3515;

    // 0x14259a435: mov rcx, rdi
    rcx = v3526;

    // 0x14259a43c: mov r8, rdi
    r8 = v3526;

    // 0x14259a477: mov r8, qword ptr [rbp - 0x28]
    r8 = v3190;

    // 0x14259a483: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3021;

    // 0x14259a49b: sub rbx, rax
    rbx = v3648;

    // 0x14259a4a1: add r10, rax
    r10 = v3675;

    // 0x14259a4a4: mov r13, qword ptr [rbp - 0x18]
    r13 = v2891;

    // 0x14259a4a8: imul rbx, r13
    rbx = v3667;

    // 0x14259a4ce: mov r15, qword ptr [rbp - 0x40]
    r15 = v2833;

    // 0x14259a4e7: mov rsi, rdx
    rsi = v3748;

    // 0x14259a4ee: mov rcx, r12
    rcx = v2931;

    // 0x14259a501: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2861;

    // 0x14259a508: or rcx, rsi
    rcx = v3750;

    // 0x14259a50b: imul rdx, rcx
    rdx = v3775;

    // 0x14259a50f: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2831;

    // 0x14259a526: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3073;

    // 0x14259a53e: mov rdx, r12
    rdx = v2931;

    // 0x14259a551: imul rsi, rcx
    rsi = v3850;

    // 0x14259a565: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2995;

    // 0x14259a57a: mov rdx, r12
    rdx = v2931;

    // 0x14259a58d: imul rsi, rcx
    rsi = v3914;

    // 0x14259a5a1: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3060;

    // 0x14259a5b6: mov rdx, r12
    rdx = v2931;

    // 0x14259a5b9: mov rdi, r12
    rdi = v2931;

    // 0x14259a5cc: imul rsi, rcx
    rsi = v3980;

    // 0x14259a5e0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2951;

    // 0x14259a5f5: mov rdx, r12
    rdx = v2931;

    // 0x14259a608: imul rsi, rcx
    rsi = v4044;

    // 0x14259a61c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3008;

    // 0x14259a634: mov rdx, r12
    rdx = v2931;

    // 0x14259a647: imul rsi, rcx
    rsi = v4108;

    // 0x14259a65b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3112;

    // 0x14259a670: mov rdx, r12
    rdx = v2931;

    // 0x14259a683: imul rsi, rcx
    rsi = v4172;

    // 0x14259a697: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3086;

    // 0x14259a6ac: mov rdx, r12
    rdx = v2931;

    // 0x14259a6bf: imul rsi, rcx
    rsi = v4236;

    // 0x14259a6d3: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3099;

    // 0x14259a6fb: mov rbx, r14
    rbx = v3626;

    // 0x14259a706: mov r12, r8
    r12 = v4319;

    // 0x14259a709: mov rsi, r11
    rsi = v3796;

    // 0x14259a70f: sub rsi, r8
    rsi = v4327;

    // 0x14259a72c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3021;

    // 0x14259a739: imul r8, r13
    r8 = v4372;

    // 0x14259a743: sub rax, r12
    rax = v4392;

    // 0x14259a749: add r10, r12
    r10 = v4408;

    // 0x14259a74f: mov r9, qword ptr [rbp - 0x78]
    r9 = v3748;

    // 0x14259a753: imul rax, r9
    rax = v4400;

    // 0x14259a79a: sub rsi, rdx
    rsi = v4501;

    // 0x14259a7aa: imul r8, r13
    r8 = v4519;

    // 0x14259a7b4: sub rax, rdx
    rax = v4539;

    // 0x14259a7ba: add r12, rdx
    r12 = v4555;

    // 0x14259a7c0: imul rax, r9
    rax = v4547;

    // 0x14259a7d4: mov rdx, rdi
    rdx = v3968;

    // 0x14259a82c: mov r8, qword ptr [rbp - 0x58]
    r8 = v3640;

    // 0x14259a840: imul rax, rcx
    rax = v4700;

    // 0x14259a85e: mov rax, rdi
    rax = v3968;

    // 0x14259a871: imul rdx, rcx
    rdx = v4760;

    // 0x14259a882: imul rsi, rcx
    rsi = v4612;

    // 0x14259a8c9: mov rsi, rdi
    rsi = v3968;

    // 0x14259a8dc: imul rax, rcx
    rax = v4902;

    // 0x14259a8e3: mov rbx, r11
    rbx = v3796;

    // 0x14259a8fd: mov rcx, r10
    rcx = v4468;

    // 0x14259a910: mov r11, qword ptr [rbp - 0x38]
    r11 = v3626;

    // 0x14259a925: lea rsi, [rdi + rax]
    rsi = v4945;

    // 0x14259a959: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3047;

    // 0x14259a96e: add rdx, r8
    rdx = v5034;

    // 0x14259a971: mov r8, qword ptr [rbp - 0x18]
    r8 = v2891;

    // 0x14259a975: imul rcx, r8
    rcx = v4999;

    // 0x14259a98c: add rdi, rax
    rdi = v5098;

    // 0x14259a992: imul rsi, r9
    rsi = v5090;

    // 0x14259a9cd: imul rdx, r8
    rdx = v5181;

    // 0x14259aa04: imul rsi, r9
    rsi = v5220;

    // 0x14259aa1c: mov rax, qword ptr [rbp - 0xa0]
    rax = v3707;

    // 0x14259aa23: mov r8, rax
    r8 = v5279;

    // 0x14259aa26: xor r8, rsi
    r8 = v5277;

    // 0x14259aa2d: mov rcx, r8
    rcx = v5290;

    // 0x14259aa34: mov rdx, r8
    rdx = v5290;

    // 0x14259aa48: mov rbx, rax
    rbx = v5279;

    // 0x14259aa4b: mov r13, rax
    r13 = v5279;

    // 0x14259aa4e: xor rbx, r10
    rbx = v5319;

    // 0x14259aa55: mov rcx, rbx
    rcx = v5332;

    // 0x14259aa5c: mov rax, rbx
    rax = v5332;

    // 0x14259aa7e: mov r14, r11
    r14 = v4972;

    // 0x14259aa81: mov r15, r11
    r15 = v4972;

    // 0x14259aaa6: mov r8, r13
    r8 = v5323;

    // 0x14259aaa9: xor r8, rdx
    r8 = v5413;

    // 0x14259aab0: mov rcx, r8
    rcx = v5424;

    // 0x14259aab7: mov rbx, r8
    rbx = v5424;

    // 0x14259aaee: mov r8, r13
    r8 = v5323;

    // 0x14259aaf1: mov rdi, r13
    rdi = v5323;

    // 0x14259aaf4: xor r8, rsi
    r8 = v5500;

    // 0x14259aafb: mov rcx, r8
    rcx = v5513;

    // 0x14259ab02: mov rbx, r8
    rbx = v5513;

    // 0x14259ab2f: mov r8, qword ptr [rbp - 0x28]
    r8 = v4438;

    // 0x14259ab33: mov r13, qword ptr [rcx + r8]
    r13 = v4266;

    // 0x14259ab41: mov r11, qword ptr [rcx + r12]
    r11 = v4266;

    // 0x14259ab49: mov r9, rsi
    r9 = v5587;

    // 0x14259ab5a: xor rdi, rsi
    rdi = v5595;

    // 0x14259ab61: mov rcx, rdi
    rcx = v5604;

    // 0x14259ab68: mov r8, rdi
    r8 = v5604;

    // 0x14259ab75: mov rbx, r9
    rbx = v5633;

    // 0x14259ab86: mov r10, r8
    r10 = v5664;

    // 0x14259ab9a: mov rdi, r11
    rdi = v5585;

    // 0x14259ab9d: xor rdi, rsi
    rdi = t1;

    // 0x14259aba0: imul rdi, rsi
    rdi = t2;

    // 0x14259aba4: mov rcx, rdi
    rcx = v5695;

    // 0x14259aba7: shr rcx, 0x3c
    rcx = t3;

    // 0x14259abab: mov rdx, rdi
    rdx = v5695;

    // 0x14259abae: shr rdx, 0x20
    rdx = t4;

    // 0x14259abb2: shr rdx, cl
    rdx = t5;

    // 0x14259abbf: mov r9, r11
    r9 = v5585;

    // 0x14259abc2: xor r9, r8
    r9 = t6;

    // 0x14259abc5: imul r9, r8
    r9 = t7;

    // 0x14259abc9: mov rcx, r9
    rcx = v5735;

    // 0x14259abcc: shr rcx, 0x3c
    rcx = t8;

    // 0x14259abd0: mov rax, r9
    rax = v5735;

    // 0x14259abd3: shr rax, 0x20
    rax = t9;

    // 0x14259abd7: shr rax, cl
    rax = t10;

    // 0x14259abda: xor rdx, rdi
    rdx = t11;

    // 0x14259abdd: imul rdx, rsi
    rdx = t12;

    // 0x14259abe1: xor rax, r9
    rax = t13;

    // 0x14259abe4: imul rax, r8
    rax = t14;

    // 0x14259ac09: add rsi, rdi
    rsi = v5796;

    // 0x14259ac1a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2891;

    // 0x14259ac21: sub rdi, rsi
    rdi = v5792;

    // 0x14259ac32: add rsi, rdi
    rsi = v5857;

    // 0x14259ac3f: imul rsi, rcx
    rsi = v5859;

    // 0x14259ac47: xor rdx, rax
    rdx = t15;

    // 0x14259ac5b: sete bl
    rbx = t16;

    // 0x14259ac6b: mov rsi, r11
    rsi = v5585;

    // 0x14259ac6e: xor rsi, rdx
    rsi = t17;

    // 0x14259ac71: imul rsi, rdx
    rsi = t18;

    // 0x14259ac75: mov rcx, rsi
    rcx = v5933;

    // 0x14259ac78: shr rcx, 0x3c
    rcx = t19;

    // 0x14259ac7c: mov rdi, rsi
    rdi = v5933;

    // 0x14259ac7f: shr rdi, 0x20
    rdi = t20;

    // 0x14259ac83: shr rdi, cl
    rdi = t21;

    // 0x14259ac86: xor rdi, rsi
    rdi = t22;

    // 0x14259ac89: imul rdi, rdx
    rdi = t23;

    // 0x14259ac8d: xor rdi, rax
    rdi = t24;

    // 0x14259aca1: sete r8b
    r8 = t25;

    // 0x14259acb3: mov rsi, r11
    rsi = v5585;

    // 0x14259acb6: xor rsi, rdx
    rsi = t26;

    // 0x14259acb9: imul rsi, rdx
    rsi = t27;

    // 0x14259acbd: mov rcx, rsi
    rcx = v6011;

    // 0x14259acc0: shr rcx, 0x3c
    rcx = t28;

    // 0x14259acc4: mov rdi, rsi
    rdi = v6011;

    // 0x14259acc7: shr rdi, 0x20
    rdi = t29;

    // 0x14259accb: shr rdi, cl
    rdi = t30;

    // 0x14259acce: xor rdi, rsi
    rdi = t31;

    // 0x14259acd1: imul rdi, rdx
    rdi = t32;

    // 0x14259acd5: xor rdi, rax
    rdi = t33;

    // 0x14259acd8: mov edx, r8d
    rdx = t34;

    // 0x14259acdb: and dl, bl
    rdx = t35;

    // 0x14259acec: sete cl
    rcx = t36;

    // 0x14259acef: mov r15d, ecx
    r15 = t37;

    // 0x14259ad06: mov r8, r13
    r8 = v5581;

    // 0x14259ad09: xor r8, rdi
    r8 = t38;

    // 0x14259ad0c: imul r8, rdi
    r8 = t39;

    // 0x14259ad10: mov rcx, r8
    rcx = v6112;

    // 0x14259ad13: shr rcx, 0x3c
    rcx = t40;

    // 0x14259ad17: mov rsi, r8
    rsi = v6112;

    // 0x14259ad1a: shr rsi, 0x20
    rsi = t41;

    // 0x14259ad1e: shr rsi, cl
    rsi = t42;

    // 0x14259ad2b: mov rbx, r13
    rbx = v5581;

    // 0x14259ad2e: mov r10, r13
    r10 = v5581;

    // 0x14259ad31: xor rbx, r9
    rbx = t43;

    // 0x14259ad34: imul rbx, r9
    rbx = t44;

    // 0x14259ad38: mov rcx, rbx
    rcx = v6154;

    // 0x14259ad3b: shr rcx, 0x3c
    rcx = t45;

    // 0x14259ad3f: mov rax, rbx
    rax = v6154;

    // 0x14259ad42: shr rax, 0x20
    rax = t46;

    // 0x14259ad46: shr rax, cl
    rax = t47;

    // 0x14259ad49: xor rsi, r8
    rsi = t48;

    // 0x14259ad4c: imul rsi, rdi
    rsi = t49;

    // 0x14259ad50: xor rax, rbx
    rax = t50;

    // 0x14259ad53: imul rax, r9
    rax = t51;

    // 0x14259ad57: movzx r13d, dl
    r13 = t52;

    // 0x14259ad5b: mov edx, r13d
    rdx = t52;

    // 0x14259ad5e: and edx, r15d
    rdx = t53;

    // 0x14259ad61: xor rsi, rax
    rsi = t54;

    // 0x14259ad75: sete sil
    rsi = t55;

    // 0x14259ad8a: mov r8, r10
    r8 = v6145;

    // 0x14259ad8d: xor r8, rdi
    r8 = t56;

    // 0x14259ad90: imul r8, rdi
    r8 = t57;

    // 0x14259ad94: mov rcx, r8
    rcx = v6264;

    // 0x14259ad97: shr rcx, 0x3c
    rcx = t58;

    // 0x14259ad9b: mov r9, r8
    r9 = v6264;

    // 0x14259ad9e: shr r9, 0x20
    r9 = t59;

    // 0x14259ada2: shr r9, cl
    r9 = t60;

    // 0x14259ada5: xor r9, r8
    r9 = t61;

    // 0x14259ada8: imul r9, rdi
    r9 = t62;

    // 0x14259adac: xor r9, rax
    r9 = t63;

    // 0x14259adc0: sete dil
    rdi = t64;

    // 0x14259adce: mov r9, r10
    r9 = v6145;

    // 0x14259add1: xor r9, r8
    r9 = t65;

    // 0x14259add4: imul r9, r8
    r9 = t66;

    // 0x14259add8: mov rcx, r9
    rcx = v6338;

    // 0x14259addb: shr rcx, 0x3c
    rcx = t67;

    // 0x14259addf: mov r12, r9
    r12 = v6338;

    // 0x14259ade2: shr r12, 0x20
    r12 = t68;

    // 0x14259ade6: shr r12, cl
    r12 = t69;

    // 0x14259ade9: xor r12, r9
    r12 = t70;

    // 0x14259adec: imul r12, r8
    r12 = t71;

    // 0x14259adf0: xor r12, rax
    r12 = t72;

    // 0x14259adf3: and dil, sil
    rdi = t73;

    // 0x14259ae06: sete r15b
    r15 = t74;

    // 0x14259ae0e: movzx eax, dil
    rax = t75;

    // 0x14259ae18: and eax, r15d
    rax = t76;

    // 0x14259ae1b: or eax, edx
    rax = t77;

    // 0x14259ae27: mov rdx, r11
    rdx = v5585;

    // 0x14259ae2a: xor rdx, rdi
    rdx = t78;

    // 0x14259ae2d: imul rdx, rdi
    rdx = t79;

    // 0x14259ae31: mov rcx, rdx
    rcx = v6453;

    // 0x14259ae34: shr rcx, 0x3c
    rcx = t80;

    // 0x14259ae38: mov rsi, rdx
    rsi = v6453;

    // 0x14259ae3b: shr rsi, 0x20
    rsi = t81;

    // 0x14259ae3f: shr rsi, cl
    rsi = t82;

    // 0x14259ae42: xor rsi, rdx
    rsi = t83;

    // 0x14259ae4f: mov r9, r11
    r9 = v5585;

    // 0x14259ae52: xor r9, r8
    r9 = t84;

    // 0x14259ae55: imul r9, r8
    r9 = t85;

    // 0x14259ae59: mov rcx, r9
    rcx = v6500;

    // 0x14259ae5c: shr rcx, 0x3c
    rcx = t86;

    // 0x14259ae60: mov rdx, r9
    rdx = v6500;

    // 0x14259ae63: shr rdx, 0x20
    rdx = t87;

    // 0x14259ae67: shr rdx, cl
    rdx = t88;

    // 0x14259ae6a: imul rsi, rdi
    rsi = t89;

    // 0x14259ae6e: xor rdx, r9
    rdx = t90;

    // 0x14259ae71: imul rdx, r8
    rdx = t91;

    // 0x14259ae75: xor rsi, rdx
    rsi = t92;

    // 0x14259ae84: xor rdi, rsi
    rdi = t93;

    // 0x14259ae87: sete cl
    rcx = t94;

    // 0x14259ae9a: mov r8, r11
    r8 = v5585;

    // 0x14259aea4: xor r8, rsi
    r8 = t95;

    // 0x14259aea7: imul r8, rsi
    r8 = t96;

    // 0x14259aeab: mov rcx, r8
    rcx = v6598;

    // 0x14259aeae: shr rcx, 0x3c
    rcx = t97;

    // 0x14259aeb2: mov r9, r8
    r9 = v6598;

    // 0x14259aeb5: shr r9, 0x20
    r9 = t98;

    // 0x14259aeb9: shr r9, cl
    r9 = t99;

    // 0x14259aebc: xor r9, r8
    r9 = t100;

    // 0x14259aebf: imul r9, rsi
    r9 = t101;

    // 0x14259aec3: xor r9, rdx
    r9 = t102;

    // 0x14259aed0: xor rsi, r9
    rsi = t103;

    // 0x14259aed7: or rsi, rdi
    rsi = t104;

    // 0x14259aee4: xor r11, rdi
    r11 = t105;

    // 0x14259aee7: imul r11, rdi
    r11 = t106;

    // 0x14259aeeb: mov rcx, r11
    rcx = v6674;

    // 0x14259aeee: shr rcx, 0x3c
    rcx = t107;

    // 0x14259aef2: mov r9, r11
    r9 = v6674;

    // 0x14259aef5: shr r9, 0x20
    r9 = t108;

    // 0x14259aef9: shr r9, cl
    r9 = t109;

    // 0x14259aefc: xor r9, r11
    r9 = t110;

    // 0x14259aeff: imul r9, rdi
    r9 = t111;

    // 0x14259af03: xor r9, rdx
    r9 = t112;

    // 0x14259af10: xor rcx, r9
    rcx = t113;

    // 0x14259af17: or rcx, rsi
    rcx = t114;

    // 0x14259af1a: setne dl
    rdx = t115;

    // 0x14259af1d: and dl, byte ptr [rbp - 0x18]
    rdx = t116;

    // 0x14259af2a: mov r10, qword ptr [rbp - 0x30]
    r10 = v2951;

    // 0x14259af2e: mov r8, r10
    r8 = v6752;

    // 0x14259af38: mov rcx, r8
    rcx = v6763;

    // 0x14259af3f: mov rsi, r8
    rsi = v6763;

    // 0x14259af49: movzx ecx, dl
    rcx = t117;

    // 0x14259af4c: and ecx, eax
    rcx = t118;

    // 0x14259af4e: mov rdx, rcx
    rdx = v6797;

    // 0x14259af69: mov rdi, r10
    rdi = v6752;

    // 0x14259af73: mov rcx, rdi
    rcx = v6839;

    // 0x14259af7a: mov r8, rdi
    r8 = v6839;

    // 0x14259af8b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5838;

    // 0x14259afa0: imul rbx, rdx
    rbx = t119;

    // 0x14259afa4: mov r11, qword ptr [rbp - 0x40]
    r11 = v2833;

    // 0x14259afb3: mov r9, r11
    r9 = v6903;

    // 0x14259afb9: sub rdi, rbx
    rdi = t120;

    // 0x14259afc6: add r11, rdi
    r11 = t121;

    // 0x14259afd3: imul r11, rax
    r11 = v6939;

    // 0x14259aff5: mov rsi, r10
    rsi = v6752;

    // 0x14259afff: mov rcx, rsi
    rcx = v6996;

    // 0x14259b006: mov r12, rsi
    r12 = v6996;

    // 0x14259b035: mov rsi, r10
    rsi = v6752;

    // 0x14259b03f: mov rcx, rsi
    rcx = v7068;

    // 0x14259b046: mov r12, rsi
    r12 = v7068;

    // 0x14259b080: mov rcx, r10
    rcx = v7140;

    // 0x14259b087: mov rax, r10
    rax = v7140;

    // 0x14259b091: mov esi, dword ptr [rbp - 0xb8]
    rsi = t122;

    // 0x14259b097: mov dl, byte ptr [rbp - 7]
    rdx = t123;

    // 0x14259b09a: and dl, sil
    rdx = t124;

    // 0x14259b09d: and dl, byte ptr [rbp - 0x1c]
    rdx = t125;

    // 0x14259b0a9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3707;

    // 0x14259b0b3: and r13b, sil
    r13 = t126;

    // 0x14259b0b6: and r15b, byte ptr [rbp - 0xb4]
    r15 = t127;

    // 0x14259b0bd: add r13b, r15b
    r13 = t128;

    // 0x14259b0c0: and dl, r15b
    rdx = t129;

    // 0x14259b0c3: mov esi, r15d
    rsi = t130;

    // 0x14259b0ca: mov ecx, r13d
    rcx = t131;

    // 0x14259b0cd: sub cl, dl
    rcx = t132;

    // 0x14259b0f2: add rax, qword ptr [rbp - 0x50]
    rax = v7295;

    // 0x14259b0f6: mov r10, qword ptr [rbp - 0x48]
    r10 = v5880;

    // 0x14259b0fd: sub rax, rbx
    rax = t133;

    // 0x14259b100: sub rax, r11
    rax = t134;

    // 0x14259b10d: add rdx, rax
    rdx = t135;

    // 0x14259b110: add r14, qword ptr [rbp - 0x120]
    r14 = v2792;

    // 0x14259b117: add r14, qword ptr [rbp - 0x88]
    r14 = v7346;

    // 0x14259b121: add r14, rbx
    r14 = t136;

    // 0x14259b124: sub rdi, r11
    rdi = t137;

    // 0x14259b127: add r14, r11
    r14 = t138;

    // 0x14259b12a: mov rax, qword ptr [rbp - 0x78]
    rax = v3748;

    // 0x14259b135: sub rdi, rdx
    rdi = v7378;

    // 0x14259b138: add r14, rdx
    r14 = v7386;

    // 0x14259b145: add r8, r14
    r8 = t139;

    // 0x14259b148: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5044;

    // 0x14259b15e: add rdi, rax
    rdi = t140;

    // 0x14259b165: add r8, rdi
    r8 = v7425;

    // 0x14259b16c: mov r12, qword ptr [rbp - 0x168]
    r12 = v2805;

    // 0x14259b173: mov r10, r12
    r10 = v7477;

    // 0x14259b176: sub r10, r9
    r10 = v7479;

    // 0x14259b179: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3626;

    // 0x14259b17d: or rdi, qword ptr [rbp - 0x28]
    rdi = v5633;

    // 0x14259b190: add r9, rdi
    r9 = v7509;

    // 0x14259b196: seta al
    rax = t141;

    // 0x14259b19c: sbb al, 0
    rax = t142;

    // 0x14259b19e: shl al, 5
    rax = t143;

    // 0x14259b1a1: and cl, 0x1f
    rcx = t144;

    // 0x14259b1a4: or cl, al
    rcx = t145;

    // 0x14259b1a6: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4630;

    // 0x14259b1ad: mov rax, qword ptr [rbp - 0x98]
    rax = v4660;

    // 0x14259b1b4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4799;

    // 0x14259b1c9: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4720;

    // 0x14259b1eb: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4780;

    // 0x14259b200: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4924;

    // 0x14259b215: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5126;

    // 0x14259b21c: mov r8, qword ptr [rbp - 0x128]
    r8 = v5258;

    // 0x14259b227: mov rax, qword ptr [rbp - 0x80]
    rax = v2995;

    // 0x14259b22b: sub rax, r12
    rax = t146;

    // 0x14259b22e: mov rdx, rbx
    rdx = v7442;

    // 0x14259b231: or rdx, qword ptr [rbp - 0xb0]
    rdx = v2861;

    // 0x14259b245: mov r8, r15
    r8 = v7396;

    // 0x14259b248: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v6947;

    // 0x14259b24f: or r15, rdi
    r15 = v7721;

    // 0x14259b252: or rdx, r15
    rdx = v7723;

    // 0x14259b25c: or r11, rdx
    r11 = v7730;

    // 0x14259b25f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6797;

    // 0x14259b266: or r11, rdx
    r11 = t147;

    // 0x14259b26d: imul rax, r11
    rax = t148;

    // 0x14259b271: add rax, r12
    rax = t149;

    // 0x14259b27f: and r12, rax
    r12 = t150;

    // 0x14259b282: movzx ecx, cl
    rcx = t151;

    // 0x14259b285: or rcx, r12
    rcx = t152;

    // 0x14259b292: mov r11, qword ptr [rbp - 0x40]
    r11 = v2833;

    // 0x14259b2a6: xor r13, qword ptr [rbp - 0x70]
    r13 = t153;

    // 0x14259b2b4: imul r12, rcx
    r12 = t154;

    // 0x14259b2b8: sub rcx, r9
    rcx = v7811;

    // 0x14259b2bb: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5867;

    // 0x14259b2c2: imul rcx, r14
    rcx = v7852;

    // 0x14259b2c6: sub r12, r9
    r12 = v7848;

    // 0x14259b2c9: sub r13, r9
    r13 = v7839;

    // 0x14259b2cc: lea rsi, [r9 + rcx]
    rsi = v7862;

    // 0x14259b2d0: sub r12, rcx
    r12 = t155;

    // 0x14259b2d3: sub r13, rcx
    r13 = t156;

    // 0x14259b2d6: add rcx, qword ptr [rbp - 0x90]
    rcx = v7862;

    // 0x14259b2dd: sub r10, rcx
    r10 = t157;

    // 0x14259b2e0: imul r12, rdx
    r12 = t158;

    // 0x14259b2e4: mov rax, rdx
    rax = v7755;

    // 0x14259b2e7: add rsi, r12
    rsi = t159;

    // 0x14259b2ea: sub r13, r12
    r13 = t160;

    // 0x14259b2ed: sub r10, r12
    r10 = t161;

    // 0x14259b2f0: mov rdx, rdi
    rdx = v7721;

    // 0x14259b2f3: imul r13, rdi
    r13 = v7930;

    // 0x14259b2f7: add rsi, r13
    rsi = t162;

    // 0x14259b2fa: sub r10, r13
    r10 = t163;

    // 0x14259b301: mov rcx, r8
    rcx = v7719;

    // 0x14259b304: or rcx, rbx
    rcx = v7442;

    // 0x14259b30f: add r10, rsi
    r10 = v7952;

    // 0x14259b312: mov r9, qword ptr [rbp - 0x170]
    r9 = v2908;

    // 0x14259b319: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7458;

    // 0x14259b324: mov r10, qword ptr [rbp - 0x180]
    r10 = v2818;

    // 0x14259b32b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5585;

    // 0x14259b332: sub r10, rdi
    r10 = t164;

    // 0x14259b335: mov rcx, rdx
    rcx = v7946;

    // 0x14259b338: or rcx, rbx
    rcx = v8049;

    // 0x14259b345: or rcx, r8
    rcx = v8069;

    // 0x14259b348: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7491;

    // 0x14259b34c: or rsi, rcx
    rsi = v8076;

    // 0x14259b34f: or rsi, rax
    rsi = t165;

    // 0x14259b352: mov r8, rax
    r8 = v7920;

    // 0x14259b355: imul r10, rsi
    r10 = t166;

    // 0x14259b359: add r10, rdi
    r10 = t167;

    // 0x14259b360: mov rax, qword ptr [rbp - 0x80]
    rax = v7779;

    // 0x14259b368: mov rax, qword ptr [rbp - 0x100]
    rax = v3008;

    // 0x14259b36f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6145;

    // 0x14259b376: sub rax, rdi
    rax = t168;

    // 0x14259b379: imul rax, qword ptr [rbp - 0x30]
    rax = t169;

    // 0x14259b37e: add rax, rdi
    rax = t170;

    // 0x14259b3a2: imul r12, r14
    r12 = v8183;

    // 0x14259b3b0: mov rax, qword ptr [rbp - 0xf8]
    rax = v2831;

    // 0x14259b3cb: imul r13, r8
    r13 = t171;

    // 0x14259b3cf: mov r11, r8
    r11 = v8099;

    // 0x14259b3d2: add r13, r12
    r13 = t172;

    // 0x14259b3d5: add rax, r13
    rax = t173;

    // 0x14259b3d8: or r15, rbx
    r15 = v7723;

    // 0x14259b3db: neg r13
    r13 = t174;

    // 0x14259b3de: imul r13, r15
    r13 = v8250;

    // 0x14259b3e2: add r13, rax
    r13 = t175;

    // 0x14259b3ec: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3707;

    // 0x14259b3f3: mov r10, rdx
    r10 = v8281;

    // 0x14259b40f: and r12, rax
    r12 = v8303;

    // 0x14259b430: or r13, rdx
    r13 = v8337;

    // 0x14259b433: mov r10, qword ptr [rbp - 0x188]
    r10 = v3034;

    // 0x14259b43a: sub r10, r13
    r10 = v8382;

    // 0x14259b43d: imul r10, rsi
    r10 = t176;

    // 0x14259b441: add r10, r13
    r10 = v8392;

    // 0x14259b44b: mov rax, qword ptr [rbp - 0xf0]
    rax = v4630;

    // 0x14259b45c: movzx esi, byte ptr [rbp - 0x1c]
    rsi = t177;

    // 0x14259b460: or rsi, rax
    rsi = t178;

    // 0x14259b46d: imul r10, rsi
    r10 = t179;

    // 0x14259b47b: imul rbx, rsi
    rbx = t180;

    // 0x14259b47f: add rbx, qword ptr [rbp - 0x108]
    rbx = v8444;

    // 0x14259b486: mov sil, byte ptr [rbp - 3]
    rsi = t181;

    // 0x14259b48a: or sil, byte ptr [rbp - 4]
    rsi = t182;

    // 0x14259b48e: mov dil, byte ptr [rbp - 0xa]
    rdi = t183;

    // 0x14259b492: or sil, dil
    rsi = t184;

    // 0x14259b495: mov r15b, byte ptr [rbp - 0x58]
    r15 = t185;

    // 0x14259b499: mov r13b, byte ptr [rbp - 0xb]
    r13 = t186;

    // 0x14259b49d: or r15b, r13b
    r15 = t187;

    // 0x14259b4a0: mov r14b, byte ptr [rbp - 0xc]
    r14 = t188;

    // 0x14259b4a4: or r15b, r14b
    r15 = t189;

    // 0x14259b4a7: movzx esi, sil
    rsi = t190;

    // 0x14259b4ab: movzx r15d, r15b
    r15 = t191;

    // 0x14259b4af: and r15d, esi
    r15 = t192;

    // 0x14259b4b2: mov al, byte ptr [rbp - 8]
    rax = t193;

    // 0x14259b4b5: and al, byte ptr [rbp - 9]
    rax = t194;

    // 0x14259b4b8: movzx esi, al
    rsi = t195;

    // 0x14259b4bb: mov r12d, esi
    r12 = t195;

    // 0x14259b4be: mov eax, dword ptr [rbp - 0xbc]
    rax = t196;

    // 0x14259b4c4: and r12d, eax
    r12 = t197;

    // 0x14259b4c7: or r12, qword ptr [rbp - 0x98]
    r12 = t198;

    // 0x14259b4ce: or r12, r15
    r12 = t199;

    // 0x14259b4d1: imul r12, rbx
    r12 = t200;

    // 0x14259b4d5: add r12, r10
    r12 = t201;

    // 0x14259b4df: mov r8, qword ptr [rbp - 0x110]
    r8 = v3073;

    // 0x14259b4e6: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5585;

    // 0x14259b4ed: sub r8, rdx
    r8 = t202;

    // 0x14259b4f0: imul r8, qword ptr [rbp - 0x30]
    r8 = t203;

    // 0x14259b4f5: add r8, rdx
    r8 = t204;

    // 0x14259b4ff: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3099;

    // 0x14259b506: mov r8, qword ptr [rbp - 0x178]
    r8 = v3166;

    // 0x14259b50d: sub rdx, r8
    rdx = v8608;

    // 0x14259b510: or rcx, r11
    rcx = t205;

    // 0x14259b513: imul rcx, rdx
    rcx = t206;

    // 0x14259b517: add rcx, r8
    rcx = v8627;

    // 0x14259b521: mov r8, qword ptr [rbp - 0x190]
    r8 = v3138;

    // 0x14259b539: mov r10, qword ptr [rbp - 0x198]
    r10 = v3125;

    // 0x14259b55c: mov r15, qword ptr [rbp - 0x40]
    r15 = v2833;

    // 0x14259b563: mov r11, qword ptr [rbp - 0x78]
    r11 = v3748;

    // 0x14259b570: mov r12, qword ptr [rbp - 0x88]
    r12 = v7442;

    // 0x14259b577: or r8, r12
    r8 = v8712;

    // 0x14259b57a: or rdx, r8
    rdx = v8730;

    // 0x14259b57d: and al, sil
    rax = t207;

    // 0x14259b580: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2861;

    // 0x14259b587: mov r8, qword ptr [rbp - 0x48]
    r8 = v7699;

    // 0x14259b58e: or al, sil
    rax = t207;

    // 0x14259b591: mov esi, eax
    rsi = t208;

    // 0x14259b593: or dil, byte ptr [rbp - 3]
    rdi = t209;

    // 0x14259b597: or dil, byte ptr [rbp - 4]
    rdi = t210;

    // 0x14259b59b: or r14b, r13b
    r14 = t211;

    // 0x14259b59e: or r14b, byte ptr [rbp - 0x58]
    r14 = t212;

    // 0x14259b5a2: and r14b, dil
    r14 = t213;

    // 0x14259b5a5: or r14b, sil
    r14 = t214;

    // 0x14259b5a8: and r14b, r8b
    r14 = t215;

    // 0x14259b5ab: movzx eax, r14b
    rax = t216;

    // 0x14259b5af: or rax, rdx
    rax = t217;

    // 0x14259b5b6: mul rcx
    rax = t218;
    rdx = t219;

    // 0x14259b5b9: or rdx, r10
    rdx = v8837;

    // 0x14259b5bc: add rax, qword ptr [rbp - 0x68]
    rax = t220;

    // 0x14259b5c0: adc rdx, qword ptr [rbp - 0x60]
    rdx = t221;

    // 0x14259b5df: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3151;

    // 0x14259b5e6: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v6145;

    // 0x14259b5ed: sub rsi, rdi
    rsi = t222;

    // 0x14259b5f0: mov r8, qword ptr [rbp - 0x38]
    r8 = v7491;

    // 0x14259b5f4: mov rcx, r8
    rcx = v8907;

    // 0x14259b5f7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5867;

    // 0x14259b5fe: or rcx, r15
    rcx = v8911;

    // 0x14259b601: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6797;

    // 0x14259b608: or rcx, rbx
    rcx = t223;

    // 0x14259b60b: imul rcx, rsi
    rcx = t224;

    // 0x14259b60f: sub rax, rdi
    rax = t225;

    // 0x14259b612: sub rax, rcx
    rax = t226;

    // 0x14259b61f: add rdx, rax
    rdx = t227;

    // 0x14259b622: lea rax, [rcx + rdi]
    rax = t228;

    // 0x14259b626: sub rsi, rcx
    rsi = t229;

    // 0x14259b629: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6947;

    // 0x14259b630: imul rdx, r14
    rdx = v8951;

    // 0x14259b634: add rax, rdx
    rax = t230;

    // 0x14259b637: mov rcx, rsi
    rcx = v8961;

    // 0x14259b63a: sub rcx, rdx
    rcx = t231;

    // 0x14259b642: add rcx, rax
    rcx = v8975;

    // 0x14259b656: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5633;

    // 0x14259b676: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3021;

    // 0x14259b680: mov r10, qword ptr [rbp - 0x120]
    r10 = v2792;

    // 0x14259b687: lea rsi, [rax + r10]
    rsi = v9042;

    // 0x14259b68e: imul rdx, r15
    rdx = v9046;

    // 0x14259b6a5: add rdx, rcx
    rdx = v9054;

    // 0x14259b6a8: imul rdi, rbx
    rdi = t232;

    // 0x14259b6ac: mov rsi, rbx
    rsi = v8920;

    // 0x14259b6af: sub rax, rdi
    rax = t233;

    // 0x14259b6b2: add rdx, rdi
    rdx = t234;

    // 0x14259b6bf: add rcx, rdx
    rcx = t235;

    // 0x14259b6c2: mov rbx, r12
    rbx = v8728;

    // 0x14259b6c9: add rcx, rax
    rcx = v9116;

    // 0x14259b6e9: mov r13, r8
    r13 = v8907;

    // 0x14259b6f6: add rax, rdi
    rax = v9167;

    // 0x14259b6f9: imul rax, r15
    rax = v9169;

    // 0x14259b70d: imul rcx, rsi
    rcx = t236;

    // 0x14259b711: sub rdi, rcx
    rdi = t237;

    // 0x14259b71e: add rdx, rdi
    rdx = t238;

    // 0x14259b721: imul rdx, r14
    rdx = v9213;

    // 0x14259b725: sub rdi, rdx
    rdi = t239;

    // 0x14259b732: add rsi, rdi
    rsi = t240;

    // 0x14259b73a: sub rdi, rsi
    rdi = v9225;

    // 0x14259b747: add rdi, r12
    rdi = t241;

    // 0x14259b74e: mov r14, rdi
    r14 = v9265;

    // 0x14259b76b: mov r15, qword ptr [rbp - 0x158]
    r15 = v5664;

    // 0x14259b779: imul r8, rdi
    r8 = v9300;

    // 0x14259b797: mov rdi, r13
    rdi = v9165;

    // 0x14259b79e: add rdi, r11
    rdi = v9032;

    // 0x14259b7a4: add rdi, rcx
    rdi = t242;

    // 0x14259b7a7: add rdi, rdx
    rdi = t243;

    // 0x14259b7aa: add rdi, rsi
    rdi = v9381;

    // 0x14259b7ad: add rdi, r14
    rdi = v9389;

    // 0x14259b7b0: add rdi, qword ptr [rbp - 0x18]
    rdi = t244;

    // 0x14259b7be: add rax, rdi
    rax = t245;

    // 0x14259b7c1: mov r12, r9
    r12 = v8011;

    // 0x14259b7cb: pop rbp
    rbp = v2057;

    // 0x1403e8115: mov rsp, r12
    rsp = v9423;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8003;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8105;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8124;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8153;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8396;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8554;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8589;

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
    rbx = v8631;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t246;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8997;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v9508;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9451;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9451;

    // 0x1401b0898: imul rdx, rax
    rdx = t247;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9582;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t248;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9582;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t249;

    // 0x1401b08aa: shr rbx, cl
    rbx = t250;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t251;

    // 0x1401b08b0: imul rbx, rax
    rbx = t252;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t253;

    // 0x1401b08c1: imul rax, rbx
    rax = t254;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t255;

    // 0x1401b08d2: xor rcx, rax
    rcx = t256;

    // 0x1401b08df: imul rax, rbx
    rax = t257;

    // 0x1401b08ed: xor r8, rax
    r8 = t258;

    // 0x1401b08fa: imul rax, rbx
    rax = t259;

    // 0x1401b0905: sub r9, rax
    r9 = t260;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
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

    // 0x1403fb5c4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429a6200: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429a6211: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14259a191: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14259a1a0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xd6;
    *(uint8_t*)0x7fff001fed16 = 0xf4;
    *(uint8_t*)0x7fff001fed15 = 0xac;
    *(uint8_t*)0x7fff001fed14 = 0x27;
    *(uint8_t*)0x7fff001fed13 = 0x5a;
    *(uint8_t*)0x7fff001fed12 = 0x1e;
    *(uint8_t*)0x7fff001fed11 = 0x83;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x14259a1ac: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t345;
    *(uint8_t*)0x7fff001fecce = t346;
    *(uint8_t*)0x7fff001feccd = t347;
    *(uint8_t*)0x7fff001feccc = t348;
    *(uint8_t*)0x7fff001feccb = t349;
    *(uint8_t*)0x7fff001fecca = t350;
    *(uint8_t*)0x7fff001fecc9 = t351;
    *(uint64_t*)0x7fff001fecc8 = v2805;

    // 0x14259a1b8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t352;
    *(uint8_t*)0x7fff001fecb6 = t353;
    *(uint8_t*)0x7fff001fecb5 = t354;
    *(uint8_t*)0x7fff001fecb4 = t355;
    *(uint8_t*)0x7fff001fecb3 = t356;
    *(uint8_t*)0x7fff001fecb2 = t357;
    *(uint8_t*)0x7fff001fecb1 = t358;
    *(uint64_t*)0x7fff001fecb0 = v2818;

    // 0x14259a1e8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc81b1db073f95961;

    // 0x14259a1ee: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2861;

    // 0x14259a201: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc81b1db073f95962;

    // 0x14259a20a: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2891;

    // 0x14259a218: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x14259a23c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2951;

    // 0x14259a24a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2908;

    // 0x14259a255: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t359;
    *(uint8_t*)0x7fff001fedb6 = t360;
    *(uint8_t*)0x7fff001fedb5 = t361;
    *(uint8_t*)0x7fff001fedb4 = t362;
    *(uint8_t*)0x7fff001fedb3 = t363;
    *(uint8_t*)0x7fff001fedb2 = t364;
    *(uint8_t*)0x7fff001fedb1 = t365;
    *(uint64_t*)0x7fff001fedb0 = v2995;

    // 0x14259a260: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t366;
    *(uint8_t*)0x7fff001fed36 = t367;
    *(uint8_t*)0x7fff001fed35 = t368;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint8_t*)0x7fff001fed33 = t370;
    *(uint8_t*)0x7fff001fed32 = t371;
    *(uint8_t*)0x7fff001fed31 = t372;
    *(uint64_t*)0x7fff001fed30 = v3008;

    // 0x14259a26e: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3021;

    // 0x14259a27c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t373;
    *(uint8_t*)0x7fff001fecae = t374;
    *(uint8_t*)0x7fff001fecad = t375;
    *(uint8_t*)0x7fff001fecac = t376;
    *(uint8_t*)0x7fff001fecab = t377;
    *(uint8_t*)0x7fff001fecaa = t378;
    *(uint8_t*)0x7fff001feca9 = t379;
    *(uint64_t*)0x7fff001feca8 = v3034;

    // 0x14259a28a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3047;

    // 0x14259a298: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t380;
    *(uint8_t*)0x7fff001fedd6 = t381;
    *(uint8_t*)0x7fff001fedd5 = t382;
    *(uint8_t*)0x7fff001fedd4 = t383;
    *(uint8_t*)0x7fff001fedd3 = t384;
    *(uint8_t*)0x7fff001fedd2 = t385;
    *(uint8_t*)0x7fff001fedd1 = t386;
    *(uint64_t*)0x7fff001fedd0 = v3060;

    // 0x14259a2a3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t387;
    *(uint8_t*)0x7fff001fed26 = t388;
    *(uint8_t*)0x7fff001fed25 = t389;
    *(uint8_t*)0x7fff001fed24 = t390;
    *(uint8_t*)0x7fff001fed23 = t391;
    *(uint8_t*)0x7fff001fed22 = t392;
    *(uint8_t*)0x7fff001fed21 = t393;
    *(uint64_t*)0x7fff001fed20 = v3073;

    // 0x14259a2b1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v3086;

    // 0x14259a2bc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t401;
    *(uint8_t*)0x7fff001fed1e = t402;
    *(uint8_t*)0x7fff001fed1d = t403;
    *(uint8_t*)0x7fff001fed1c = t404;
    *(uint8_t*)0x7fff001fed1b = t405;
    *(uint8_t*)0x7fff001fed1a = t406;
    *(uint8_t*)0x7fff001fed19 = t407;
    *(uint64_t*)0x7fff001fed18 = v3099;

    // 0x14259a2ca: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t408;
    *(uint8_t*)0x7fff001fedc6 = t409;
    *(uint8_t*)0x7fff001fedc5 = t410;
    *(uint8_t*)0x7fff001fedc4 = t411;
    *(uint8_t*)0x7fff001fedc3 = t412;
    *(uint8_t*)0x7fff001fedc2 = t413;
    *(uint8_t*)0x7fff001fedc1 = t414;
    *(uint64_t*)0x7fff001fedc0 = v3112;

    // 0x14259a2d5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3125;

    // 0x14259a2e3: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3138;

    // 0x14259a2f1: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t415;
    *(uint8_t*)0x7fff001fec96 = t416;
    *(uint8_t*)0x7fff001fec95 = t417;
    *(uint8_t*)0x7fff001fec94 = t418;
    *(uint8_t*)0x7fff001fec93 = t419;
    *(uint8_t*)0x7fff001fec92 = t420;
    *(uint8_t*)0x7fff001fec91 = t421;
    *(uint64_t*)0x7fff001fec90 = v3151;

    // 0x14259a310: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xf1;
    *(uint8_t*)0x7fff001fedf6 = 0x73;
    *(uint8_t*)0x7fff001fedf5 = 0xef;
    *(uint8_t*)0x7fff001fedf4 = 0x7;
    *(uint8_t*)0x7fff001fedf3 = 0x7e;
    *(uint8_t*)0x7fff001fedf2 = 0xf2;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x14259a321: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3190;

    // 0x14259a34a: cmp rcx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14259a3db: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3166;

    // 0x14259a497: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xfd;
    *(uint8_t*)0x7fff001feddb = 0xc0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xae;
    *(uint64_t*)0x7fff001fedd8 = v3640;

    // 0x14259a4bd: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3707;

    // 0x14259a4e1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x38d446426a631f4;

    // 0x14259a4ea: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3748;

    // 0x14259a52d: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t422;
    *(uint8_t*)0x7fff001fec76 = t423;
    *(uint8_t*)0x7fff001fec75 = t424;
    *(uint8_t*)0x7fff001fec74 = t425;
    *(uint8_t*)0x7fff001fec73 = t426;
    *(uint8_t*)0x7fff001fec72 = t427;
    *(uint8_t*)0x7fff001fec71 = t428;
    *(uint64_t*)0x7fff001fec70 = v3816;

    // 0x14259a569: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t429;
    *(uint8_t*)0x7fff001fec76 = t430;
    *(uint8_t*)0x7fff001fec75 = t431;
    *(uint8_t*)0x7fff001fec74 = t432;
    *(uint8_t*)0x7fff001fec73 = t433;
    *(uint8_t*)0x7fff001fec72 = t434;
    *(uint8_t*)0x7fff001fec71 = t435;
    *(uint64_t*)0x7fff001fec70 = v3880;

    // 0x14259a5a5: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t436;
    *(uint8_t*)0x7fff001fec76 = t437;
    *(uint8_t*)0x7fff001fec75 = t438;
    *(uint8_t*)0x7fff001fec74 = t439;
    *(uint8_t*)0x7fff001fec73 = t440;
    *(uint8_t*)0x7fff001fec72 = t441;
    *(uint8_t*)0x7fff001fec71 = t442;
    *(uint64_t*)0x7fff001fec70 = v3944;

    // 0x14259a5e4: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec70 = v4010;

    // 0x14259a623: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t443;
    *(uint8_t*)0x7fff001fec76 = t444;
    *(uint8_t*)0x7fff001fec75 = t445;
    *(uint8_t*)0x7fff001fec74 = t446;
    *(uint8_t*)0x7fff001fec73 = t447;
    *(uint8_t*)0x7fff001fec72 = t448;
    *(uint8_t*)0x7fff001fec71 = t449;
    *(uint64_t*)0x7fff001fec70 = v4074;

    // 0x14259a65f: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t450;
    *(uint8_t*)0x7fff001fec76 = t451;
    *(uint8_t*)0x7fff001fec75 = t452;
    *(uint8_t*)0x7fff001fec74 = t453;
    *(uint8_t*)0x7fff001fec73 = t454;
    *(uint8_t*)0x7fff001fec72 = t455;
    *(uint8_t*)0x7fff001fec71 = t456;
    *(uint64_t*)0x7fff001fec70 = v4138;

    // 0x14259a69b: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t457;
    *(uint8_t*)0x7fff001fec76 = t458;
    *(uint8_t*)0x7fff001fec75 = t459;
    *(uint8_t*)0x7fff001fec74 = t460;
    *(uint8_t*)0x7fff001fec73 = t461;
    *(uint8_t*)0x7fff001fec72 = t462;
    *(uint8_t*)0x7fff001fec71 = t463;
    *(uint64_t*)0x7fff001fec70 = v4202;

    // 0x14259a6da: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec77 = t464;
    *(uint8_t*)0x7fff001fec76 = t465;
    *(uint8_t*)0x7fff001fec75 = t466;
    *(uint8_t*)0x7fff001fec74 = t467;
    *(uint8_t*)0x7fff001fec73 = t468;
    *(uint8_t*)0x7fff001fec72 = t469;
    *(uint8_t*)0x7fff001fec71 = t470;
    *(uint64_t*)0x7fff001fec70 = v4266;

    // 0x14259a6fe: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3626;

    // 0x14259a75a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4438;

    // 0x14259a7f7: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xad;
    *(uint8_t*)0x7fff001fed46 = 0x48;
    *(uint8_t*)0x7fff001fed45 = 0x86;
    *(uint8_t*)0x7fff001fed44 = 0x3;
    *(uint8_t*)0x7fff001fed43 = 0xb8;
    *(uint8_t*)0x7fff001fed42 = 0xe0;
    *(uint8_t*)0x7fff001fed41 = 0x28;
    *(uint64_t*)0x7fff001fed40 = v4630;

    // 0x14259a818: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4660;

    // 0x14259a84a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x1b;
    *(uint8_t*)0x7fff001fece6 = 0xc3;
    *(uint8_t*)0x7fff001fece5 = 0x33;
    *(uint8_t*)0x7fff001fece4 = 0xdf;
    *(uint8_t*)0x7fff001fece3 = 0x3;
    *(uint8_t*)0x7fff001fece2 = 0xae;
    *(uint8_t*)0x7fff001fece1 = 0xea;
    *(uint64_t*)0x7fff001fece0 = v4720;

    // 0x14259a87b: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x9c;
    *(uint8_t*)0x7fff001fecee = 0x46;
    *(uint8_t*)0x7fff001feced = 0xef;
    *(uint8_t*)0x7fff001fecec = 0x5b;
    *(uint8_t*)0x7fff001feceb = 0xac;
    *(uint8_t*)0x7fff001fecea = 0x89;
    *(uint8_t*)0x7fff001fece9 = 0xce;
    *(uint64_t*)0x7fff001fece8 = v4780;

    // 0x14259a886: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x52;
    *(uint8_t*)0x7fff001fecf6 = 0xb7;
    *(uint8_t*)0x7fff001fecf5 = 0xf9;
    *(uint8_t*)0x7fff001fecf4 = 0xfb;
    *(uint8_t*)0x7fff001fecf3 = 0x47;
    *(uint8_t*)0x7fff001fecf2 = 0x3f;
    *(uint8_t*)0x7fff001fecf1 = 0xc4;
    *(uint64_t*)0x7fff001fecf0 = v4799;

    // 0x14259a89a: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x5c;
    *(uint8_t*)0x7fff001fecd6 = 0xcc;
    *(uint8_t*)0x7fff001fecd5 = 0xc2;
    *(uint8_t*)0x7fff001fecd4 = 0xc4;
    *(uint8_t*)0x7fff001fecd3 = 0x10;
    *(uint8_t*)0x7fff001fecd2 = 0x97;
    *(uint8_t*)0x7fff001fecd1 = 0x42;
    *(uint64_t*)0x7fff001fecd0 = v4816;

    // 0x14259a8b0: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x79;
    *(uint8_t*)0x7fff001fedce = 0x17;
    *(uint8_t*)0x7fff001fedcd = 0xfe;
    *(uint8_t*)0x7fff001fedcc = 0x3;
    *(uint8_t*)0x7fff001fedcb = 0x37;
    *(uint8_t*)0x7fff001fedca = 0x3f;
    *(uint8_t*)0x7fff001fedc9 = 0xa8;
    *(uint64_t*)0x7fff001fedc8 = v4843;

    // 0x14259a8b8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v4862;

    // 0x14259a8e9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x21;
    *(uint8_t*)0x7fff001fecfe = 0xbc;
    *(uint8_t*)0x7fff001fecfd = 0x2e;
    *(uint8_t*)0x7fff001fecfc = 0x7;
    *(uint8_t*)0x7fff001fecfb = 0x85;
    *(uint8_t*)0x7fff001fecfa = 0x76;
    *(uint8_t*)0x7fff001fecf9 = 0xc4;
    *(uint64_t*)0x7fff001fecf8 = v4924;

    // 0x14259a963: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5044;

    // 0x14259a999: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x71;
    *(uint8_t*)0x7fff001fed06 = 0x16;
    *(uint8_t*)0x7fff001fed05 = 0x4a;
    *(uint8_t*)0x7fff001fed04 = 0x22;
    *(uint8_t*)0x7fff001fed03 = 0x34;
    *(uint8_t*)0x7fff001fed02 = 0x78;
    *(uint8_t*)0x7fff001fed01 = 0x6;
    *(uint64_t*)0x7fff001fed00 = v5126;

    // 0x14259aa0b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x1b;
    *(uint8_t*)0x7fff001fed09 = 0x8;
    *(uint64_t*)0x7fff001fed08 = v5258;

    // 0x14259aa98: setne byte ptr [rbp - 0xf]
    *(uint8_t*)0x7fff001fee21 = 0x1;

    // 0x14259aad8: setne byte ptr [rbp - 0xe]
    *(uint8_t*)0x7fff001fee22 = 0x1;

    // 0x14259ab22: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8498cb4e72733294;

    // 0x14259ab4c: setne byte ptr [rbp - 0xd]
    *(uint8_t*)0x7fff001fee23 = 0x1;

    // 0x14259ab78: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5633;

    // 0x14259ab89: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x2f;
    *(uint8_t*)0x7fff001fecde = 0x1f;
    *(uint8_t*)0x7fff001fecdd = 0x5b;
    *(uint8_t*)0x7fff001fecdc = 0x17;
    *(uint8_t*)0x7fff001fecdb = 0xbf;
    *(uint8_t*)0x7fff001fecda = 0xa4;
    *(uint8_t*)0x7fff001fecd9 = 0xfd;
    *(uint64_t*)0x7fff001fecd8 = v5664;

    // 0x14259ac13: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5814;

    // 0x14259ac24: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5838;

    // 0x14259ac38: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5867;

    // 0x14259ac43: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5880;

    // 0x14259ac54: cmp rdx, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x14259ac57: setne byte ptr [rbp - 0xc]
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee24 = t472;

    // 0x14259ac5e: mov byte ptr [rbp - 0x1c], bl
    *(uint8_t*)0x7fff001fee14 = t473;
    *(uint8_t*)0x7fff001fee14 = t473;

    // 0x14259ac9a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x14259aca5: mov byte ptr [rbp - 7], r8b
    *(uint8_t*)0x7fff001fee29 = t475;
    *(uint8_t*)0x7fff001fee29 = t475;

    // 0x14259acd8: mov edx, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x14259ace9: cmp rdi, rax
    *(bytes<0>*)<sym> = t477;

    // 0x14259acef: mov r15d, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x14259acf2: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t479;
    *(uint32_t*)0x7fff001fed78 = t478;

    // 0x14259acf8: setne byte ptr [rbp - 0xb]
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee25 = t480;

    // 0x14259ad57: movzx r13d, dl
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x14259ad5e: and edx, r15d
    *(bytes<0>*)<sym> = t483;

    // 0x14259ad6e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x14259ad71: setne byte ptr [rbp - 0xa]
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee26 = t485;

    // 0x14259ad83: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t486;
    *(uint8_t*)0x7fff001fed56 = t487;
    *(uint8_t*)0x7fff001fed55 = t488;
    *(uint8_t*)0x7fff001fed54 = t489;
    *(uint8_t*)0x7fff001fed53 = t490;
    *(uint8_t*)0x7fff001fed52 = t491;
    *(uint8_t*)0x7fff001fed51 = t492;
    *(uint64_t*)0x7fff001fed50 = v6145;

    // 0x14259adb9: cmp r9, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x14259adbc: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t494;
    *(uint8_t*)0x7fff001fee2c = t494;

    // 0x14259ae03: cmp r12, rax
    *(bytes<0>*)<sym> = t495;

    // 0x14259ae0a: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t496;
    *(uint8_t*)0x7fff001fee2d = t496;

    // 0x14259ae0e: movzx eax, dil
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x14259ae12: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = t499;
    *(uint8_t*)0x7fff001fed7e = t500;
    *(uint8_t*)0x7fff001fed7d = t501;
    *(uint8_t*)0x7fff001fed7c = v6415;
    *(uint32_t*)0x7fff001fed7c = v6416;

    // 0x14259ae18: and eax, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x14259ae1b: or eax, edx
    *(bytes<0>*)<sym> = t503;

    // 0x14259ae8a: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = t504;
    *(uint32_t*)0x7fff001fed74 = t505;

    // 0x14259ae9d: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t506;
    *(uint8_t*)0x7fff001fed5e = t507;
    *(uint8_t*)0x7fff001fed5d = t508;
    *(uint8_t*)0x7fff001fed5c = t509;
    *(uint8_t*)0x7fff001fed5b = t510;
    *(uint8_t*)0x7fff001fed5a = t511;
    *(uint8_t*)0x7fff001fed59 = t512;
    *(uint64_t*)0x7fff001fed58 = v5585;

    // 0x14259aed3: sete byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = t513;
    *(uint8_t*)0x7fff001fee27 = t513;

    // 0x14259af49: movzx ecx, dl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x14259af4c: and ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x14259af51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t517;
    *(uint8_t*)0x7fff001fed66 = t518;
    *(uint8_t*)0x7fff001fed65 = t519;
    *(uint8_t*)0x7fff001fed64 = t520;
    *(uint8_t*)0x7fff001fed63 = t521;
    *(uint8_t*)0x7fff001fed62 = t522;
    *(uint8_t*)0x7fff001fed61 = t523;
    *(uint64_t*)0x7fff001fed60 = v6797;

    // 0x14259afad: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0xe;

    // 0x14259afcc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6947;

    // 0x14259afe4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x91969cd54c2090da;

    // 0x14259afe7: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14259b024: cmp r12, rax
    *(bytes<0>*)<sym> = 0x59f4bd8760889fbe;

    // 0x14259b027: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14259b064: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5d339ea40e0f95a8;

    // 0x14259b075: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14259b091: mov esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t478;

    // 0x14259b0c3: mov esi, r15d
    *(bytes<0>*)<sym> = t524;

    // 0x14259b0c6: mov dword ptr [rbp - 0x1c], r15d
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t525;
    *(uint32_t*)0x7fff001fee14 = t524;

    // 0x14259b0ca: mov ecx, r13d
    *(bytes<0>*)<sym> = t526;

    // 0x14259b168: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t527;
    *(uint8_t*)0x7fff001fee1e = t528;
    *(uint8_t*)0x7fff001fee1d = t529;
    *(uint8_t*)0x7fff001fee1c = t530;
    *(uint8_t*)0x7fff001fee1b = t531;
    *(uint8_t*)0x7fff001fee1a = t532;
    *(uint8_t*)0x7fff001fee19 = t533;
    *(uint64_t*)0x7fff001fee18 = v7458;

    // 0x14259b181: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7491;

    // 0x14259b189: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7509;

    // 0x14259b193: cmp sil, r13b
    *(bytes<0>*)<sym> = t534;

    // 0x14259b199: cmp r13b, cl
    *(bytes<0>*)<sym> = t535;

    // 0x14259b1bb: mov qword ptr [rdx + rsi], rax
    *(uint64_t*)0x7fff001fec70 = v7581;

    // 0x14259b1d0: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fec70 = v7579;

    // 0x14259b207: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint8_t*)0x7fff001fec78 = 0xff;
    *(uint8_t*)0x7fff001fec77 = 0x79;
    *(uint8_t*)0x7fff001fec76 = 0x17;
    *(uint8_t*)0x7fff001fec75 = 0xfe;
    *(uint8_t*)0x7fff001fec74 = 0x3;
    *(uint8_t*)0x7fff001fec73 = 0x37;
    *(uint8_t*)0x7fff001fec72 = 0x3f;
    *(uint8_t*)0x7fff001fec71 = 0xa8;
    *(uint128_t*)0x7fff001fec70 = 0xffffffffffffffff7917fe03373fa8a6;

    // 0x14259b223: mov qword ptr [rax + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7667;

    // 0x14259b23d: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7699;

    // 0x14259b255: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7730;

    // 0x14259b269: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t536;
    *(uint8_t*)0x7fff001fee06 = t537;
    *(uint8_t*)0x7fff001fee05 = t538;
    *(uint8_t*)0x7fff001fee04 = t539;
    *(uint8_t*)0x7fff001fee03 = t540;
    *(uint8_t*)0x7fff001fee02 = t541;
    *(uint8_t*)0x7fff001fee01 = t542;
    *(uint64_t*)0x7fff001fee00 = v7757;

    // 0x14259b274: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t543;
    *(uint8_t*)0x7fff001fedb6 = t544;
    *(uint8_t*)0x7fff001fedb5 = t545;
    *(uint8_t*)0x7fff001fedb4 = t546;
    *(uint8_t*)0x7fff001fedb3 = t547;
    *(uint8_t*)0x7fff001fedb2 = t548;
    *(uint8_t*)0x7fff001fedb1 = t549;
    *(uint64_t*)0x7fff001fedb0 = v7779;

    // 0x14259b282: movzx ecx, cl
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x14259b2fd: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7719;

    // 0x14259b307: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7981;

    // 0x14259b31d: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = t552;
    *(uint8_t*)0x7fff001fee46 = t553;
    *(uint8_t*)0x7fff001fee45 = t554;
    *(uint8_t*)0x7fff001fee44 = t555;
    *(uint8_t*)0x7fff001fee43 = t556;
    *(uint8_t*)0x7fff001fee42 = t557;
    *(uint8_t*)0x7fff001fee41 = t558;
    *(uint64_t*)0x7fff001fee40 = v8013;

    // 0x14259b320: mov qword ptr [r9 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t559;
    *(uint8_t*)0x7fff001fee4e = t560;
    *(uint8_t*)0x7fff001fee4d = t561;
    *(uint8_t*)0x7fff001fee4c = t562;
    *(uint8_t*)0x7fff001fee4b = t563;
    *(uint8_t*)0x7fff001fee4a = t564;
    *(uint8_t*)0x7fff001fee49 = t565;
    *(uint64_t*)0x7fff001fee48 = v8003;

    // 0x14259b33b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7442;

    // 0x14259b35c: mov qword ptr [r9 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t566;
    *(uint8_t*)0x7fff001fee76 = t567;
    *(uint8_t*)0x7fff001fee75 = t568;
    *(uint8_t*)0x7fff001fee74 = t569;
    *(uint8_t*)0x7fff001fee73 = t570;
    *(uint8_t*)0x7fff001fee72 = t571;
    *(uint8_t*)0x7fff001fee71 = t572;
    *(uint64_t*)0x7fff001fee70 = v8105;

    // 0x14259b364: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t573;
    *(uint8_t*)0x7fff001fee96 = t574;
    *(uint8_t*)0x7fff001fee95 = t575;
    *(uint8_t*)0x7fff001fee94 = t576;
    *(uint8_t*)0x7fff001fee93 = t577;
    *(uint8_t*)0x7fff001fee92 = t578;
    *(uint8_t*)0x7fff001fee91 = t579;
    *(uint64_t*)0x7fff001fee90 = v8124;

    // 0x14259b381: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t580;
    *(uint8_t*)0x7fff001feece = t581;
    *(uint8_t*)0x7fff001feecd = t582;
    *(uint8_t*)0x7fff001feecc = t583;
    *(uint8_t*)0x7fff001feecb = t584;
    *(uint8_t*)0x7fff001feeca = t585;
    *(uint8_t*)0x7fff001feec9 = t586;
    *(uint64_t*)0x7fff001feec8 = v8153;

    // 0x14259b3e5: mov qword ptr [r9 + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = t587;
    *(uint8_t*)0x7fff001feeee = t588;
    *(uint8_t*)0x7fff001feeed = t589;
    *(uint8_t*)0x7fff001feeec = t590;
    *(uint8_t*)0x7fff001feeeb = t591;
    *(uint8_t*)0x7fff001feeea = t592;
    *(uint8_t*)0x7fff001feee9 = t593;
    *(uint64_t*)0x7fff001feee8 = v8262;

    // 0x14259b415: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14259b422: cmp r12, rdx
    *(bytes<0>*)<sym> = v8305;

    // 0x14259b444: mov qword ptr [r9 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t594;
    *(uint8_t*)0x7fff001fef2e = t595;
    *(uint8_t*)0x7fff001fef2d = t596;
    *(uint8_t*)0x7fff001fef2c = t597;
    *(uint8_t*)0x7fff001fef2b = t598;
    *(uint8_t*)0x7fff001fef2a = t599;
    *(uint8_t*)0x7fff001fef29 = t600;
    *(uint64_t*)0x7fff001fef28 = v8396;

    // 0x14259b45c: movzx esi, byte ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t601;

    // 0x14259b4a7: movzx esi, sil
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x14259b4ab: movzx r15d, r15b
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x14259b4af: and r15d, esi
    *(bytes<0>*)<sym> = t606;

    // 0x14259b4b8: movzx esi, al
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x14259b4be: mov eax, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t505;

    // 0x14259b4c4: and r12d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x14259b4d8: mov qword ptr [r9 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t610;
    *(uint8_t*)0x7fff001fef36 = t611;
    *(uint8_t*)0x7fff001fef35 = t612;
    *(uint8_t*)0x7fff001fef34 = t613;
    *(uint8_t*)0x7fff001fef33 = t614;
    *(uint8_t*)0x7fff001fef32 = t615;
    *(uint8_t*)0x7fff001fef31 = t616;
    *(uint64_t*)0x7fff001fef30 = v8554;

    // 0x14259b4f8: mov qword ptr [r9 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t617;
    *(uint8_t*)0x7fff001fef46 = t618;
    *(uint8_t*)0x7fff001fef45 = t619;
    *(uint8_t*)0x7fff001fef44 = t620;
    *(uint8_t*)0x7fff001fef43 = t621;
    *(uint8_t*)0x7fff001fef42 = t622;
    *(uint8_t*)0x7fff001fef41 = t623;
    *(uint64_t*)0x7fff001fef40 = v8589;

    // 0x14259b51a: mov qword ptr [r9 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t624;
    *(uint8_t*)0x7fff001fef96 = t625;
    *(uint8_t*)0x7fff001fef95 = t626;
    *(uint8_t*)0x7fff001fef94 = t627;
    *(uint8_t*)0x7fff001fef93 = t628;
    *(uint8_t*)0x7fff001fef92 = t629;
    *(uint8_t*)0x7fff001fef91 = t630;
    *(uint64_t*)0x7fff001fef90 = v8631;

    // 0x14259b591: mov esi, eax
    *(bytes<0>*)<sym> = t631;

    // 0x14259b5ab: movzx eax, r14b
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x14259b5c4: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t634;
    *(uint8_t*)0x7fff001fefa6 = t635;
    *(uint8_t*)0x7fff001fefa5 = t636;
    *(uint8_t*)0x7fff001fefa4 = t637;
    *(uint8_t*)0x7fff001fefa3 = t638;
    *(uint8_t*)0x7fff001fefa2 = t639;
    *(uint8_t*)0x7fff001fefa1 = t640;
    *(uint64_t*)0x7fff001fefa0 = v8848;

    // 0x14259b5cb: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t641;
    *(uint8_t*)0x7fff001fefae = t642;
    *(uint8_t*)0x7fff001fefad = t643;
    *(uint8_t*)0x7fff001fefac = t644;
    *(uint8_t*)0x7fff001fefab = t645;
    *(uint8_t*)0x7fff001fefaa = t646;
    *(uint8_t*)0x7fff001fefa9 = t647;
    *(uint64_t*)0x7fff001fefa8 = v8856;

    // 0x14259b645: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v8997;

    // 0x14259b6cc: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
    *(uint64_t*)0x7fff001fefd8 = v9130;

    // 0x14259b790: mov qword ptr [r9 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v9332;

    // 0x1403e8118: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403e811d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t662;

    // 0x1403e8125: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403e8129;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t663;
    *(uint8_t*)0x7fff001feff6 = t664;
    *(uint8_t*)0x7fff001feff5 = t665;
    *(uint8_t*)0x7fff001feff4 = t666;
    *(uint8_t*)0x7fff001feff3 = t667;
    *(uint8_t*)0x7fff001feff2 = t668;
    *(uint8_t*)0x7fff001feff1 = t669;
    *(uint64_t*)0x7fff001feff0 = v9471;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t670;
    *(uint8_t*)0x7fff001fefee = t671;
    *(uint8_t*)0x7fff001fefed = t672;
    *(uint8_t*)0x7fff001fefec = t673;
    *(uint8_t*)0x7fff001fefeb = t674;
    *(uint8_t*)0x7fff001fefea = t675;
    *(uint8_t*)0x7fff001fefe9 = t676;
    *(uint64_t*)0x7fff001fefe8 = v9503;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t677;
    *(uint8_t*)0x7fff001fefe6 = t678;
    *(uint8_t*)0x7fff001fefe5 = t679;
    *(uint8_t*)0x7fff001fefe4 = t680;
    *(uint8_t*)0x7fff001fefe3 = t681;
    *(uint8_t*)0x7fff001fefe2 = t682;
    *(uint8_t*)0x7fff001fefe1 = t683;
    *(uint64_t*)0x7fff001fefe0 = v9501;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x76f44b1bc104d59c: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t684;
    *(uint8_t*)0x187bf93ce5080596 = t684;

    // 0x76f44b1bc104d59e: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t685;
    *(uint8_t*)0x187bf93ce5080596 = t685;

    // 0x76f44b1bc104d5a0: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t686;
    *(uint8_t*)0x187bf93ce5080596 = t686;

    // 0x76f44b1bc104d5a2: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t687;
    *(uint8_t*)0x187bf93ce5080596 = t687;

    // 0x76f44b1bc104d5a4: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t688;
    *(uint8_t*)0x187bf93ce5080596 = t688;

    // 0x76f44b1bc104d5a6: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t689;
    *(uint8_t*)0x187bf93ce5080596 = t689;

    // 0x76f44b1bc104d5a8: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t690;
    *(uint8_t*)0x187bf93ce5080596 = t690;

    // 0x76f44b1bc104d5aa: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t691;
    *(uint8_t*)0x187bf93ce5080596 = t691;

    // 0x76f44b1bc104d5ac: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t692;
    *(uint8_t*)0x187bf93ce5080596 = t692;

    // 0x76f44b1bc104d5ae: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t693;
    *(uint8_t*)0x187bf93ce5080596 = t693;

    // 0x76f44b1bc104d5b0: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t694;
    *(uint8_t*)0x187bf93ce5080596 = t694;

    // 0x76f44b1bc104d5b2: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t695;
    *(uint8_t*)0x187bf93ce5080596 = t695;

    // 0x76f44b1bc104d5b4: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t696;
    *(uint8_t*)0x187bf93ce5080596 = t696;

    // 0x76f44b1bc104d5b6: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t697;
    *(uint8_t*)0x187bf93ce5080596 = t697;

    // 0x76f44b1bc104d5b8: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t698;
    *(uint8_t*)0x187bf93ce5080596 = t698;

    // 0x76f44b1bc104d5ba: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t699;
    *(uint8_t*)0x187bf93ce5080596 = t699;

    // 0x76f44b1bc104d5bc: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t700;
    *(uint8_t*)0x187bf93ce5080596 = t700;

    // 0x76f44b1bc104d5be: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t701;
    *(uint8_t*)0x187bf93ce5080596 = t701;

    // 0x76f44b1bc104d5c0: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t702;
    *(uint8_t*)0x187bf93ce5080596 = t702;

    // 0x76f44b1bc104d5c2: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t703;
    *(uint8_t*)0x187bf93ce5080596 = t703;

    // 0x76f44b1bc104d5c4: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t704;
    *(uint8_t*)0x187bf93ce5080596 = t704;

    // 0x76f44b1bc104d5c6: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t705;
    *(uint8_t*)0x187bf93ce5080596 = t705;

    // 0x76f44b1bc104d5c8: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t706;
    *(uint8_t*)0x187bf93ce5080596 = t706;

    // 0x76f44b1bc104d5ca: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t707;
    *(uint8_t*)0x187bf93ce5080596 = t707;

    // 0x76f44b1bc104d5cc: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t708;
    *(uint8_t*)0x187bf93ce5080596 = t708;

    // 0x76f44b1bc104d5ce: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t709;
    *(uint8_t*)0x187bf93ce5080596 = t709;

    // 0x76f44b1bc104d5d0: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t710;
    *(uint8_t*)0x187bf93ce5080596 = t710;

    // 0x76f44b1bc104d5d2: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t711;
    *(uint8_t*)0x187bf93ce5080596 = t711;

    // 0x76f44b1bc104d5d4: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t712;
    *(uint8_t*)0x187bf93ce5080596 = t712;

    // 0x76f44b1bc104d5d6: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t713;
    *(uint8_t*)0x187bf93ce5080596 = t713;

    // 0x76f44b1bc104d5d8: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t714;
    *(uint8_t*)0x187bf93ce5080596 = t714;

    // 0x76f44b1bc104d5da: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t715;
    *(uint8_t*)0x187bf93ce5080596 = t715;

    // 0x76f44b1bc104d5dc: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t716;
    *(uint8_t*)0x187bf93ce5080596 = t716;

    // 0x76f44b1bc104d5de: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t717;
    *(uint8_t*)0x187bf93ce5080596 = t717;

    // 0x76f44b1bc104d5e0: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t718;
    *(uint8_t*)0x187bf93ce5080596 = t718;

    // 0x76f44b1bc104d5e2: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t719;
    *(uint8_t*)0x187bf93ce5080596 = t719;

    // 0x76f44b1bc104d5e4: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t720;
    *(uint8_t*)0x187bf93ce5080596 = t720;

    // 0x76f44b1bc104d5e6: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t721;
    *(uint8_t*)0x187bf93ce5080596 = t721;

    // 0x76f44b1bc104d5e8: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t722;
    *(uint8_t*)0x187bf93ce5080596 = t722;

    // 0x76f44b1bc104d5ea: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t723;
    *(uint8_t*)0x187bf93ce5080596 = t723;

    // 0x76f44b1bc104d5ec: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t724;
    *(uint8_t*)0x187bf93ce5080596 = t724;

    // 0x76f44b1bc104d5ee: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t725;
    *(uint8_t*)0x187bf93ce5080596 = t725;

    // 0x76f44b1bc104d5f0: add byte ptr [rax], al
    *(uint8_t*)0x187bf93ce5080596 = t726;
    *(uint8_t*)0x187bf93ce5080596 = t726;
```
