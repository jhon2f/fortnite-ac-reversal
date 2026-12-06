# Devirtualized pseudocode — chain driver_140439767

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140439767` |
| seed | `0x567d4c5c0e8a31b4` |
| insns_emulated | `4000` |
| expected_insns | `1434` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1390` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1340 |
| raw mem_writes | 6419 |
| stmts after lifting | 2831 |
| constant-only writes before fold | 1424 |
| constant-only writes after fold  | 1424 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 819 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1392
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x1)
    t2 = zext<?>(v2965)
    t3 = concat(extract<63:8>(v2966), 0x1)
    t4 = (v4151 - v4026)
    t5 = (v4153 + v4144)
    t6 = (v4169 + v4161)
    t7 = (v5384 & v5369)
    t8 = (v5411 >> 0x1a)
    t9 = (v5413 & v5369)
   t10 = (v5543 >> 0x34)
   t11 = (v5529 & v5638)
   t12 = (v5654 >> 0x27)
   t13 = (v5510 >> 0x26)
   t14 = zext<?>(v5757)
   t15 = (v5531 & v5638)
   t16 = (v5789 << 0x27)
   t17 = (v5797 | v5774)
   t18 = (v5832 - v5804)
   t19 = (v5824 + v5834)
   t20 = (v5863 + v5834)
   t21 = (v5892 + v5884)
   t22 = (v5937 ^ v5933)
   t23 = (v5939 * v5933)
   t24 = (v5950 >> 0x3c)
   t25 = (v5959 >> 0x20)
   t26 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t27 = (v5968 ^ v5946)
   t28 = (v5986 ^ v5984)
   t29 = (v5988 * v5984)
   t30 = (v5999 >> 0x3c)
   t31 = (v6008 >> 0x20)
   t32 = (v6010 >> (zext<64>(extract<7:0>(v6001)) & 0x3f))
   t33 = (v5982 * v5933)
   t34 = (v6017 ^ v5995)
   t35 = (v6028 * v5984)
   t36 = (v6041 ^ v6039)
   t37 = (v6043 * v6039)
   t38 = (v6054 >> 0x3c)
   t39 = (v6063 >> 0x20)
   t40 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
   t41 = (v6072 ^ v6050)
   t42 = (v6079 * v6039)
   t43 = (v6086 ^ v6035)
   t44 = (v6097 ^ v6090)
   t45 = (v6108 ^ v6106)
   t46 = (v6110 * v6106)
   t47 = (v6121 >> 0x3c)
   t48 = (v6130 >> 0x20)
   t49 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
   t50 = (v6139 ^ v6117)
   t51 = (v6146 * v6106)
   t52 = (v6153 ^ v6035)
   t53 = (v6164 ^ v6157)
   t54 = (v6024 ^ v6035)
   t55 = (v6191 + v6173)
   t56 = (v6166 | v6099)
   t57 = concat(0x0, ((v6213 == 1) ? 0x1 : 0x0))
   t58 = (v6219 ^ v6217)
   t59 = (v6221 * v6217)
   t60 = (v6232 >> 0x3c)
   t61 = (v6241 >> 0x20)
   t62 = (v6243 >> (zext<64>(extract<7:0>(v6234)) & 0x3f))
   t63 = (v6250 ^ v6228)
   t64 = (v6257 * v6217)
   t65 = (v6264 ^ v6035)
   t66 = concat(0x0, ((v6283 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v6289)
   t68 = (v6314 ^ v6310)
   t69 = (v6316 * v6310)
   t70 = (v6327 >> 0x3c)
   t71 = (v6336 >> 0x20)
   t72 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t73 = (v6345 ^ v6323)
   t74 = (v6361 ^ v6359)
   t75 = (v6363 * v6359)
   t76 = (v6374 >> 0x3c)
   t77 = (v6383 >> 0x20)
   t78 = (v6385 >> (zext<64>(extract<7:0>(v6376)) & 0x3f))
   t79 = (v6352 * v6310)
   t80 = (v6392 ^ v6370)
   t81 = (v6403 * v6359)
   t82 = (v6410 ^ v6399)
   t83 = (v6423 ^ v6421)
   t84 = (v6427 * v6421)
   t85 = (v6438 >> 0x3c)
   t86 = (v6447 >> 0x20)
   t87 = (v6449 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
   t88 = (v6463 ^ v6414)
   t89 = (v6456 ^ v6434)
   t90 = (v6472 * v6421)
   t91 = (v6479 ^ v6399)
   t92 = (v6490 ^ v6483)
   t93 = (v6193 * v6297)
   t94 = (v6525 - v6499)
   t95 = (v6492 | v6465)
   t96 = concat(0x0, ((v6544 == 1) ? 0x1 : 0x0))
   t97 = (v6550 ^ v6548)
   t98 = (v6552 * v6548)
   t99 = (v6563 >> 0x3c)
  t100 = (v6572 >> 0x20)
  t101 = (v6574 >> (zext<64>(extract<7:0>(v6565)) & 0x3f))
  t102 = (v6581 ^ v6559)
  t103 = (v6588 * v6548)
  t104 = (v6595 ^ v6399)
  t105 = concat(0x0, ((v6630 == 1) ? 0x1 : 0x0))
  t106 = (v6640 ^ v6638)
  t107 = (v6642 * v6638)
  t108 = (v6653 >> 0x3c)
  t109 = (v6662 >> 0x20)
  t110 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
  t111 = (v6671 ^ v6649)
  t112 = (v6696 * v6638)
  t113 = (v6703 ^ v6399)
  t114 = (v6707 - v6714)
  t115 = (v6730 + v6722)
  t116 = (v6744 ^ v6740)
  t117 = (v6746 * v6740)
  t118 = (v6757 >> 0x3c)
  t119 = (v6766 >> 0x20)
  t120 = (v6768 >> (zext<64>(extract<7:0>(v6759)) & 0x3f))
  t121 = (v6775 ^ v6753)
  t122 = (v6794 * v6740)
  t123 = (v6807 ^ v6805)
  t124 = (v6809 * v6805)
  t125 = (v6820 >> 0x3c)
  t126 = (v6829 >> 0x20)
  t127 = (v6831 >> (zext<64>(extract<7:0>(v6822)) & 0x3f))
  t128 = (v6838 ^ v6816)
  t129 = (v6845 * v6805)
  t130 = (v6801 ^ v6852)
  t131 = (v6865 ^ v6863)
  t132 = (v6869 * v6863)
  t133 = (v6880 >> 0x3c)
  t134 = (v6889 >> 0x20)
  t135 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t136 = (v6905 ^ v6856)
  t137 = (v6898 ^ v6876)
  t138 = (v6914 * v6863)
  t139 = (v6921 ^ v6852)
  t140 = (v6932 ^ v6925)
  t141 = (v6934 | v6907)
  t142 = (v6950 ^ v6948)
  t143 = (v6952 * v6948)
  t144 = (v6963 >> 0x3c)
  t145 = (v6972 >> 0x20)
  t146 = (v6974 >> (zext<64>(extract<7:0>(v6965)) & 0x3f))
  t147 = (v6981 ^ v6959)
  t148 = (v6988 * v6948)
  t149 = (v6995 ^ v6852)
  t150 = (v7006 ^ v6999)
  t151 = (v7041 - v6786)
  t152 = (v7008 | v6941)
  t153 = concat(0x0, ((v7080 == 1) ? 0x1 : 0x0))
  t154 = (v7090 ^ v7088)
  t155 = (v7092 * v7088)
  t156 = (v7103 >> 0x3c)
  t157 = (v7112 >> 0x20)
  t158 = (v7114 >> (zext<64>(extract<7:0>(v7105)) & 0x3f))
  t159 = (v7121 ^ v7099)
  t160 = (v7135 * v7088)
  t161 = (v7142 ^ v6852)
  t162 = (v7164 - v6786)
  t163 = (v7224 + v7174)
  t164 = (v7491 - v7483)
  t165 = (v7548 - v7540)
  t166 = (v6786 + v3524)
  t167 = (v7590 + v7582)
  t168 = (v7623 * v7625)
  t169 = (v7631 * v7625)
  t170 = (v7625 - v7637)
  t171 = (v7673 * v7639)
  t172 = (v7675 + v7637)
  t173 = (v7666 - v7679)
  t174 = (v7639 - v7693)
  t175 = (v7627 - v7679)
  t176 = (v7742 - v7679)
  t177 = (v7633 - v7679)
  t178 = concat(extract<63:8>(v7903), 0xf2)
  t179 = (v7984 - v7982)
  t180 = concat(extract<63:8>(v7903), 0xf3)
  t181 = concat(0x6000000004, ((v7080 == 0) ? 0x1 : 0x0))
  t182 = concat(0x6000000004, (((v7080 == 0) ? 0x1 : 0x0) | 0x1))
  t183 = concat(0x6000000004, ((((v7080 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3))
  t184 = zext<?>(v8187)
  t185 = (v8197 - v8199)
  t186 = (v8201 * v8190)
  t187 = (v8209 + v8199)
  t188 = (v8241 * v8190)
  t189 = (v8245 + v2798)
  t190 = zext<?>(v8285)
  t191 = zext<?>(v8293)
  t192 = zext<?>(v8305)
  t193 = (v8023 + v7982)
  t194 = (v8333 - v8279)
  t195 = (v8335 * v8190)
  t196 = (v8343 + v8279)
  t197 = zext<?>(v8366)
  t198 = zext<?>(v8371)
  t199 = zext<?>(v8379)
  t200 = zext<?>(v8389)
  t201 = (v8408 >> 0x16)
  t202 = zext<?>(v8417)
  t203 = zext<?>(v8420)
  t204 = zext<?>(v8428)
  t205 = zext<?>(v8431)
  t206 = concat(0x0, (((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((~(v8465) & ~(v8469)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v8473)
  t209 = zext<?>(v8484)
  t210 = zext<?>(v8492)
  t211 = zext<?>(v8501)
  t212 = zext<?>(v8510)
  t213 = (v8502 << 0x16)
  t214 = (v8390 | v8518)
  t215 = (v8541 >> 0x2c)
  t216 = zext<?>(v8552)
  t217 = concat(0x0, (((~(v8569) & ~(v8573)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8577)
  t219 = concat(0x0, ((v8598 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8602)
  t221 = zext<?>(v8610)
  t222 = concat(0x0, (((~(v8627) & ~(v8631)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v8669)
  t224 = zext<?>(v8678)
  t225 = concat(0x0, ((v8699 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v8703)
  t227 = zext<?>(v8711)
  t228 = zext<?>(v8719)
  t229 = zext<?>(v8728)
  t230 = zext<?>(v8737)
  t231 = zext<?>(v8746)
  t232 = (v8525 & v8755)
  t233 = (v8747 << 0x2c)
  t234 = (v8757 | v8764)
  t235 = (v8780 - v8771)
  t236 = (v8790 + v8771)
  t237 = (v8802 * v8778)
  t238 = (v8804 - v8794)
  t239 = zext<?>(v8824)
  t240 = zext<?>(v8829)
  t241 = zext<?>(v8839)
  t242 = zext<?>(v8847)
  t243 = (v8855 >> 0x1c)
  t244 = zext<?>(v8864)
  t245 = zext<?>(v8867)
  t246 = zext<?>(v8886)
  t247 = zext<?>(v8889)
  t248 = concat(0x0, (((~(v8906) & ~(v8910)) == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((~(v8923) & ~(v8927)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v8931)
  t251 = zext<?>(v8942)
  t252 = zext<?>(v8950)
  t253 = zext<?>(v8959)
  t254 = zext<?>(v8968)
  t255 = (v8960 << 0x1c)
  t256 = (v8848 | v8976)
  t257 = (v8822 >> 0x38)
  t258 = concat(0x0, (0xb0 | extract<7:0>(v8997)))
  t259 = concat(extract<63:8>(v8868), (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v9023)
  t261 = concat(extract<63:8>(v9024), ((v9037 == 1) ? 0x1 : 0x0))
  t262 = concat(0x0, ((((~(v8906) & ~(v8910)) == 1) ? 0x1 : 0x0) & ((v9037 == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, (((((~(v8906) & ~(v8910)) == 1) ? 0x1 : 0x0) & ((v9037 == 1) ? 0x1 : 0x0)) | (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0)))
  t264 = concat(extract<63:8>(v9024), (((~(v9057) & ~(v9061)) == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v9158)
  t266 = zext<?>(v9167)
  t267 = concat(extract<63:8>(v9168), ((v9181 == 1) ? 0x1 : 0x0))
  t268 = concat(0x0, (0xb0 + extract<7:0>(v8997)))
  t269 = concat(0x0, ((0xb0 + extract<7:0>(v8997)) + (((((~(v8906) & ~(v8910)) == 1) ? 0x1 : 0x0) & ((v9037 == 1) ? 0x1 : 0x0)) | (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))))
  t270 = concat(0x0, ((((~(v8923) & ~(v8927)) == 1) ? 0x1 : 0x0) & ((v9181 == 1) ? 0x1 : 0x0)))
  t271 = concat(0x0, (((((~(v8923) & ~(v8927)) == 1) ? 0x1 : 0x0) & ((v9181 == 1) ? 0x1 : 0x0)) | (((~(v9057) & ~(v9061)) == 1) ? 0x1 : 0x0)))
  t272 = concat(0x0, ((((((~(v8923) & ~(v8927)) == 1) ? 0x1 : 0x0) & ((v9181 == 1) ? 0x1 : 0x0)) | (((~(v9057) & ~(v9061)) == 1) ? 0x1 : 0x0)) + (0xb0 | extract<7:0>(v8997))))
  t273 = concat(0x0, (((0xb0 + extract<7:0>(v8997)) + (((((~(v8906) & ~(v8910)) == 1) ? 0x1 : 0x0) & ((v9037 == 1) ? 0x1 : 0x0)) | (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))) - ((((((~(v8923) & ~(v8927)) == 1) ? 0x1 : 0x0) & ((v9181 == 1) ? 0x1 : 0x0)) | (((~(v9057) & ~(v9061)) == 1) ? 0x1 : 0x0)) + (0xb0 | extract<7:0>(v8997)))))
  t274 = (v9231 & v8983)
  t275 = zext<?>(v9241)
  t276 = (v9242 << 0x38)
  t277 = (v9233 - v8794)
  t278 = (v9251 + v9244)
  t279 = (v9267 * v8808)
  t280 = (v9269 - v8794)
  t281 = -(v9352)
  t282 = (v9362 * v9364)
  t283 = (v9352 + v9366)
  t284 = (v9378 - v9370)
  t285 = (v9354 - v9394)
  t286 = -(v9370)
  t287 = (v9507 - v9509)
  t288 = (v9509 + v9519)
  t289 = -(v9519)
  t290 = (v9555 + v9553)
  t291 = (v9576 - v9557)
  t292 = (v9586 + v9578)
  t293 = (v9611 * v9364)
  t294 = (v9617 + v9613)
  t295 = (v9662 + v9654)
  t296 = (v9717 - v9719)
  t297 = (v9721 * v9729)
  t298 = (v9731 + v9719)
  t299 = (v9754 - v9756)
  t300 = (v9758 * v9729)
  t301 = (v9766 + v9756)
  t302 = (v9789 - v9791)
  t303 = (v9793 * v9729)
  t304 = (v9801 + v9791)
  t305 = (v9826 - v9824)
  t306 = (v9836 * v9364)
  t307 = (v9824 + v9838)
  t308 = (v9551 - v9842)
  t309 = (v9828 - v9838)
  t310 = (v9977 - v9969)
  t311 = (v9995 + v9987)
  t312 = (v10060 + v7146)
  t313 = (v10115 * v9364)
  t314 = (v10129 + v10121)
  t315 = (v10151 + v10143)
  t316 = (v10117 + v10076)
  t317 = (v10213 + v10205)
  t318 = (v10215 + v7604)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<31:0>(v2921)
  t404 = extract<63:56>(v3537)
  t405 = extract<55:48>(v3537)
  t406 = extract<47:40>(v3537)
  t407 = extract<39:32>(v3537)
  t408 = extract<31:24>(v3537)
  t409 = extract<23:16>(v3537)
  t410 = extract<15:8>(v3537)
  t411 = extract<63:56>(v3550)
  t412 = extract<55:48>(v3550)
  t413 = extract<47:40>(v3550)
  t414 = extract<39:32>(v3550)
  t415 = extract<31:24>(v3550)
  t416 = extract<23:16>(v3550)
  t417 = extract<15:8>(v3550)
  t418 = extract<63:56>(v3576)
  t419 = extract<55:48>(v3576)
  t420 = extract<47:40>(v3576)
  t421 = extract<39:32>(v3576)
  t422 = extract<31:24>(v3576)
  t423 = extract<23:16>(v3576)
  t424 = extract<15:8>(v3576)
  t425 = extract<63:56>(v3589)
  t426 = extract<55:48>(v3589)
  t427 = extract<47:40>(v3589)
  t428 = extract<39:32>(v3589)
  t429 = extract<31:24>(v3589)
  t430 = extract<23:16>(v3589)
  t431 = extract<15:8>(v3589)
  t432 = extract<63:56>(v3615)
  t433 = extract<55:48>(v3615)
  t434 = extract<47:40>(v3615)
  t435 = extract<39:32>(v3615)
  t436 = extract<31:24>(v3615)
  t437 = extract<23:16>(v3615)
  t438 = extract<15:8>(v3615)
  t439 = extract<63:56>(v3628)
  t440 = extract<55:48>(v3628)
  t441 = extract<47:40>(v3628)
  t442 = extract<39:32>(v3628)
  t443 = extract<31:24>(v3628)
  t444 = extract<23:16>(v3628)
  t445 = extract<15:8>(v3628)
  t446 = extract<63:56>(v3641)
  t447 = extract<55:48>(v3641)
  t448 = extract<47:40>(v3641)
  t449 = extract<39:32>(v3641)
  t450 = extract<31:24>(v3641)
  t451 = extract<23:16>(v3641)
  t452 = extract<15:8>(v3641)
  t453 = extract<63:56>(v3654)
  t454 = extract<55:48>(v3654)
  t455 = extract<47:40>(v3654)
  t456 = extract<39:32>(v3654)
  t457 = extract<31:24>(v3654)
  t458 = extract<23:16>(v3654)
  t459 = extract<15:8>(v3654)
  t460 = extract<63:56>(v3667)
  t461 = extract<55:48>(v3667)
  t462 = extract<47:40>(v3667)
  t463 = extract<39:32>(v3667)
  t464 = extract<31:24>(v3667)
  t465 = extract<23:16>(v3667)
  t466 = extract<15:8>(v3667)
  t467 = extract<63:56>(v3680)
  t468 = extract<55:48>(v3680)
  t469 = extract<47:40>(v3680)
  t470 = extract<39:32>(v3680)
  t471 = extract<31:24>(v3680)
  t472 = extract<23:16>(v3680)
  t473 = extract<15:8>(v3680)
  t474 = extract<63:56>(v3693)
  t475 = extract<55:48>(v3693)
  t476 = extract<47:40>(v3693)
  t477 = extract<39:32>(v3693)
  t478 = extract<31:24>(v3693)
  t479 = extract<23:16>(v3693)
  t480 = extract<15:8>(v3693)
  t481 = (extract<31:0>(v5656) + zext<?>(v5751))
  t482 = extract<63:56>(v5804)
  t483 = extract<55:48>(v5804)
  t484 = extract<47:40>(v5804)
  t485 = extract<39:32>(v5804)
  t486 = extract<31:24>(v5804)
  t487 = extract<23:16>(v5804)
  t488 = extract<15:8>(v5804)
  t489 = extract<63:56>(v5914)
  t490 = extract<55:48>(v5914)
  t491 = extract<47:40>(v5914)
  t492 = extract<39:32>(v5914)
  t493 = extract<31:24>(v5914)
  t494 = extract<23:16>(v5914)
  t495 = extract<15:8>(v5914)
  t496 = extract<63:56>(v6173)
  t497 = extract<55:48>(v6173)
  t498 = extract<47:40>(v6173)
  t499 = extract<39:32>(v6173)
  t500 = extract<31:24>(v6173)
  t501 = extract<23:16>(v6173)
  t502 = extract<15:8>(v6173)
  t503 = (v6268 - v6275)
  t504 = (extract<31:0>(v6287) & extract<31:0>(v6215))
  t505 = extract<63:56>(v6290)
  t506 = extract<55:48>(v6290)
  t507 = extract<47:40>(v6290)
  t508 = extract<39:32>(v6290)
  t509 = extract<31:24>(v6289)
  t510 = extract<23:16>(v6289)
  t511 = extract<15:8>(v6289)
  t512 = (v6608 - v6615)
  t513 = ((v7080 == 0) ? 0x1 : 0x0)
  t514 = extract<63:56>(v7146)
  t515 = extract<55:48>(v7146)
  t516 = extract<47:40>(v7146)
  t517 = extract<39:32>(v7146)
  t518 = extract<31:24>(v7146)
  t519 = extract<23:16>(v7146)
  t520 = extract<15:8>(v7146)
  t521 = extract<63:56>(v7604)
  t522 = extract<55:48>(v7604)
  t523 = extract<47:40>(v7604)
  t524 = extract<39:32>(v7604)
  t525 = extract<31:24>(v7604)
  t526 = extract<23:16>(v7604)
  t527 = extract<15:8>(v7604)
  t528 = extract<63:56>(v7903)
  t529 = extract<55:48>(v7903)
  t530 = extract<47:40>(v7903)
  t531 = extract<39:32>(v7903)
  t532 = extract<31:24>(v7903)
  t533 = extract<23:16>(v7903)
  t534 = extract<15:8>(v7903)
  t535 = ((((v7080 == 0) ? 0x1 : 0x0) | 0x1) & 0xf3)
  t536 = zext<?>(v8186)
  t537 = extract<63:56>(v8213)
  t538 = extract<55:48>(v8213)
  t539 = extract<47:40>(v8213)
  t540 = extract<39:32>(v8213)
  t541 = extract<31:24>(v8213)
  t542 = extract<23:16>(v8213)
  t543 = extract<15:8>(v8213)
  t544 = extract<63:56>(v8190)
  t545 = extract<55:48>(v8190)
  t546 = extract<47:40>(v8190)
  t547 = extract<39:32>(v8190)
  t548 = extract<31:24>(v8187)
  t549 = extract<23:16>(v8187)
  t550 = extract<15:8>(v8187)
  t551 = extract<63:56>(v8260)
  t552 = extract<55:48>(v8260)
  t553 = extract<47:40>(v8260)
  t554 = extract<39:32>(v8260)
  t555 = extract<31:24>(v8260)
  t556 = extract<23:16>(v8260)
  t557 = extract<15:8>(v8260)
  t558 = (0xe3468d8a | extract<31:0>(v8283))
  t559 = extract<31:0>((v7520 + v8283))
  t560 = extract<31:24>((v7520 + v8283))
  t561 = extract<23:16>((v7520 + v8283))
  t562 = extract<15:8>((v7520 + v8283))
  t563 = extract<7:0>((v7520 + v8283))
  t564 = (v8293 - v8285)
  t565 = extract<63:56>(v8314)
  t566 = extract<55:48>(v8314)
  t567 = extract<47:40>(v8314)
  t568 = extract<39:32>(v8314)
  t569 = extract<31:24>(v8314)
  t570 = extract<23:16>(v8314)
  t571 = extract<15:8>(v8314)
  t572 = extract<63:56>(v8347)
  t573 = extract<55:48>(v8347)
  t574 = extract<47:40>(v8347)
  t575 = extract<39:32>(v8347)
  t576 = extract<31:24>(v8347)
  t577 = extract<23:16>(v8347)
  t578 = extract<15:8>(v8347)
  t579 = extract<31:0>(v8283)
  t580 = (v8366 & 0x3fffff)
  t581 = (v8293 & 0x3fffff)
  t582 = (v8305 & 0x3fffff)
  t583 = extract<31:0>(v8410)
  t584 = (v8417 & 0x3fffff)
  t585 = extract<31:0>((v8401 + v8410))
  t586 = (extract<31:0>(v8410) | 0x6a70538d)
  t587 = (v8371 - v8379)
  t588 = (v8389 - v8379)
  t589 = (v8428 + extract<31:0>(v8454))
  t590 = (v8473 & 0x3fffff)
  t591 = (v8473 - v8431)
  t592 = (v8492 - extract<31:0>(v8471))
  t593 = (0x3fffff & v8501)
  t594 = (0xb01a9 | extract<31:0>(v8543))
  t595 = (v8420 - v8484)
  t596 = (0x6a70538d + extract<31:0>(v8454))
  t597 = (v8577 & 0x3fffff)
  t598 = (extract<31:0>(v8600) & extract<31:0>(v8454))
  t599 = (v8602 | extract<31:0>(v8575))
  t600 = (v8510 - v8484)
  t601 = extract<63:56>(v8656)
  t602 = extract<55:48>(v8656)
  t603 = extract<47:40>(v8656)
  t604 = extract<39:32>(v8656)
  t605 = extract<31:24>(v8656)
  t606 = extract<23:16>(v8656)
  t607 = extract<15:8>(v8656)
  t608 = (v8431 + extract<31:0>(v8471))
  t609 = -(v8669)
  t610 = (v8678 & 0x3fffff)
  t611 = (extract<31:0>(v8701) & extract<31:0>(v8471))
  t612 = (v8703 | extract<31:0>(v8650))
  t613 = (v8711 + v8552)
  t614 = (0xb01a9 + extract<31:0>(v8543))
  t615 = (v8728 + v8610)
  t616 = (v8737 - v8719)
  t617 = extract<31:0>(v8822)
  t618 = (v8824 & 0xfffffff)
  t619 = (v8293 & 0xfffffff)
  t620 = (v8305 & 0xfffffff)
  t621 = extract<31:0>(v8857)
  t622 = (v8864 & 0xfffffff)
  t623 = extract<31:0>((v8879 + v8857))
  t624 = (extract<31:0>(v8857) | 0x1a9c14e)
  t625 = (v8829 - v8839)
  t626 = (v8847 - v8839)
  t627 = (v8886 + extract<31:0>(v8912))
  t628 = (v8931 & 0xfffffff)
  t629 = (v8931 - v8889)
  t630 = (v8950 - extract<31:0>(v8929))
  t631 = (0xfffffff & v8959)
  t632 = (v8867 - v8942)
  t633 = (0x1a9c14e + extract<31:0>(v8912))
  t634 = (v9023 & 0xfffffff)
  t635 = (v8968 - v8942)
  t636 = extract<63:56>(v9065)
  t637 = extract<55:48>(v9065)
  t638 = extract<47:40>(v9065)
  t639 = extract<39:32>(v9065)
  t640 = extract<31:24>(v9065)
  t641 = extract<23:16>(v9065)
  t642 = extract<15:8>(v9065)
  t643 = extract<63:56>(v9078)
  t644 = extract<55:48>(v9078)
  t645 = extract<47:40>(v9078)
  t646 = extract<39:32>(v9078)
  t647 = extract<31:24>(v9078)
  t648 = extract<23:16>(v9078)
  t649 = extract<15:8>(v9078)
  t650 = extract<63:56>(v9091)
  t651 = extract<55:48>(v9091)
  t652 = extract<47:40>(v9091)
  t653 = extract<39:32>(v9091)
  t654 = extract<31:24>(v9091)
  t655 = extract<23:16>(v9091)
  t656 = extract<15:8>(v9091)
  t657 = extract<63:56>(v9117)
  t658 = extract<55:48>(v9117)
  t659 = extract<47:40>(v9117)
  t660 = extract<39:32>(v9117)
  t661 = extract<31:24>(v9117)
  t662 = extract<23:16>(v9117)
  t663 = extract<15:8>(v9117)
  t664 = extract<63:56>(v9130)
  t665 = extract<55:48>(v9130)
  t666 = extract<47:40>(v9130)
  t667 = extract<39:32>(v9130)
  t668 = extract<31:24>(v9130)
  t669 = extract<23:16>(v9130)
  t670 = extract<15:8>(v9130)
  t671 = extract<63:56>(v9143)
  t672 = extract<55:48>(v9143)
  t673 = extract<47:40>(v9143)
  t674 = extract<39:32>(v9143)
  t675 = extract<31:24>(v9143)
  t676 = extract<23:16>(v9143)
  t677 = extract<15:8>(v9143)
  t678 = (v8889 + extract<31:0>(v8929))
  t679 = -(v9158)
  t680 = (v9167 & 0xfffffff)
  t681 = (((0xb0 + extract<7:0>(v8997)) + (((((~(v8906) & ~(v8910)) == 1) ? 0x1 : 0x0) & ((v9037 == 1) ? 0x1 : 0x0)) | (((~(v9015) & ~(v9019)) == 1) ? 0x1 : 0x0))) - ((((((~(v8923) & ~(v8927)) == 1) ? 0x1 : 0x0) & ((v9181 == 1) ? 0x1 : 0x0)) | (((~(v9057) & ~(v9061)) == 1) ? 0x1 : 0x0)) + (0xb0 | extract<7:0>(v8997))))
  t682 = zext<?>(v9240)
  t683 = extract<63:56>(v9325)
  t684 = extract<55:48>(v9325)
  t685 = extract<47:40>(v9325)
  t686 = extract<39:32>(v9325)
  t687 = extract<31:24>(v9325)
  t688 = extract<23:16>(v9325)
  t689 = extract<15:8>(v9325)
  t690 = extract<63:56>(v9486)
  t691 = extract<55:48>(v9486)
  t692 = extract<47:40>(v9486)
  t693 = extract<39:32>(v9486)
  t694 = extract<31:24>(v9486)
  t695 = extract<23:16>(v9486)
  t696 = extract<15:8>(v9486)
  t697 = extract<63:56>(v9557)
  t698 = extract<55:48>(v9557)
  t699 = extract<47:40>(v9557)
  t700 = extract<39:32>(v9557)
  t701 = extract<31:24>(v9557)
  t702 = extract<23:16>(v9557)
  t703 = extract<15:8>(v9557)
  t704 = extract<63:56>(v9696)
  t705 = extract<55:48>(v9696)
  t706 = extract<47:40>(v9696)
  t707 = extract<39:32>(v9696)
  t708 = extract<31:24>(v9696)
  t709 = extract<23:16>(v9696)
  t710 = extract<15:8>(v9696)
  t711 = extract<63:56>(v9735)
  t712 = extract<55:48>(v9735)
  t713 = extract<47:40>(v9735)
  t714 = extract<39:32>(v9735)
  t715 = extract<31:24>(v9735)
  t716 = extract<23:16>(v9735)
  t717 = extract<15:8>(v9735)
  t718 = extract<63:56>(v9770)
  t719 = extract<55:48>(v9770)
  t720 = extract<47:40>(v9770)
  t721 = extract<39:32>(v9770)
  t722 = extract<31:24>(v9770)
  t723 = extract<23:16>(v9770)
  t724 = extract<15:8>(v9770)
  t725 = extract<63:56>(v9805)
  t726 = extract<55:48>(v9805)
  t727 = extract<47:40>(v9805)
  t728 = extract<39:32>(v9805)
  t729 = extract<31:24>(v9805)
  t730 = extract<23:16>(v9805)
  t731 = extract<15:8>(v9805)
  t732 = extract<63:56>(v9948)
  t733 = extract<55:48>(v9948)
  t734 = extract<47:40>(v9948)
  t735 = extract<39:32>(v9948)
  t736 = extract<31:24>(v9948)
  t737 = extract<23:16>(v9948)
  t738 = extract<15:8>(v9948)
  t739 = extract<63:56>(v10009)
  t740 = extract<55:48>(v10009)
  t741 = extract<47:40>(v10009)
  t742 = extract<39:32>(v10009)
  t743 = extract<31:24>(v10009)
  t744 = extract<23:16>(v10009)
  t745 = extract<15:8>(v10009)
  t746 = extract<7:0>(v10289)
  t747 = (0x2 * extract<7:0>(v10289))
  t748 = (0x3 * extract<7:0>(v10289))
  t749 = (0x4 * extract<7:0>(v10289))
  t750 = (0x5 * extract<7:0>(v10289))
  t751 = (0x6 * extract<7:0>(v10289))
  t752 = (0x7 * extract<7:0>(v10289))
  t753 = (0x8 * extract<7:0>(v10289))
  t754 = (0x9 * extract<7:0>(v10289))
  t755 = (0xa * extract<7:0>(v10289))
  t756 = (0xb * extract<7:0>(v10289))
  t757 = (0xc * extract<7:0>(v10289))
  t758 = (0xd * extract<7:0>(v10289))
  t759 = (0xe * extract<7:0>(v10289))
  t760 = (0xf * extract<7:0>(v10289))
  t761 = (0x10 * extract<7:0>(v10289))
  t762 = (0x11 * extract<7:0>(v10289))
  t763 = (0x12 * extract<7:0>(v10289))
  t764 = (0x13 * extract<7:0>(v10289))
  t765 = (0x14 * extract<7:0>(v10289))
  t766 = (0x15 * extract<7:0>(v10289))
  t767 = (0x16 * extract<7:0>(v10289))
  t768 = (0x17 * extract<7:0>(v10289))
  t769 = (0x18 * extract<7:0>(v10289))
  t770 = (0x19 * extract<7:0>(v10289))
  t771 = (0x1a * extract<7:0>(v10289))
  t772 = (0x1b * extract<7:0>(v10289))
  t773 = (0x1c * extract<7:0>(v10289))
  t774 = (0x1d * extract<7:0>(v10289))
  t775 = (0x1e * extract<7:0>(v10289))
  t776 = (0x1f * extract<7:0>(v10289))
  t777 = (0x20 * extract<7:0>(v10289))
  t778 = (0x21 * extract<7:0>(v10289))
  t779 = (0x22 * extract<7:0>(v10289))
  t780 = (0x23 * extract<7:0>(v10289))
  t781 = (0x24 * extract<7:0>(v10289))
  t782 = (0x25 * extract<7:0>(v10289))
  t783 = (0x26 * extract<7:0>(v10289))
  t784 = (0x27 * extract<7:0>(v10289))
  t785 = (0x28 * extract<7:0>(v10289))
  t786 = (0x29 * extract<7:0>(v10289))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141601b5e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14250d938: mov rbp, rsp
    rbp = v2770;

    // 0x14250d942: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14250d94a: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14250d964: mov rdi, rax
    rdi = v2798;

    // 0x14250d99e: mov r8, rdx
    r8 = v2866;

    // 0x14250d9c8: setb sil
    rsi = t1;

    // 0x14250d9da: mov rax, r9
    rax = v2792;

    // 0x14250d9e8: mov rcx, rax
    rcx = v2937;

    // 0x14250d9fb: mov ecx, esi
    rcx = t2;

    // 0x14250d9fd: or cl, r8b
    rcx = t3;

    // 0x14250da03: imul rdx, rcx
    rdx = v2957;

    // 0x14250da38: mov rdx, rax
    rdx = v2937;

    // 0x14250da4b: imul rsi, rcx
    rsi = v3048;

    // 0x14250da66: mov rdx, rax
    rdx = v2937;

    // 0x14250da79: imul rsi, rcx
    rsi = v3108;

    // 0x14250da90: mov rdx, rax
    rdx = v2937;

    // 0x14250daa3: imul rsi, rcx
    rsi = v3157;

    // 0x14250daca: imul rdx, rcx
    rdx = v3204;

    // 0x14250daff: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14250db07: mov rax, rcx
    rax = v3287;

    // 0x14250db0a: mov rdx, rcx
    rdx = v3287;

    // 0x14250db3f: mov rsi, rax
    rsi = v3347;

    // 0x14250db42: mov rdi, rdx
    rdi = v3348;

    // 0x14250db4f: mov rax, rcx
    rax = v3338;

    // 0x14250db55: mov r8, rdx
    r8 = v3361;

    // 0x14250db5b: add rax, rsi
    rax = v3352;

    // 0x14250db67: mov r10, r12
    r10 = v2673;

    // 0x14250db91: mov rcx, rax
    rcx = v3375;

    // 0x14250dba0: mov rdi, rax
    rdi = v3375;

    // 0x14250dbbd: mov r9, qword ptr [r10]
    r9 = v2710;

    // 0x14250dbc7: mov r9, qword ptr [r10 + 8]
    r9 = v2048;

    // 0x14250dbd2: mov r9, qword ptr [r10 + 0x30]
    r9 = v2050;

    // 0x14250dbe5: mov r9, qword ptr [r10 + 0x50]
    r9 = v2054;

    // 0x14250dbed: mov r9, qword ptr [r10 + 0x88]
    r9 = v2058;

    // 0x14250dbfb: mov r9, qword ptr [r10 + 0xc0]
    r9 = v2390;

    // 0x14250dc09: mov r9, qword ptr [r10 + 0xe8]
    r9 = v2051;

    // 0x14250dc17: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x14250dc25: mov r9, qword ptr [r10 + 0x100]
    r9 = v2055;

    // 0x14250dc33: mov r9, qword ptr [r10 + 0x120]
    r9 = v2057;

    // 0x14250dc41: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x14250dc4f: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x14250dc5a: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x14250dc72: mov r9, qword ptr [rbp - 0x20]
    r9 = v3008;

    // 0x14250dc9b: mov rdx, rax
    rdx = v3375;

    // 0x14250dce8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3068;

    // 0x14250dcec: mov rax, qword ptr [rax + rcx]
    rax = v3708;

    // 0x14250dd01: mov rax, qword ptr [rax + r14]
    rax = v3708;

    // 0x14250dd16: mov rax, qword ptr [rax + r15]
    rax = v3708;

    // 0x14250dd2b: mov rax, qword ptr [rax + r13]
    rax = v3708;

    // 0x14250dd5c: mov rcx, rsi
    rcx = v4006;

    // 0x14250dd66: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3274;

    // 0x14250dd6e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2798;

    // 0x14250dd7f: mov r14, qword ptr [rbp - 0x70]
    r14 = v2794;

    // 0x14250dd89: mov r11, rsi
    r11 = v4044;

    // 0x14250dd8c: sub rdx, rcx
    rdx = v4063;

    // 0x14250dd9c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2898;

    // 0x14250dda4: add rsi, rcx
    rsi = v4038;

    // 0x14250dda7: lea rcx, [rsi + rbp]
    rcx = v2782;

    // 0x14250ddb2: mov r8, qword ptr [rbp - 0x28]
    r8 = v2866;

    // 0x14250ddba: mov rax, qword ptr [rsi + rcx]
    rax = v3708;

    // 0x14250ddd2: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3641;

    // 0x14250ddd9: sub rdx, r10
    rdx = t4;

    // 0x14250dddc: add rdx, rcx
    rdx = t5;

    // 0x14250dde9: add rcx, rdx
    rcx = t6;

    // 0x14250de04: sub rdx, rcx
    rdx = v4192;

    // 0x14250de21: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2792;

    // 0x14250de2b: sub rdi, rcx
    rdi = v4248;

    // 0x14250de2e: add rcx, r10
    rcx = v4026;

    // 0x14250de35: add rcx, rsi
    rcx = v4264;

    // 0x14250de38: sub rdi, rsi
    rdi = v4256;

    // 0x14250de4c: mov rdx, qword ptr [rdx + rcx]
    rdx = v3708;

    // 0x14250de50: mov rax, qword ptr [rbp - 0xb8]
    rax = v3602;

    // 0x14250de57: mov rsi, rax
    rsi = v4308;

    // 0x14250de67: mov rdi, r14
    rdi = v4054;

    // 0x14250de91: sub rcx, r8
    rcx = v4362;

    // 0x14250deb8: mov rcx, rdi
    rcx = v4399;

    // 0x14250ded5: mov r13, rdx
    r13 = v4306;

    // 0x14250dedf: mov rcx, r13
    rcx = v4438;

    // 0x14250dee6: mov r12, r13
    r12 = v4438;

    // 0x14250defa: mov r11, rdx
    r11 = v4306;

    // 0x14250df04: mov rcx, r11
    rcx = v4478;

    // 0x14250df0b: mov rax, r11
    rax = v4478;

    // 0x14250df3d: mov r11, rdx
    r11 = v4306;

    // 0x14250df47: mov rcx, r11
    rcx = v4556;

    // 0x14250df4e: mov r13, r11
    r13 = v4556;

    // 0x14250df79: mov r11, rdx
    r11 = v4306;

    // 0x14250df83: mov rcx, r11
    rcx = v4623;

    // 0x14250df8a: mov r13, r11
    r13 = v4623;

    // 0x14250dfb7: add rcx, r8
    rcx = v4690;

    // 0x14250dfba: add rcx, rbx
    rcx = v4692;

    // 0x14250dfca: mov rax, rdx
    rax = v4306;

    // 0x14250dfd1: mov r10, rdx
    r10 = v4306;

    // 0x14250dfdc: mov r15, rdx
    r15 = v4306;

    // 0x14250e011: mov r11, r15
    r11 = v4748;

    // 0x14250e018: mov r10, qword ptr [rbp - 0x70]
    r10 = v2794;

    // 0x14250e031: sub r14, r8
    r14 = v4869;

    // 0x14250e034: sub r14, rbx
    r14 = v4877;

    // 0x14250e05c: mov rdx, rcx
    rdx = v4938;

    // 0x14250e05f: add rax, r9
    rax = v4895;

    // 0x14250e070: mov rbx, r10
    rbx = v4835;

    // 0x14250e097: mov r11, qword ptr [rbp - 0x18]
    r11 = v3274;

    // 0x14250e09f: sub rax, rcx
    rax = v5003;

    // 0x14250e0cf: sub rax, rcx
    rax = v5062;

    // 0x14250e0d6: add rcx, rsi
    rcx = v5078;

    // 0x14250e0d9: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2898;

    // 0x14250e0e1: add rcx, r8
    rcx = v5080;

    // 0x14250e0eb: sub rax, r8
    rax = v5070;

    // 0x14250e0ff: mov r10, rdx
    r10 = v4944;

    // 0x14250e109: add rcx, r9
    rcx = v5123;

    // 0x14250e13e: add rdx, rax
    rdx = v5169;

    // 0x14250e141: mov rax, rsi
    rax = v5078;

    // 0x14250e147: mov r8, rdx
    r8 = v5207;

    // 0x14250e14a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2792;

    // 0x14250e151: mov rcx, rax
    rcx = v5229;

    // 0x14250e17b: mov rdx, rsi
    rdx = v5268;

    // 0x14250e192: sub rcx, rax
    rcx = v5292;

    // 0x14250e1a6: add rdx, rsi
    rdx = v5310;

    // 0x14250e1ac: add r8, rax
    r8 = v5330;

    // 0x14250e1b4: add r8, rdx
    r8 = v5338;

    // 0x14250e1c3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3287;

    // 0x14250e1ca: mov rax, rcx
    rax = v5371;

    // 0x14250e1d0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3654;

    // 0x14250e1d7: mov rdx, r8
    rdx = v5382;

    // 0x14250e1da: and rdx, rsi
    rdx = t7;

    // 0x14250e1dd: mov rdi, rcx
    rdi = v5371;

    // 0x14250e1e0: mov r14, rcx
    r14 = v5371;

    // 0x14250e1ea: mov rcx, r8
    rcx = v5382;

    // 0x14250e1ed: shr rcx, 0x1a
    rcx = t8;

    // 0x14250e1f1: and rcx, rsi
    rcx = t9;

    // 0x14250e1fc: mov r10, rdx
    r10 = v5386;

    // 0x14250e1ff: mov r11, rdx
    r11 = v5386;

    // 0x14250e20a: mov rdx, r10
    rdx = v5446;

    // 0x14250e211: mov r15, rcx
    r15 = v5420;

    // 0x14250e218: mov r12, r15
    r12 = v5461;

    // 0x14250e21f: add r12, r11
    r12 = v5442;

    // 0x14250e222: mov rbx, r12
    rbx = v5474;

    // 0x14250e225: add r12, rdx
    r12 = v5452;

    // 0x14250e238: mov r9, r12
    r9 = v5484;

    // 0x14250e23b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3628;

    // 0x14250e242: lea rdx, [r12 + r13]
    rdx = v5510;

    // 0x14250e249: add r12, r12
    r12 = v5514;

    // 0x14250e24c: mov r8, rdx
    r8 = v5512;

    // 0x14250e24f: sub rdx, r12
    rdx = v5512;

    // 0x14250e255: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3654;

    // 0x14250e25c: shr rdi, 0x34
    rdi = t10;

    // 0x14250e276: mov r12, qword ptr [rbp - 0x28]
    r12 = v2866;

    // 0x14250e27a: mov rax, qword ptr [rbp - 0x48]
    rax = v4946;

    // 0x14250e286: mov rax, qword ptr [rbp - 0x20]
    rax = v5148;

    // 0x14250e29f: and r8, rax
    r8 = t11;

    // 0x14250e2a2: mov rcx, r13
    rcx = v5510;

    // 0x14250e2a5: shr rcx, 0x27
    rcx = t12;

    // 0x14250e2a9: mov r14, rsi
    r14 = v5501;

    // 0x14250e2ca: shr r13, 0x26
    r13 = t13;

    // 0x14250e2d7: adc r14d, ecx
    r14 = t14;

    // 0x14250e2da: add r14d, ebx
    r14 = t14;

    // 0x14250e2dd: and rdx, rax
    rdx = t15;

    // 0x14250e2e3: sbb r14d, esi
    r14 = t14;

    // 0x14250e2e6: shl r14, 0x27
    r14 = t16;

    // 0x14250e2ea: or r14, rdx
    r14 = t17;

    // 0x14250e2f7: mov r15, qword ptr [rbp - 0x70]
    r15 = v2794;

    // 0x14250e30b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3602;

    // 0x14250e312: sub rax, r14
    rax = t18;

    // 0x14250e31c: add rcx, rax
    rcx = t19;

    // 0x14250e32c: add rdx, rax
    rdx = t20;

    // 0x14250e32f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3274;

    // 0x14250e337: sub rdx, rcx
    rdx = v5870;

    // 0x14250e344: add rsi, rdx
    rsi = t21;

    // 0x14250e34b: add rsi, r14
    rsi = v5804;

    // 0x14250e34e: add rsi, rcx
    rsi = v5906;

    // 0x14250e362: mov r13, qword ptr [rbp - 0x40]
    r13 = v3576;

    // 0x14250e366: mov rdx, r13
    rdx = v5935;

    // 0x14250e369: xor rdx, rax
    rdx = t22;

    // 0x14250e36c: imul rdx, rax
    rdx = t23;

    // 0x14250e370: mov rcx, rdx
    rcx = v5946;

    // 0x14250e373: shr rcx, 0x3c
    rcx = t24;

    // 0x14250e377: mov rsi, rdx
    rsi = v5946;

    // 0x14250e37a: shr rsi, 0x20
    rsi = t25;

    // 0x14250e37e: shr rsi, cl
    rsi = t26;

    // 0x14250e381: xor rsi, rdx
    rsi = t27;

    // 0x14250e384: mov r9, rsi
    r9 = v5975;

    // 0x14250e391: mov rdi, r13
    rdi = v5935;

    // 0x14250e394: xor rdi, rsi
    rdi = t28;

    // 0x14250e397: imul rdi, rsi
    rdi = t29;

    // 0x14250e39b: mov rcx, rdi
    rcx = v5995;

    // 0x14250e39e: shr rcx, 0x3c
    rcx = t30;

    // 0x14250e3a2: mov rdx, rdi
    rdx = v5995;

    // 0x14250e3a5: shr rdx, 0x20
    rdx = t31;

    // 0x14250e3a9: shr rdx, cl
    rdx = t32;

    // 0x14250e3ac: imul r9, rax
    r9 = t33;

    // 0x14250e3b0: xor rdx, rdi
    rdx = t34;

    // 0x14250e3b3: imul rdx, rsi
    rdx = t35;

    // 0x14250e3c1: mov rsi, r13
    rsi = v5935;

    // 0x14250e3c4: xor rsi, rax
    rsi = t36;

    // 0x14250e3c7: imul rsi, rax
    rsi = t37;

    // 0x14250e3cb: mov rcx, rsi
    rcx = v6050;

    // 0x14250e3ce: shr rcx, 0x3c
    rcx = t38;

    // 0x14250e3d2: mov r8, rsi
    r8 = v6050;

    // 0x14250e3d5: shr r8, 0x20
    r8 = t39;

    // 0x14250e3d9: shr r8, cl
    r8 = t40;

    // 0x14250e3dc: xor r8, rsi
    r8 = t41;

    // 0x14250e3df: imul r8, rax
    r8 = t42;

    // 0x14250e3e3: xor r8, rdx
    r8 = t43;

    // 0x14250e3f0: xor rdi, r8
    rdi = t44;

    // 0x14250e3fd: mov rsi, r13
    rsi = v5935;

    // 0x14250e400: xor rsi, rax
    rsi = t45;

    // 0x14250e403: imul rsi, rax
    rsi = t46;

    // 0x14250e407: mov rcx, rsi
    rcx = v6117;

    // 0x14250e40a: shr rcx, 0x3c
    rcx = t47;

    // 0x14250e40e: mov r8, rsi
    r8 = v6117;

    // 0x14250e411: shr r8, 0x20
    r8 = t48;

    // 0x14250e415: shr r8, cl
    r8 = t49;

    // 0x14250e418: xor r8, rsi
    r8 = t50;

    // 0x14250e41b: imul r8, rax
    r8 = t51;

    // 0x14250e41f: xor r8, rdx
    r8 = t52;

    // 0x14250e42c: xor rcx, r8
    rcx = t53;

    // 0x14250e42f: xor r9, rdx
    r9 = t54;

    // 0x14250e443: add rax, r9
    rax = t55;

    // 0x14250e448: or rcx, rdi
    rcx = t56;

    // 0x14250e44b: sete sil
    rsi = t57;

    // 0x14250e459: mov r8, r13
    r8 = v5935;

    // 0x14250e45c: xor r8, rdi
    r8 = t58;

    // 0x14250e45f: imul r8, rdi
    r8 = t59;

    // 0x14250e463: mov rcx, r8
    rcx = v6228;

    // 0x14250e466: shr rcx, 0x3c
    rcx = t60;

    // 0x14250e46a: mov r9, r8
    r9 = v6228;

    // 0x14250e46d: shr r9, 0x20
    r9 = t61;

    // 0x14250e471: shr r9, cl
    r9 = t62;

    // 0x14250e474: xor r9, r8
    r9 = t63;

    // 0x14250e477: imul r9, rdi
    r9 = t64;

    // 0x14250e47b: xor r9, rdx
    r9 = t65;

    // 0x14250e490: sete cl
    rcx = t66;

    // 0x14250e493: and ecx, esi
    rcx = t67;

    // 0x14250e495: mov r11, rcx
    r11 = v6290;

    // 0x14250e4a9: mov r10, qword ptr [rbp - 0x78]
    r10 = v3680;

    // 0x14250e4ad: mov rdi, r10
    rdi = v6312;

    // 0x14250e4b0: xor rdi, rsi
    rdi = t68;

    // 0x14250e4b3: imul rdi, rsi
    rdi = t69;

    // 0x14250e4b7: mov rcx, rdi
    rcx = v6323;

    // 0x14250e4ba: shr rcx, 0x3c
    rcx = t70;

    // 0x14250e4be: mov rdx, rdi
    rdx = v6323;

    // 0x14250e4c1: shr rdx, 0x20
    rdx = t71;

    // 0x14250e4c5: shr rdx, cl
    rdx = t72;

    // 0x14250e4c8: xor rdx, rdi
    rdx = t73;

    // 0x14250e4d5: mov r9, r10
    r9 = v6312;

    // 0x14250e4d8: xor r9, r8
    r9 = t74;

    // 0x14250e4db: imul r9, r8
    r9 = t75;

    // 0x14250e4df: mov rcx, r9
    rcx = v6370;

    // 0x14250e4e2: shr rcx, 0x3c
    rcx = t76;

    // 0x14250e4e6: mov rdi, r9
    rdi = v6370;

    // 0x14250e4e9: shr rdi, 0x20
    rdi = t77;

    // 0x14250e4ed: shr rdi, cl
    rdi = t78;

    // 0x14250e4f0: imul rdx, rsi
    rdx = t79;

    // 0x14250e4f4: xor rdi, r9
    rdi = t80;

    // 0x14250e4f7: imul rdi, r8
    rdi = t81;

    // 0x14250e4fb: xor rdi, rdx
    rdi = t82;

    // 0x14250e508: mov r8, r10
    r8 = v6312;

    // 0x14250e50b: mov r14, r10
    r14 = v6312;

    // 0x14250e50e: xor r8, rsi
    r8 = t83;

    // 0x14250e511: imul r8, rsi
    r8 = t84;

    // 0x14250e515: mov rcx, r8
    rcx = v6434;

    // 0x14250e518: shr rcx, 0x3c
    rcx = t85;

    // 0x14250e51c: mov r9, r8
    r9 = v6434;

    // 0x14250e51f: shr r9, 0x20
    r9 = t86;

    // 0x14250e523: shr r9, cl
    r9 = t87;

    // 0x14250e530: xor rcx, rdi
    rcx = t88;

    // 0x14250e533: xor r9, r8
    r9 = t89;

    // 0x14250e536: imul r9, rsi
    r9 = t90;

    // 0x14250e53a: xor r9, rdx
    r9 = t91;

    // 0x14250e547: xor rdi, r9
    rdi = t92;

    // 0x14250e54a: imul rax, r11
    rax = t93;

    // 0x14250e551: mov r10, rbx
    r10 = v5878;

    // 0x14250e565: sub rsi, rax
    rsi = t94;

    // 0x14250e56c: or rdi, rcx
    rdi = t95;

    // 0x14250e56f: sete bl
    rbx = t96;

    // 0x14250e57c: mov r8, r14
    r8 = v6425;

    // 0x14250e57f: xor r8, rdi
    r8 = t97;

    // 0x14250e582: imul r8, rdi
    r8 = t98;

    // 0x14250e586: mov rcx, r8
    rcx = v6559;

    // 0x14250e589: shr rcx, 0x3c
    rcx = t99;

    // 0x14250e58d: mov r9, r8
    r9 = v6559;

    // 0x14250e590: shr r9, 0x20
    r9 = t100;

    // 0x14250e594: shr r9, cl
    r9 = t101;

    // 0x14250e597: xor r9, r8
    r9 = t102;

    // 0x14250e59a: imul r9, rdi
    r9 = t103;

    // 0x14250e59e: mov r8, r10
    r8 = v6505;

    // 0x14250e5a4: xor r9, rdx
    r9 = t104;

    // 0x14250e5b6: sete dil
    rdi = t105;

    // 0x14250e5ba: mov r11, rdi
    r11 = v6632;

    // 0x14250e5cb: mov r9, r14
    r9 = v6425;

    // 0x14250e5ce: xor r9, r8
    r9 = t106;

    // 0x14250e5d1: imul r9, r8
    r9 = t107;

    // 0x14250e5d5: mov rcx, r9
    rcx = v6649;

    // 0x14250e5d8: shr rcx, 0x3c
    rcx = t108;

    // 0x14250e5dc: mov r10, r9
    r10 = v6649;

    // 0x14250e5df: shr r10, 0x20
    r10 = t109;

    // 0x14250e5e3: shr r10, cl
    r10 = t110;

    // 0x14250e5ed: xor r10, r9
    r10 = t111;

    // 0x14250e5f0: imul r10, r8
    r10 = t112;

    // 0x14250e5f4: xor r10, rdx
    r10 = t113;

    // 0x14250e5f7: add rsi, rax
    rsi = v6499;

    // 0x14250e5fa: sub r10, rsi
    r10 = t114;

    // 0x14250e607: add rax, r10
    rax = t115;

    // 0x14250e614: mov r9, qword ptr [rbp - 0x60]
    r9 = v3550;

    // 0x14250e618: mov r8, r9
    r8 = v6742;

    // 0x14250e61b: xor r8, rdi
    r8 = t116;

    // 0x14250e61e: imul r8, rdi
    r8 = t117;

    // 0x14250e622: mov rcx, r8
    rcx = v6753;

    // 0x14250e625: shr rcx, 0x3c
    rcx = t118;

    // 0x14250e629: mov rdx, r8
    rdx = v6753;

    // 0x14250e62c: shr rdx, 0x20
    rdx = t119;

    // 0x14250e630: shr rdx, cl
    rdx = t120;

    // 0x14250e637: add rax, rsi
    rax = v6714;

    // 0x14250e63a: xor rdx, r8
    rdx = t121;

    // 0x14250e63d: imul rdx, rdi
    rdx = t122;

    // 0x14250e64b: mov r8, r9
    r8 = v6742;

    // 0x14250e64e: xor r8, rsi
    r8 = t123;

    // 0x14250e651: imul r8, rsi
    r8 = t124;

    // 0x14250e655: mov rcx, r8
    rcx = v6816;

    // 0x14250e658: shr rcx, 0x3c
    rcx = t125;

    // 0x14250e65c: mov rdi, r8
    rdi = v6816;

    // 0x14250e65f: shr rdi, 0x20
    rdi = t126;

    // 0x14250e663: shr rdi, cl
    rdi = t127;

    // 0x14250e666: xor rdi, r8
    rdi = t128;

    // 0x14250e669: imul rdi, rsi
    rdi = t129;

    // 0x14250e66d: xor rdx, rdi
    rdx = t130;

    // 0x14250e67a: mov r8, r9
    r8 = v6742;

    // 0x14250e67d: mov r10, r9
    r10 = v6742;

    // 0x14250e680: xor r8, rsi
    r8 = t131;

    // 0x14250e683: imul r8, rsi
    r8 = t132;

    // 0x14250e687: mov rcx, r8
    rcx = v6876;

    // 0x14250e68a: shr rcx, 0x3c
    rcx = t133;

    // 0x14250e68e: mov r9, r8
    r9 = v6876;

    // 0x14250e691: shr r9, 0x20
    r9 = t134;

    // 0x14250e695: shr r9, cl
    r9 = t135;

    // 0x14250e6a2: xor rcx, rdx
    rcx = t136;

    // 0x14250e6a5: xor r9, r8
    r9 = t137;

    // 0x14250e6a8: imul r9, rsi
    r9 = t138;

    // 0x14250e6ac: xor r9, rdi
    r9 = t139;

    // 0x14250e6b9: xor r8, r9
    r8 = t140;

    // 0x14250e6bc: or r8, rcx
    r8 = t141;

    // 0x14250e6c9: mov rsi, r10
    rsi = v6867;

    // 0x14250e6cc: xor rsi, rdx
    rsi = t142;

    // 0x14250e6cf: imul rsi, rdx
    rsi = t143;

    // 0x14250e6d3: mov rcx, rsi
    rcx = v6959;

    // 0x14250e6d6: shr rcx, 0x3c
    rcx = t144;

    // 0x14250e6da: mov r9, rsi
    r9 = v6959;

    // 0x14250e6dd: shr r9, 0x20
    r9 = t145;

    // 0x14250e6e1: shr r9, cl
    r9 = t146;

    // 0x14250e6e4: xor r9, rsi
    r9 = t147;

    // 0x14250e6e7: imul r9, rdx
    r9 = t148;

    // 0x14250e6eb: xor r9, rdi
    r9 = t149;

    // 0x14250e6f8: xor rcx, r9
    rcx = t150;

    // 0x14250e6fb: mov r13, r15
    r13 = v5813;

    // 0x14250e707: mov r14, qword ptr [rbp - 0x30]
    r14 = v2898;

    // 0x14250e71b: sub rsi, rax
    rsi = t151;

    // 0x14250e72d: or rcx, r8
    rcx = t152;

    // 0x14250e730: sete r12b
    r12 = t153;

    // 0x14250e742: mov r9, r10
    r9 = v6867;

    // 0x14250e745: xor r9, r8
    r9 = t154;

    // 0x14250e748: imul r9, r8
    r9 = t155;

    // 0x14250e74c: mov rcx, r9
    rcx = v7099;

    // 0x14250e74f: shr rcx, 0x3c
    rcx = t156;

    // 0x14250e753: mov r11, r9
    r11 = v7099;

    // 0x14250e756: shr r11, 0x20
    r11 = t157;

    // 0x14250e75a: shr r11, cl
    r11 = t158;

    // 0x14250e760: xor r11, r9
    r11 = t159;

    // 0x14250e763: imul r11, r8
    r11 = t160;

    // 0x14250e767: xor r11, rdi
    r11 = t161;

    // 0x14250e771: mov r9, r11
    r9 = v7146;

    // 0x14250e774: sub r9, rax
    r9 = t162;

    // 0x14250e777: sub r9, rsi
    r9 = v7166;

    // 0x14250e784: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4306;

    // 0x14250e78b: mov r11, r14
    r11 = v7184;

    // 0x14250e795: mov rcx, r11
    rcx = v7195;

    // 0x14250e79c: mov r8, r11
    r8 = v7195;

    // 0x14250e7b0: add rdi, r9
    rdi = t163;

    // 0x14250e7c4: mov r10, r14
    r10 = v7184;

    // 0x14250e7c7: mov rbx, r14
    rbx = v7184;

    // 0x14250e7d1: mov rcx, r10
    rcx = v7258;

    // 0x14250e7d8: mov r11, r10
    r11 = v7258;

    // 0x14250e80a: mov rcx, r14
    rcx = v7323;

    // 0x14250e811: mov r10, r14
    r10 = v7323;

    // 0x14250e82f: mov r14, rbx
    r14 = v7249;

    // 0x14250e839: mov rcx, r14
    rcx = v7381;

    // 0x14250e840: mov r15, r14
    r15 = v7381;

    // 0x14250e847: shr r15, cl
    r15 = v7396;

    // 0x14250e871: mov r14, r12
    r14 = v7128;

    // 0x14250e882: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2866;

    // 0x14250e889: lea r10, [rax + rsi]
    r10 = v6786;

    // 0x14250e88d: add r10, rdi
    r10 = v7481;

    // 0x14250e89a: sub r11, r10
    r11 = t164;

    // 0x14250e8a5: mov r15, r9
    r15 = v7501;

    // 0x14250e8ab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4700;

    // 0x14250e8b2: mov r8, qword ptr [rbp - 0x48]
    r8 = v5606;

    // 0x14250e8b6: mov r12, qword ptr [r8 + rcx]
    r12 = v3708;

    // 0x14250e8c8: add r10, r11
    r10 = v7483;

    // 0x14250e8d5: sub rcx, r10
    rcx = t165;

    // 0x14250e8d8: add rax, qword ptr [rbp - 0xc0]
    rax = t166;

    // 0x14250e8df: add rax, rsi
    rax = v7558;

    // 0x14250e8e2: add rax, rdi
    rax = v7566;

    // 0x14250e8e5: add rax, r11
    rax = v7574;

    // 0x14250e8f2: add rsi, rax
    rsi = t167;

    // 0x14250e8f9: add rsi, rcx
    rsi = v7592;

    // 0x14250e90a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3537;

    // 0x14250e911: imul rax, rdi
    rax = t168;

    // 0x14250e91f: imul rsi, rdi
    rsi = t169;

    // 0x14250e923: mov r10, qword ptr [rbp - 0x40]
    r10 = v3576;

    // 0x14250e927: sub rdi, r10
    rdi = t170;

    // 0x14250e933: mov rdx, r12
    rdx = v7520;

    // 0x14250e939: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6290;

    // 0x14250e940: imul rcx, rdi
    rcx = t171;

    // 0x14250e944: lea r9, [rcx + r10]
    r9 = t172;

    // 0x14250e948: sub rdx, r9
    rdx = t173;

    // 0x14250e950: add rcx, rdx
    rcx = v7675;

    // 0x14250e953: sub rdi, rcx
    rdi = t174;

    // 0x14250e956: mov r11, qword ptr [rbp - 0x18]
    r11 = v6678;

    // 0x14250e95e: sub rax, r9
    rax = t175;

    // 0x14250e96a: mov r8, r12
    r8 = v7520;

    // 0x14250e970: sub rax, rdi
    rax = v7715;

    // 0x14250e973: sub rax, rdx
    rax = v7749;

    // 0x14250e976: sub r8, r9
    r8 = t176;

    // 0x14250e979: sub r8, rdi
    r8 = v7765;

    // 0x14250e97c: sub r8, rdx
    r8 = v7773;

    // 0x14250e97f: sub rsi, r9
    rsi = t177;

    // 0x14250e982: sub rsi, rdi
    rsi = v7789;

    // 0x14250e985: sub rsi, rdx
    rsi = v7797;

    // 0x14250e988: add rdx, r9
    rdx = v7679;

    // 0x14250e98b: add rdx, rdi
    rdx = v7813;

    // 0x14250e98e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7051;

    // 0x14250e992: or rcx, r14
    rcx = v7453;

    // 0x14250e999: mov rdi, rcx
    rdi = v7831;

    // 0x14250e99c: sub r8, rax
    r8 = v7781;

    // 0x14250e99f: sub rsi, rax
    rsi = v7805;

    // 0x14250e9a2: add rdx, rax
    rdx = v7821;

    // 0x14250e9b0: sub rsi, r8
    rsi = v7852;

    // 0x14250e9b3: add rdx, r8
    rdx = v7860;

    // 0x14250e9ba: add rdx, rsi
    rdx = v7891;

    // 0x14250e9ca: mov dl, byte ptr [rbp - 1]
    rdx = t178;

    // 0x14250e9d7: mov r8, r11
    r8 = v7709;

    // 0x14250e9e0: mov r9, rdi
    r9 = v7842;

    // 0x14250e9ed: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3667;

    // 0x14250e9f4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3550;

    // 0x14250e9f8: sub rcx, rsi
    rcx = t179;

    // 0x14250ea09: imul r11, rcx
    r11 = v7986;

    // 0x14250ea0d: mov r14, r11
    r14 = v8019;

    // 0x14250ea13: mov r11, rax
    r11 = v8025;

    // 0x14250ea20: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3563;

    // 0x14250ea2b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4306;

    // 0x14250ea35: or r11, r8
    r11 = v8032;

    // 0x14250ea3c: imul rcx, r11
    rcx = v8044;

    // 0x14250ea43: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4129;

    // 0x14250ea54: sub rax, r8
    rax = v8096;

    // 0x14250ea57: add r8, rcx
    r8 = v8074;

    // 0x14250ea5a: or rbx, r15
    rbx = v7507;

    // 0x14250ea65: add r8, rax
    r8 = v8112;

    // 0x14250ea72: or dl, al
    rdx = t180;

    // 0x14250ea74: mov cl, byte ptr [rbp - 2]
    rcx = t181;

    // 0x14250ea77: or cl, al
    rcx = t182;

    // 0x14250ea79: and cl, dl
    rcx = t183;

    // 0x14250ea7b: movzx edx, cl
    rdx = t184;

    // 0x14250ea7e: or rdx, rbx
    rdx = v8188;

    // 0x14250ea81: mov rax, qword ptr [rbp - 0xb0]
    rax = v3589;

    // 0x14250ea88: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3953;

    // 0x14250ea8f: sub rax, rcx
    rax = t185;

    // 0x14250ea92: imul rax, rdx
    rax = t186;

    // 0x14250ea96: add rax, rcx
    rax = t187;

    // 0x14250eab2: imul rax, rdx
    rax = t188;

    // 0x14250eaba: add rax, qword ptr [rbp - 0x68]
    rax = t189;

    // 0x14250eac2: mov r13, r12
    r13 = v7520;

    // 0x14250eac8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3680;

    // 0x14250eacc: or eax, ecx
    rax = t190;

    // 0x14250eace: lea ebx, [r12 + rcx]
    rbx = t191;

    // 0x14250ead5: mov r12d, ebx
    r12 = t191;

    // 0x14250ead8: sub r12d, eax
    r12 = t192;

    // 0x14250eadb: add r14, rsi
    r14 = t193;

    // 0x14250eae2: mov rax, r10
    rax = v7637;

    // 0x14250eae5: sub rax, r13
    rax = t194;

    // 0x14250eae8: imul rax, rdx
    rax = t195;

    // 0x14250eaec: add rax, r13
    rax = t196;

    // 0x14250eaf3: mov esi, ecx
    rsi = t197;

    // 0x14250eafa: and esi, eax
    rsi = t198;

    // 0x14250eafc: and ebx, eax
    rbx = t199;

    // 0x14250eafe: mov r15d, r12d
    r15 = t192;

    // 0x14250eb01: and r15d, eax
    r15 = t200;

    // 0x14250eb0a: mov rdi, r13
    rdi = v8279;

    // 0x14250eb11: mov rax, rcx
    rax = v8283;

    // 0x14250eb14: shr rax, 0x16
    rax = t201;

    // 0x14250eb18: mov r11d, eax
    r11 = t202;

    // 0x14250eb1b: and r11d, r10d
    r11 = t203;

    // 0x14250eb1e: lea r8d, [rdi + rax]
    r8 = t204;

    // 0x14250eb22: or eax, edi
    rax = t205;

    // 0x14250eb28: seta dl
    rdx = t206;

    // 0x14250eb31: seta r9b
    r9 = t207;

    // 0x14250eb35: add r8d, edx
    r8 = t208;

    // 0x14250eb38: mov ebx, r8d
    rbx = t208;

    // 0x14250eb3b: and ebx, r10d
    rbx = t209;

    // 0x14250eb3e: sub r8d, eax
    r8 = t210;

    // 0x14250eb41: sub r8d, r9d
    r8 = t211;

    // 0x14250eb44: and r10d, r8d
    r10 = t212;

    // 0x14250eb47: shl r8, 0x16
    r8 = t213;

    // 0x14250eb4b: or r15, r8
    r15 = t214;

    // 0x14250eb4e: mov rsi, r13
    rsi = v8279;

    // 0x14250eb55: mov r8, rcx
    r8 = v8283;

    // 0x14250eb58: shr r8, 0x2c
    r8 = t215;

    // 0x14250eb5f: or r14d, r8d
    r14 = t216;

    // 0x14250eb67: seta cl
    rcx = t217;

    // 0x14250eb6a: add edi, edx
    rdi = t218;

    // 0x14250eb75: sete r11b
    r11 = t219;

    // 0x14250eb79: and r11d, edx
    r11 = t220;

    // 0x14250eb7c: or r11d, ecx
    r11 = t221;

    // 0x14250eb84: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5094;

    // 0x14250eb8b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5623;

    // 0x14250eb8f: mov rdx, qword ptr [rdi + rdx]
    rdx = v3708;

    // 0x14250eb97: seta cl
    rcx = t222;

    // 0x14250eba4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5350;

    // 0x14250ebab: mov r10, qword ptr [rbp - 0x118]
    r10 = v5914;

    // 0x14250ebb6: add eax, r9d
    rax = t223;

    // 0x14250ebb9: neg eax
    rax = t224;

    // 0x14250ebc2: sete dl
    rdx = t225;

    // 0x14250ebc5: and edx, r9d
    rdx = t226;

    // 0x14250ebc8: or edx, ecx
    rdx = t227;

    // 0x14250ebca: add edx, r14d
    rdx = t228;

    // 0x14250ebcd: add esi, r8d
    rsi = t229;

    // 0x14250ebd0: add esi, r11d
    rsi = t230;

    // 0x14250ebd3: sub esi, edx
    rsi = t231;

    // 0x14250ebdf: and r15, rax
    r15 = t232;

    // 0x14250ebe2: shl rsi, 0x2c
    rsi = t233;

    // 0x14250ebe6: or r15, rsi
    r15 = t234;

    // 0x14250ebe9: mov rax, qword ptr [rbp - 0x150]
    rax = v3615;

    // 0x14250ebf0: mov rsi, rax
    rsi = v8778;

    // 0x14250ebf3: sub rsi, r15
    rsi = t235;

    // 0x14250ebf6: imul rsi, qword ptr [rbp - 0x28]
    rsi = v8782;

    // 0x14250ebfb: add rsi, r15
    rsi = t236;

    // 0x14250ec08: imul rdi, rax
    rdi = t237;

    // 0x14250ec0c: mov r15, rax
    r15 = v8778;

    // 0x14250ec0f: sub rdi, rsi
    rdi = t238;

    // 0x14250ec17: mov r10, qword ptr [rbp - 0x78]
    r10 = v3680;

    // 0x14250ec1b: mov ecx, r10d
    rcx = t239;

    // 0x14250ec23: and ecx, edx
    rcx = t240;

    // 0x14250ec25: mov r11d, dword ptr [rbp - 0x34]
    r11 = t191;

    // 0x14250ec29: and r11d, edx
    r11 = t241;

    // 0x14250ec2c: and r12d, edx
    r12 = t242;

    // 0x14250ec2f: mov rax, r10
    rax = v8822;

    // 0x14250ec32: shr rax, 0x1c
    rax = t243;

    // 0x14250ec36: mov r8d, eax
    r8 = t244;

    // 0x14250ec39: and r8d, edx
    r8 = t245;

    // 0x14250ec42: mov rbx, r13
    rbx = v8279;

    // 0x14250ec49: lea r9d, [rbx + rax]
    r9 = t246;

    // 0x14250ec4d: or eax, ebx
    rax = t247;

    // 0x14250ec54: seta dl
    rdx = t248;

    // 0x14250ec5c: seta cl
    rcx = t249;

    // 0x14250ec5f: add r9d, edx
    r9 = t250;

    // 0x14250ec62: mov r11d, r9d
    r11 = t250;

    // 0x14250ec65: and r11d, r14d
    r11 = t251;

    // 0x14250ec68: sub r9d, eax
    r9 = t252;

    // 0x14250ec6b: sub r9d, ecx
    r9 = t253;

    // 0x14250ec6e: and r14d, r9d
    r14 = t254;

    // 0x14250ec71: shl r9, 0x1c
    r9 = t255;

    // 0x14250ec75: or r12, r9
    r12 = t256;

    // 0x14250ec7c: shr r10, 0x38
    r10 = t257;

    // 0x14250ec83: or r9b, r10b
    r9 = t258;

    // 0x14250ec89: seta r8b
    r8 = t259;

    // 0x14250ec8d: add ebx, edx
    rbx = t260;

    // 0x14250ec95: sete bl
    rbx = t261;

    // 0x14250ec98: and dl, bl
    rdx = t262;

    // 0x14250ec9a: or dl, r8b
    rdx = t263;

    // 0x14250eca0: mov r8, qword ptr [rbp - 0x158]
    r8 = v3393;

    // 0x14250eca7: mov r11, qword ptr [rbp - 0x30]
    r11 = v7604;

    // 0x14250ecae: mov r11, qword ptr [rbp - 0x90]
    r11 = v7903;

    // 0x14250ecb9: mov r11, qword ptr [rbp - 0x68]
    r11 = v8314;

    // 0x14250ecc1: mov r11, qword ptr [rbp - 0x98]
    r11 = v8142;

    // 0x14250eccc: mov r11, qword ptr [rbp - 0x40]
    r11 = v8347;

    // 0x14250ecd4: mov r11, qword ptr [rbp - 0xb0]
    r11 = v8213;

    // 0x14250ece2: mov r11, qword ptr [rbp - 0x58]
    r11 = v8260;

    // 0x14250eced: seta bl
    rbx = t264;

    // 0x14250ecf0: add eax, ecx
    rax = t265;

    // 0x14250ecf2: neg eax
    rax = t266;

    // 0x14250ecf9: sete al
    rax = t267;

    // 0x14250ecfc: add r13b, r10b
    r13 = t268;

    // 0x14250ecff: add r13b, dl
    r13 = t269;

    // 0x14250ed02: and cl, al
    rcx = t270;

    // 0x14250ed04: or cl, bl
    rcx = t271;

    // 0x14250ed06: add cl, r9b
    rcx = t272;

    // 0x14250ed09: sub r13b, cl
    r13 = t273;

    // 0x14250ed16: and rax, r12
    rax = t274;

    // 0x14250ed19: movzx ecx, r13b
    rcx = t275;

    // 0x14250ed1d: shl rcx, 0x38
    rcx = t276;

    // 0x14250ed21: sub rax, rsi
    rax = t277;

    // 0x14250ed24: add rax, rcx
    rax = t278;

    // 0x14250ed31: imul rcx, r15
    rcx = t279;

    // 0x14250ed35: sub rcx, rsi
    rcx = t280;

    // 0x14250ed38: lea rdx, [rsi + rdi]
    rdx = v8794;

    // 0x14250ed3c: sub rax, rdi
    rax = v9259;

    // 0x14250ed3f: sub rcx, rdi
    rcx = v9273;

    // 0x14250ed4a: add rdx, rax
    rdx = v9281;

    // 0x14250ed4d: sub rcx, rax
    rcx = v9291;

    // 0x14250ed50: mov r13, qword ptr [rbp - 0x88]
    r13 = v7533;

    // 0x14250ed5b: add rcx, rdx
    rcx = v9303;

    // 0x14250ed6f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3287;

    // 0x14250ed7a: mov rdi, qword ptr [rbp - 0x130]
    rdi = v5804;

    // 0x14250ed81: sub rax, rdi
    rax = t281;

    // 0x14250ed84: mov rdx, rax
    rdx = v9354;

    // 0x14250ed87: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v6290;

    // 0x14250ed8e: imul rdx, rbx
    rdx = t282;

    // 0x14250ed92: add rdi, rdx
    rdi = t283;

    // 0x14250ed95: mov rsi, qword ptr [rbp - 0x160]
    rsi = v4006;

    // 0x14250ed9c: sub rsi, rdi
    rsi = t284;

    // 0x14250ed9f: mov r10, qword ptr [rbp - 0x50]
    r10 = v6507;

    // 0x14250eda7: add rdx, rsi
    rdx = v9366;

    // 0x14250edaa: sub rax, rdx
    rax = t285;

    // 0x14250edad: sub rcx, rdi
    rcx = t286;

    // 0x14250edb0: lea rdx, [rdi + rsi]
    rdx = v9370;

    // 0x14250edb4: sub rcx, rsi
    rcx = v9410;

    // 0x14250edb7: mov rsi, rax
    rsi = v9402;

    // 0x14250edba: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6678;

    // 0x14250edc2: add rdx, rsi
    rdx = v9418;

    // 0x14250edc5: sub rcx, rsi
    rcx = v9420;

    // 0x14250edc8: sub rax, rsi
    rax = v9402;

    // 0x14250edcb: mov r11, qword ptr [rbp - 0x10]
    r11 = v7842;

    // 0x14250edd3: add rdx, rcx
    rdx = v9436;

    // 0x14250edd6: sub rax, rcx
    rax = v9452;

    // 0x14250edde: add rax, rdx
    rax = v9466;

    // 0x14250ede8: mov r12, r8
    r12 = v9063;

    // 0x14250edeb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3628;

    // 0x14250edf2: mov rax, qword ptr [rbp - 0xf8]
    rax = v4129;

    // 0x14250edf9: sub rcx, rax
    rcx = t287;

    // 0x14250edfc: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9511;

    // 0x14250ee01: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4306;

    // 0x14250ee0b: add rax, rcx
    rax = t288;

    // 0x14250ee0e: sub r15, rcx
    r15 = t289;

    // 0x14250ee11: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8637;

    // 0x14250ee15: mov rcx, rsi
    rcx = v9549;

    // 0x14250ee18: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6173;

    // 0x14250ee1f: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3524;

    // 0x14250ee26: add r8, rdx
    r8 = t290;

    // 0x14250ee2d: mov rdx, rsi
    rdx = v9549;

    // 0x14250ee30: sub rdx, r8
    rdx = t291;

    // 0x14250ee3d: add rsi, rdx
    rsi = t292;

    // 0x14250ee40: mov rdx, rdi
    rdx = v9430;

    // 0x14250ee43: mov r8, rdi
    r8 = v9430;

    // 0x14250ee46: or r8, r11
    r8 = v9460;

    // 0x14250ee57: imul r9, rbx
    r9 = t293;

    // 0x14250ee65: add rdi, r9
    rdi = t294;

    // 0x14250ee6c: sub r9, rdi
    r9 = v9613;

    // 0x14250ee77: sub r9, rdx
    r9 = v9631;

    // 0x14250ee84: add r10, r9
    r10 = t295;

    // 0x14250ee8b: mov r14, qword ptr [rbp - 0xc8]
    r14 = v7507;

    // 0x14250ee92: or r11, r14
    r11 = v9676;

    // 0x14250ee95: or r11, r13
    r11 = v9319;

    // 0x14250ee9c: add r11, rax
    r11 = v9533;

    // 0x14250ee9f: mov rdx, r12
    rdx = v9505;

    // 0x14250eeaa: mov rax, qword ptr [rbp - 0xa8]
    rax = v3654;

    // 0x14250eeb1: mov r11, qword ptr [rbp - 0x168]
    r11 = v3923;

    // 0x14250eeb8: sub rax, r11
    rax = t296;

    // 0x14250eebb: mov r15, qword ptr [rbp - 0x48]
    r15 = v8190;

    // 0x14250eebf: imul rax, r15
    rax = t297;

    // 0x14250eec3: add rax, r11
    rax = t298;

    // 0x14250eece: mov rax, qword ptr [rbp - 0xf0]
    rax = v3667;

    // 0x14250eed5: mov r11, qword ptr [rbp - 0x178]
    r11 = v3908;

    // 0x14250eedc: sub rax, r11
    rax = t299;

    // 0x14250eedf: imul rax, r15
    rax = t300;

    // 0x14250eee3: add rax, r11
    rax = t301;

    // 0x14250eeee: mov rax, qword ptr [rbp - 0x78]
    rax = v3680;

    // 0x14250eef2: mov r11, qword ptr [rbp - 0x170]
    r11 = v3938;

    // 0x14250eef9: sub rax, r11
    rax = t302;

    // 0x14250eefc: imul rax, r15
    rax = t303;

    // 0x14250ef00: add rax, r11
    rax = t304;

    // 0x14250ef0b: mov r15, qword ptr [rbp - 0x100]
    r15 = v3641;

    // 0x14250ef12: mov r12, qword ptr [rbp - 0x180]
    r12 = v3693;

    // 0x14250ef19: sub r12, r15
    r12 = t305;

    // 0x14250ef1c: mov rax, r12
    rax = v9828;

    // 0x14250ef1f: imul rax, rbx
    rax = t306;

    // 0x14250ef23: add r15, rax
    r15 = t307;

    // 0x14250ef26: sub rcx, r15
    rcx = t308;

    // 0x14250ef29: mov r11, rcx
    r11 = v9850;

    // 0x14250ef31: sub r12, rax
    r12 = t309;

    // 0x14250ef34: add r15, r11
    r15 = v9842;

    // 0x14250ef37: sub r12, r11
    r12 = v9864;

    // 0x14250ef3a: sub rcx, r11
    rcx = v9850;

    // 0x14250ef41: add r15, r8
    r15 = v9872;

    // 0x14250ef44: sub rcx, r8
    rcx = v9888;

    // 0x14250ef47: sub r12, r8
    r12 = v9880;

    // 0x14250ef4e: add r15, rcx
    r15 = v9900;

    // 0x14250ef51: sub r12, rcx
    r12 = v9916;

    // 0x14250ef58: add r12, r15
    r12 = v9928;

    // 0x14250ef62: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6173;

    // 0x14250ef69: add rcx, rsi
    rcx = v9967;

    // 0x14250ef76: sub rax, rcx
    rax = t310;

    // 0x14250ef79: add rsi, qword ptr [rbp - 0x40]
    rsi = v9557;

    // 0x14250ef87: add rcx, rsi
    rcx = t311;

    // 0x14250ef8e: add rcx, rax
    rcx = v9997;

    // 0x14250ef91: mov r12, rdx
    r12 = v9704;

    // 0x14250efc7: add rax, qword ptr [rbp - 0x120]
    rax = t312;

    // 0x14250efd6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3524;

    // 0x14250efdd: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3602;

    // 0x14250eff4: add rcx, rax
    rcx = v10088;

    // 0x14250f009: imul rax, rbx
    rax = t313;

    // 0x14250f00d: sub r9, r10
    r9 = v9654;

    // 0x14250f01a: add rcx, r9
    rcx = t314;

    // 0x14250f021: sub r9, rcx
    r9 = v10121;

    // 0x14250f02e: add rdx, r9
    rdx = t315;

    // 0x14250f035: add rax, rsi
    rax = t316;

    // 0x14250f038: add rax, rdi
    rax = v10165;

    // 0x14250f03b: add rax, qword ptr [rbp - 0x18]
    rax = v10173;

    // 0x14250f03f: add rax, r10
    rax = v10181;

    // 0x14250f042: add rax, rcx
    rax = v10189;

    // 0x14250f045: add rax, rdx
    rax = v10197;

    // 0x14250f052: add rcx, rax
    rcx = t317;

    // 0x14250f055: add rcx, qword ptr [rbp - 0x30]
    rcx = t318;

    // 0x14250f060: pop rbp
    rbp = v2057;

    // 0x140431337: mov rsp, r12
    rsp = v10017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9078;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9091;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9104;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9117;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9130;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9325;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9486;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9696;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9735;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9770;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9805;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9948;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140431347: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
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
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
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
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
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

    // 0x14043977e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141601b6f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141601b80: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14250d937: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14250d960: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14250d967: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2798;

    // 0x14250d982: cmp r10, rax
    *(bytes<0>*)<sym> = 0x981c6fdbe53886ff;

    // 0x14250d998: cmp r10, rax
    *(bytes<0>*)<sym> = 0x981c6fdbe5388700;

    // 0x14250d9a1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2866;

    // 0x14250d9b1: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd11d6ee4339a58f6;

    // 0x14250d9b7: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2898;

    // 0x14250d9c5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd11d6ee4339a58f5;

    // 0x14250d9fb: mov ecx, esi
    *(bytes<0>*)<sym> = t403;

    // 0x14250da27: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3008;

    // 0x14250da55: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3068;

    // 0x14250dade: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x72;
    *(uint8_t*)0x7fff001fedc6 = 0x6f;
    *(uint8_t*)0x7fff001fedc5 = 0xad;
    *(uint8_t*)0x7fff001fedc4 = 0x9a;
    *(uint8_t*)0x7fff001fedc3 = 0x3b;
    *(uint8_t*)0x7fff001fedc2 = 0x3d;
    *(uint8_t*)0x7fff001fedc1 = 0xf2;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x14250dae2: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8d42afa539d2087;

    // 0x14250dae5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14250daf5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe8d42afa539d2088;

    // 0x14250dafb: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3274;

    // 0x14250db0d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3287;

    // 0x14250db9d: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14250dbb0: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dbb6: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v3393;

    // 0x14250dbc0: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xc9;
    *(uint8_t*)0x7fff001fed76 = 0xb;
    *(uint8_t*)0x7fff001fed75 = 0xf;
    *(uint8_t*)0x7fff001fed74 = 0x2c;
    *(uint8_t*)0x7fff001fed73 = 0x14;
    *(uint8_t*)0x7fff001fed72 = 0x59;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v3524;

    // 0x14250dbcb: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t404;
    *(uint8_t*)0x7fff001feda6 = t405;
    *(uint8_t*)0x7fff001feda5 = t406;
    *(uint8_t*)0x7fff001feda4 = t407;
    *(uint8_t*)0x7fff001feda3 = t408;
    *(uint8_t*)0x7fff001feda2 = t409;
    *(uint8_t*)0x7fff001feda1 = t410;
    *(uint64_t*)0x7fff001feda0 = v3537;

    // 0x14250dbd6: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v3550;

    // 0x14250dbde: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3563;

    // 0x14250dbe9: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t418;
    *(uint8_t*)0x7fff001fedf6 = t419;
    *(uint8_t*)0x7fff001fedf5 = t420;
    *(uint8_t*)0x7fff001fedf4 = t421;
    *(uint8_t*)0x7fff001fedf3 = t422;
    *(uint8_t*)0x7fff001fedf2 = t423;
    *(uint8_t*)0x7fff001fedf1 = t424;
    *(uint64_t*)0x7fff001fedf0 = v3576;

    // 0x14250dbf4: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v3589;

    // 0x14250dc02: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3602;

    // 0x14250dc10: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t432;
    *(uint8_t*)0x7fff001fece6 = t433;
    *(uint8_t*)0x7fff001fece5 = t434;
    *(uint8_t*)0x7fff001fece4 = t435;
    *(uint8_t*)0x7fff001fece3 = t436;
    *(uint8_t*)0x7fff001fece2 = t437;
    *(uint8_t*)0x7fff001fece1 = t438;
    *(uint64_t*)0x7fff001fece0 = v3615;

    // 0x14250dc1e: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t439;
    *(uint8_t*)0x7fff001fed56 = t440;
    *(uint8_t*)0x7fff001fed55 = t441;
    *(uint8_t*)0x7fff001fed54 = t442;
    *(uint8_t*)0x7fff001fed53 = t443;
    *(uint8_t*)0x7fff001fed52 = t444;
    *(uint8_t*)0x7fff001fed51 = t445;
    *(uint64_t*)0x7fff001fed50 = v3628;

    // 0x14250dc2c: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t446;
    *(uint8_t*)0x7fff001fed36 = t447;
    *(uint8_t*)0x7fff001fed35 = t448;
    *(uint8_t*)0x7fff001fed34 = t449;
    *(uint8_t*)0x7fff001fed33 = t450;
    *(uint8_t*)0x7fff001fed32 = t451;
    *(uint8_t*)0x7fff001fed31 = t452;
    *(uint64_t*)0x7fff001fed30 = v3641;

    // 0x14250dc3a: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t453;
    *(uint8_t*)0x7fff001fed8e = t454;
    *(uint8_t*)0x7fff001fed8d = t455;
    *(uint8_t*)0x7fff001fed8c = t456;
    *(uint8_t*)0x7fff001fed8b = t457;
    *(uint8_t*)0x7fff001fed8a = t458;
    *(uint8_t*)0x7fff001fed89 = t459;
    *(uint64_t*)0x7fff001fed88 = v3654;

    // 0x14250dc48: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t460;
    *(uint8_t*)0x7fff001fed46 = t461;
    *(uint8_t*)0x7fff001fed45 = t462;
    *(uint8_t*)0x7fff001fed44 = t463;
    *(uint8_t*)0x7fff001fed43 = t464;
    *(uint8_t*)0x7fff001fed42 = t465;
    *(uint8_t*)0x7fff001fed41 = t466;
    *(uint64_t*)0x7fff001fed40 = v3667;

    // 0x14250dc56: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v3680;

    // 0x14250dc61: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t474;
    *(uint8_t*)0x7fff001fecb6 = t475;
    *(uint8_t*)0x7fff001fecb5 = t476;
    *(uint8_t*)0x7fff001fecb4 = t477;
    *(uint8_t*)0x7fff001fecb3 = t478;
    *(uint8_t*)0x7fff001fecb2 = t479;
    *(uint8_t*)0x7fff001fecb1 = t480;
    *(uint64_t*)0x7fff001fecb0 = v3693;

    // 0x14250dc76: mov qword ptr [r10 + rbx], r9
    *(uint8_t*)0x7fff001fedb7 = 0xb0;
    *(uint8_t*)0x7fff001fedb6 = 0x1a;
    *(uint8_t*)0x7fff001fedb5 = 0x9c;
    *(uint8_t*)0x7fff001fedb4 = 0x14;
    *(uint8_t*)0x7fff001fedb3 = 0xe3;
    *(uint8_t*)0x7fff001fedb2 = 0x46;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v3708;

    // 0x14250dc7a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x365797;

    // 0x14250dcbd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dcca: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250dcdb: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x17b469;

    // 0x14250dcf0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xb0;
    *(uint8_t*)0x7fff001fecbe = 0x1a;
    *(uint8_t*)0x7fff001fecbd = 0x9c;
    *(uint8_t*)0x7fff001fecbc = 0x14;
    *(uint8_t*)0x7fff001fecbb = 0xe3;
    *(uint8_t*)0x7fff001fecba = 0x46;
    *(uint8_t*)0x7fff001fecb9 = 0x8d;
    *(uint64_t*)0x7fff001fecb8 = v3908;

    // 0x14250dd05: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb0;
    *(uint8_t*)0x7fff001fecce = 0x1a;
    *(uint8_t*)0x7fff001feccd = 0x9c;
    *(uint8_t*)0x7fff001feccc = 0x14;
    *(uint8_t*)0x7fff001feccb = 0xe3;
    *(uint8_t*)0x7fff001fecca = 0x46;
    *(uint8_t*)0x7fff001fecc9 = 0x8d;
    *(uint64_t*)0x7fff001fecc8 = v3923;

    // 0x14250dd1a: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xb0;
    *(uint8_t*)0x7fff001fecc6 = 0x1a;
    *(uint8_t*)0x7fff001fecc5 = 0x9c;
    *(uint8_t*)0x7fff001fecc4 = 0x14;
    *(uint8_t*)0x7fff001fecc3 = 0xe3;
    *(uint8_t*)0x7fff001fecc2 = 0x46;
    *(uint8_t*)0x7fff001fecc1 = 0x8d;
    *(uint64_t*)0x7fff001fecc0 = v3938;

    // 0x14250dd2f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xb0;
    *(uint8_t*)0x7fff001fecf6 = 0x1a;
    *(uint8_t*)0x7fff001fecf5 = 0x9c;
    *(uint8_t*)0x7fff001fecf4 = 0x14;
    *(uint8_t*)0x7fff001fecf3 = 0xe3;
    *(uint8_t*)0x7fff001fecf2 = 0x46;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v3953;

    // 0x14250dd55: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xad;
    *(uint8_t*)0x7fff001fecd6 = 0xb2;
    *(uint8_t*)0x7fff001fecd5 = 0x35;
    *(uint8_t*)0x7fff001fecd4 = 0xed;
    *(uint8_t*)0x7fff001fecd3 = 0x1a;
    *(uint8_t*)0x7fff001fecd2 = 0x76;
    *(uint8_t*)0x7fff001fecd1 = 0x57;
    *(uint64_t*)0x7fff001fecd0 = v4006;

    // 0x14250ddbe: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb0;
    *(uint8_t*)0x7fff001fed3e = 0x1a;
    *(uint8_t*)0x7fff001fed3d = 0x9c;
    *(uint8_t*)0x7fff001fed3c = 0x14;
    *(uint8_t*)0x7fff001fed3b = 0xe3;
    *(uint8_t*)0x7fff001fed3a = 0x46;
    *(uint8_t*)0x7fff001fed39 = 0x8d;
    *(uint64_t*)0x7fff001fed38 = v4129;

    // 0x14250de00: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4071;

    // 0x14250dfbd: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4700;

    // 0x14250dfdf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xb0;
    *(uint8_t*)0x7fff001fed96 = 0x1a;
    *(uint8_t*)0x7fff001fed95 = 0x9c;
    *(uint8_t*)0x7fff001fed94 = 0x14;
    *(uint8_t*)0x7fff001fed93 = 0xe3;
    *(uint8_t*)0x7fff001fed92 = 0x46;
    *(uint8_t*)0x7fff001fed91 = 0x8d;
    *(uint64_t*)0x7fff001fed90 = v4306;

    // 0x14250dff1: cmp r11d, 3
    *(bytes<0>*)<sym> = 0x3468d8a;

    // 0x14250dffc: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x1a9c14e;

    // 0x14250e062: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4946;

    // 0x14250e0e4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xed;
    *(uint64_t*)0x7fff001fecf8 = v5094;

    // 0x14250e102: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4944;

    // 0x14250e10c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5148;

    // 0x14250e1b7: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xcd;
    *(uint8_t*)0x7fff001fed0e = 0x81;
    *(uint8_t*)0x7fff001fed0d = 0x3a;
    *(uint8_t*)0x7fff001fed0c = 0x98;
    *(uint8_t*)0x7fff001fed0b = 0x1;
    *(uint8_t*)0x7fff001fed0a = 0x8b;
    *(uint8_t*)0x7fff001fed09 = 0xfc;
    *(uint64_t*)0x7fff001fed08 = v5350;

    // 0x14250e282: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5606;

    // 0x14250e28e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5623;

    // 0x14250e2b2: cmp r11, rbx
    *(bytes<0>*)<sym> = v5442;

    // 0x14250e2b9: cmp rsi, rbx
    *(bytes<0>*)<sym> = v5501;

    // 0x14250e2d4: cmp r8, r9
    *(bytes<0>*)<sym> = v5647;

    // 0x14250e2d7: adc r14d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x14250e2e0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14250e315: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t482;
    *(uint8_t*)0x7fff001fed06 = t483;
    *(uint8_t*)0x7fff001fed05 = t484;
    *(uint8_t*)0x7fff001fed04 = t485;
    *(uint8_t*)0x7fff001fed03 = t486;
    *(uint8_t*)0x7fff001fed02 = t487;
    *(uint8_t*)0x7fff001fed01 = t488;
    *(uint64_t*)0x7fff001fed00 = v5804;

    // 0x14250e351: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t489;
    *(uint8_t*)0x7fff001fed1e = t490;
    *(uint8_t*)0x7fff001fed1d = t491;
    *(uint8_t*)0x7fff001fed1c = t492;
    *(uint8_t*)0x7fff001fed1b = t493;
    *(uint8_t*)0x7fff001fed1a = t494;
    *(uint8_t*)0x7fff001fed19 = t495;
    *(uint64_t*)0x7fff001fed18 = v5914;

    // 0x14250e432: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t496;
    *(uint8_t*)0x7fff001fed5e = t497;
    *(uint8_t*)0x7fff001fed5d = t498;
    *(uint8_t*)0x7fff001fed5c = t499;
    *(uint8_t*)0x7fff001fed5b = t500;
    *(uint8_t*)0x7fff001fed5a = t501;
    *(uint8_t*)0x7fff001fed59 = t502;
    *(uint64_t*)0x7fff001fed58 = v6173;

    // 0x14250e488: cmp r9, rcx
    *(bytes<0>*)<sym> = t503;

    // 0x14250e493: and ecx, esi
    *(bytes<0>*)<sym> = t504;

    // 0x14250e498: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t505;
    *(uint8_t*)0x7fff001fed66 = t506;
    *(uint8_t*)0x7fff001fed65 = t507;
    *(uint8_t*)0x7fff001fed64 = t508;
    *(uint8_t*)0x7fff001fed63 = t509;
    *(uint8_t*)0x7fff001fed62 = t510;
    *(uint8_t*)0x7fff001fed61 = t511;
    *(uint64_t*)0x7fff001fed60 = v6290;

    // 0x14250e557: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6507;

    // 0x14250e5b3: cmp r9, rcx
    *(bytes<0>*)<sym> = t512;

    // 0x14250e5e9: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6678;

    // 0x14250e704: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xf2;

    // 0x14250e722: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7051;

    // 0x14250e734: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t513;
    *(uint8_t*)0x7fff001fee2e = t513;

    // 0x14250e76a: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t514;
    *(uint8_t*)0x7fff001fed16 = t515;
    *(uint8_t*)0x7fff001fed15 = t516;
    *(uint8_t*)0x7fff001fed14 = t517;
    *(uint8_t*)0x7fff001fed13 = t518;
    *(uint8_t*)0x7fff001fed12 = t519;
    *(uint8_t*)0x7fff001fed11 = t520;
    *(uint64_t*)0x7fff001fed10 = v7146;

    // 0x14250e874: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7128;

    // 0x14250e8fc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t521;
    *(uint8_t*)0x7fff001fee06 = t522;
    *(uint8_t*)0x7fff001fee05 = t523;
    *(uint8_t*)0x7fff001fee04 = t524;
    *(uint8_t*)0x7fff001fee03 = t525;
    *(uint8_t*)0x7fff001fee02 = t526;
    *(uint8_t*)0x7fff001fee01 = t527;
    *(uint64_t*)0x7fff001fee00 = v7604;

    // 0x14250e9a5: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7507;

    // 0x14250e9bd: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t528;
    *(uint8_t*)0x7fff001feda6 = t529;
    *(uint8_t*)0x7fff001feda5 = t530;
    *(uint8_t*)0x7fff001feda4 = t531;
    *(uint8_t*)0x7fff001feda3 = t532;
    *(uint8_t*)0x7fff001feda2 = t533;
    *(uint8_t*)0x7fff001feda1 = t534;
    *(uint64_t*)0x7fff001feda0 = v7903;

    // 0x14250e9e3: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7842;

    // 0x14250ea02: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7533;

    // 0x14250ea38: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8052;

    // 0x14250ea61: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8120;

    // 0x14250ea68: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v8142;

    // 0x14250ea7b: movzx edx, cl
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x14250ea99: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t537;
    *(uint8_t*)0x7fff001fed86 = t538;
    *(uint8_t*)0x7fff001fed85 = t539;
    *(uint8_t*)0x7fff001fed84 = t540;
    *(uint8_t*)0x7fff001fed83 = t541;
    *(uint8_t*)0x7fff001fed82 = t542;
    *(uint8_t*)0x7fff001fed81 = t543;
    *(uint64_t*)0x7fff001fed80 = v8213;

    // 0x14250eab6: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t544;
    *(uint8_t*)0x7fff001fedee = t545;
    *(uint8_t*)0x7fff001feded = t546;
    *(uint8_t*)0x7fff001fedec = t547;
    *(uint8_t*)0x7fff001fedeb = t548;
    *(uint8_t*)0x7fff001fedea = t549;
    *(uint8_t*)0x7fff001fede9 = t550;
    *(uint64_t*)0x7fff001fede8 = v8190;

    // 0x14250eabe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t551;
    *(uint8_t*)0x7fff001fedde = t552;
    *(uint8_t*)0x7fff001feddd = t553;
    *(uint8_t*)0x7fff001feddc = t554;
    *(uint8_t*)0x7fff001feddb = t555;
    *(uint8_t*)0x7fff001fedda = t556;
    *(uint8_t*)0x7fff001fedd9 = t557;
    *(uint64_t*)0x7fff001fedd8 = v8260;

    // 0x14250eacc: or eax, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x14250eace: lea ebx, [r12 + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x14250ead2: mov dword ptr [rbp - 0x34], ebx
    *(uint8_t*)0x7fff001fedff = t560;
    *(uint8_t*)0x7fff001fedfe = t561;
    *(uint8_t*)0x7fff001fedfd = t562;
    *(uint8_t*)0x7fff001fedfc = t563;
    *(uint32_t*)0x7fff001fedfc = v8293;

    // 0x14250ead8: sub r12d, eax
    *(bytes<0>*)<sym> = t564;

    // 0x14250eade: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t565;
    *(uint8_t*)0x7fff001fedce = t566;
    *(uint8_t*)0x7fff001fedcd = t567;
    *(uint8_t*)0x7fff001fedcc = t568;
    *(uint8_t*)0x7fff001fedcb = t569;
    *(uint8_t*)0x7fff001fedca = t570;
    *(uint8_t*)0x7fff001fedc9 = t571;
    *(uint64_t*)0x7fff001fedc8 = v8314;

    // 0x14250eaef: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t572;
    *(uint8_t*)0x7fff001fedf6 = t573;
    *(uint8_t*)0x7fff001fedf5 = t574;
    *(uint8_t*)0x7fff001fedf4 = t575;
    *(uint8_t*)0x7fff001fedf3 = t576;
    *(uint8_t*)0x7fff001fedf2 = t577;
    *(uint8_t*)0x7fff001fedf1 = t578;
    *(uint64_t*)0x7fff001fedf0 = v8347;

    // 0x14250eaf3: mov esi, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x14250eafa: and esi, eax
    *(bytes<0>*)<sym> = t580;

    // 0x14250eafc: and ebx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x14250eb01: and r15d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x14250eb18: mov r11d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x14250eb1b: and r11d, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x14250eb1e: lea r8d, [rdi + rax]
    *(bytes<0>*)<sym> = t585;

    // 0x14250eb22: or eax, edi
    *(bytes<0>*)<sym> = t586;

    // 0x14250eb26: cmp esi, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x14250eb2e: cmp r15d, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x14250eb35: add r8d, edx
    *(bytes<0>*)<sym> = t589;

    // 0x14250eb3b: and ebx, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x14250eb3e: sub r8d, eax
    *(bytes<0>*)<sym> = t591;

    // 0x14250eb41: sub r8d, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x14250eb44: and r10d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x14250eb5f: or r14d, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x14250eb64: cmp r11d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x14250eb6a: add edi, edx
    *(bytes<0>*)<sym> = t596;

    // 0x14250eb6f: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t597;

    // 0x14250eb79: and r11d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x14250eb7c: or r11d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x14250eb81: cmp r10d, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x14250eb93: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xb0;
    *(uint8_t*)0x7fff001fee16 = 0x1a;
    *(uint8_t*)0x7fff001fee15 = 0x9c;
    *(uint8_t*)0x7fff001fee14 = 0x14;
    *(uint8_t*)0x7fff001fee13 = 0xe3;
    *(uint8_t*)0x7fff001fee12 = 0x46;
    *(uint8_t*)0x7fff001fee11 = 0x8d;
    *(uint64_t*)0x7fff001fee10 = v8637;

    // 0x14250ebb2: mov qword ptr [rdx + rdi], r10
    *(uint8_t*)0x7fff001ff00f = t601;
    *(uint8_t*)0x7fff001ff00e = t602;
    *(uint8_t*)0x7fff001ff00d = t603;
    *(uint8_t*)0x7fff001ff00c = t604;
    *(uint8_t*)0x7fff001ff00b = t605;
    *(uint8_t*)0x7fff001ff00a = t606;
    *(uint8_t*)0x7fff001ff009 = t607;
    *(uint64_t*)0x7fff001ff008 = v8656;

    // 0x14250ebb6: add eax, r9d
    *(bytes<0>*)<sym> = t608;

    // 0x14250ebb9: neg eax
    *(bytes<0>*)<sym> = t609;

    // 0x14250ebbd: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t610;

    // 0x14250ebc5: and edx, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x14250ebc8: or edx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x14250ebca: add edx, r14d
    *(bytes<0>*)<sym> = t613;

    // 0x14250ebcd: add esi, r8d
    *(bytes<0>*)<sym> = t614;

    // 0x14250ebd0: add esi, r11d
    *(bytes<0>*)<sym> = t615;

    // 0x14250ebd3: sub esi, edx
    *(bytes<0>*)<sym> = t616;

    // 0x14250ec1b: mov ecx, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x14250ec23: and ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x14250ec29: and r11d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x14250ec2c: and r12d, edx
    *(bytes<0>*)<sym> = t620;

    // 0x14250ec36: mov r8d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x14250ec39: and r8d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x14250ec49: lea r9d, [rbx + rax]
    *(bytes<0>*)<sym> = t623;

    // 0x14250ec4d: or eax, ebx
    *(bytes<0>*)<sym> = t624;

    // 0x14250ec51: cmp ecx, r11d
    *(bytes<0>*)<sym> = t625;

    // 0x14250ec59: cmp r12d, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x14250ec5f: add r9d, edx
    *(bytes<0>*)<sym> = t627;

    // 0x14250ec65: and r11d, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x14250ec68: sub r9d, eax
    *(bytes<0>*)<sym> = t629;

    // 0x14250ec6b: sub r9d, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x14250ec6e: and r14d, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x14250ec86: cmp r8d, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x14250ec8d: add ebx, edx
    *(bytes<0>*)<sym> = t633;

    // 0x14250ec8f: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = t634;

    // 0x14250ec9d: cmp r14d, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x14250ecab: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t636;
    *(uint8_t*)0x7fff001fee46 = t637;
    *(uint8_t*)0x7fff001fee45 = t638;
    *(uint8_t*)0x7fff001fee44 = t639;
    *(uint8_t*)0x7fff001fee43 = t640;
    *(uint8_t*)0x7fff001fee42 = t641;
    *(uint8_t*)0x7fff001fee41 = t642;
    *(uint64_t*)0x7fff001fee40 = v9065;

    // 0x14250ecb5: mov qword ptr [r8 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t643;
    *(uint8_t*)0x7fff001fee4e = t644;
    *(uint8_t*)0x7fff001fee4d = t645;
    *(uint8_t*)0x7fff001fee4c = t646;
    *(uint8_t*)0x7fff001fee4b = t647;
    *(uint8_t*)0x7fff001fee4a = t648;
    *(uint8_t*)0x7fff001fee49 = t649;
    *(uint64_t*)0x7fff001fee48 = v9078;

    // 0x14250ecbd: mov qword ptr [r8 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t650;
    *(uint8_t*)0x7fff001fee76 = t651;
    *(uint8_t*)0x7fff001fee75 = t652;
    *(uint8_t*)0x7fff001fee74 = t653;
    *(uint8_t*)0x7fff001fee73 = t654;
    *(uint8_t*)0x7fff001fee72 = t655;
    *(uint8_t*)0x7fff001fee71 = t656;
    *(uint64_t*)0x7fff001fee70 = v9091;

    // 0x14250ecc8: mov qword ptr [r8 + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9104;

    // 0x14250ecd0: mov qword ptr [r8 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t657;
    *(uint8_t*)0x7fff001fee96 = t658;
    *(uint8_t*)0x7fff001fee95 = t659;
    *(uint8_t*)0x7fff001fee94 = t660;
    *(uint8_t*)0x7fff001fee93 = t661;
    *(uint8_t*)0x7fff001fee92 = t662;
    *(uint8_t*)0x7fff001fee91 = t663;
    *(uint64_t*)0x7fff001fee90 = v9117;

    // 0x14250ecdb: mov qword ptr [r8 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t664;
    *(uint8_t*)0x7fff001feece = t665;
    *(uint8_t*)0x7fff001feecd = t666;
    *(uint8_t*)0x7fff001feecc = t667;
    *(uint8_t*)0x7fff001feecb = t668;
    *(uint8_t*)0x7fff001feeca = t669;
    *(uint8_t*)0x7fff001feec9 = t670;
    *(uint64_t*)0x7fff001feec8 = v9130;

    // 0x14250ece6: mov qword ptr [r8 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t671;
    *(uint8_t*)0x7fff001feeee = t672;
    *(uint8_t*)0x7fff001feeed = t673;
    *(uint8_t*)0x7fff001feeec = t674;
    *(uint8_t*)0x7fff001feeeb = t675;
    *(uint8_t*)0x7fff001feeea = t676;
    *(uint8_t*)0x7fff001feee9 = t677;
    *(uint64_t*)0x7fff001feee8 = v9143;

    // 0x14250ecf0: add eax, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x14250ecf2: neg eax
    *(bytes<0>*)<sym> = t679;

    // 0x14250ecf4: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t680;

    // 0x14250ed19: movzx ecx, r13b
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x14250ed5e: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t683;
    *(uint8_t*)0x7fff001fef2e = t684;
    *(uint8_t*)0x7fff001fef2d = t685;
    *(uint8_t*)0x7fff001fef2c = t686;
    *(uint8_t*)0x7fff001fef2b = t687;
    *(uint8_t*)0x7fff001fef2a = t688;
    *(uint8_t*)0x7fff001fef29 = t689;
    *(uint64_t*)0x7fff001fef28 = v9325;

    // 0x14250ede1: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t690;
    *(uint8_t*)0x7fff001fef36 = t691;
    *(uint8_t*)0x7fff001fef35 = t692;
    *(uint8_t*)0x7fff001fef34 = t693;
    *(uint8_t*)0x7fff001fef33 = t694;
    *(uint8_t*)0x7fff001fef32 = t695;
    *(uint8_t*)0x7fff001fef31 = t696;
    *(uint64_t*)0x7fff001fef30 = v9486;

    // 0x14250ee29: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t697;
    *(uint8_t*)0x7fff001fedf6 = t698;
    *(uint8_t*)0x7fff001fedf5 = t699;
    *(uint8_t*)0x7fff001fedf4 = t700;
    *(uint8_t*)0x7fff001fedf3 = t701;
    *(uint8_t*)0x7fff001fedf2 = t702;
    *(uint8_t*)0x7fff001fedf1 = t703;
    *(uint64_t*)0x7fff001fedf0 = v9557;

    // 0x14250ee73: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9639;

    // 0x14250eea2: mov qword ptr [r12 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t704;
    *(uint8_t*)0x7fff001fef3e = t705;
    *(uint8_t*)0x7fff001fef3d = t706;
    *(uint8_t*)0x7fff001fef3c = t707;
    *(uint8_t*)0x7fff001fef3b = t708;
    *(uint8_t*)0x7fff001fef3a = t709;
    *(uint8_t*)0x7fff001fef39 = t710;
    *(uint64_t*)0x7fff001fef38 = v9696;

    // 0x14250eec6: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t711;
    *(uint8_t*)0x7fff001fef66 = t712;
    *(uint8_t*)0x7fff001fef65 = t713;
    *(uint8_t*)0x7fff001fef64 = t714;
    *(uint8_t*)0x7fff001fef63 = t715;
    *(uint8_t*)0x7fff001fef62 = t716;
    *(uint8_t*)0x7fff001fef61 = t717;
    *(uint64_t*)0x7fff001fef60 = v9735;

    // 0x14250eee6: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t718;
    *(uint8_t*)0x7fff001fef96 = t719;
    *(uint8_t*)0x7fff001fef95 = t720;
    *(uint8_t*)0x7fff001fef94 = t721;
    *(uint8_t*)0x7fff001fef93 = t722;
    *(uint8_t*)0x7fff001fef92 = t723;
    *(uint8_t*)0x7fff001fef91 = t724;
    *(uint64_t*)0x7fff001fef90 = v9770;

    // 0x14250ef03: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t725;
    *(uint8_t*)0x7fff001fef9e = t726;
    *(uint8_t*)0x7fff001fef9d = t727;
    *(uint8_t*)0x7fff001fef9c = t728;
    *(uint8_t*)0x7fff001fef9b = t729;
    *(uint8_t*)0x7fff001fef9a = t730;
    *(uint8_t*)0x7fff001fef99 = t731;
    *(uint64_t*)0x7fff001fef98 = v9805;

    // 0x14250ef5b: mov qword ptr [rdx + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v9948;

    // 0x14250ef94: mov qword ptr [rdx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t739;
    *(uint8_t*)0x7fff001fefde = t740;
    *(uint8_t*)0x7fff001fefdd = t741;
    *(uint8_t*)0x7fff001fefdc = t742;
    *(uint8_t*)0x7fff001fefdb = t743;
    *(uint8_t*)0x7fff001fefda = t744;
    *(uint8_t*)0x7fff001fefd9 = t745;
    *(uint64_t*)0x7fff001fefd8 = v10009;

    // 0x14250efb6: mov qword ptr [rdx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x2f;
    *(uint8_t*)0x7fff001fefe6 = 0x3b;
    *(uint8_t*)0x7fff001fefe5 = 0x5b;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0xe1;
    *(uint8_t*)0x7fff001fefe2 = 0x2a;
    *(uint8_t*)0x7fff001fefe1 = 0x36;
    *(uint64_t*)0x7fff001fefe0 = v10041;

    // 0x14250eff7: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0x1e;
    *(uint64_t*)0x7fff001fefe8 = v10096;

    // 0x14043133a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x14043133f;

    // 0x140431347: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x14043134b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;
```
