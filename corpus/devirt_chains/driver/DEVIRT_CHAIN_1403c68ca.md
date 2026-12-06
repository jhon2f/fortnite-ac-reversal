# Devirtualized pseudocode — chain driver_1403c68ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c68ca` |
| seed | `0x4a5af77945edb4e3` |
| insns_emulated | `4000` |
| expected_insns | `1566` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x92e408184cada834` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1915 |
| raw mem_writes | 8054 |
| stmts after lifting | 7007 |
| constant-only writes before fold | 4317 |
| constant-only writes after fold  | 4317 |
| byte-stores coalesced | 550 |
| stmts killed by DCE | 3441 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.62 |

## Final register state (meta.final_regs)

```
   rax = 0xfc8c3c40595f3ee0
   rcx = 0x39fa634db6cf634a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fedd8
   rip = 0x92e408184cada836
```

## CSE common sub-expressions

```
    t1 = (v4230 * v3316)
    t2 = (v4232 - v4236)
    t3 = (v4238 + v4222)
    t4 = (v4254 - v4236)
    t5 = (v4246 - v4266)
    t6 = (v4278 + v4270)
    t7 = (v4236 + v4266)
    t8 = (v5003 + v4256)
    t9 = (v5018 + v5010)
   t10 = (v4884 + v5057)
   t11 = (v5073 - v5061)
   t12 = (v5095 + v4256)
   t13 = (v5102 - v5057)
   t14 = (v5151 + v5143)
   t15 = (v6061 ^ v6057)
   t16 = (v6063 * v6057)
   t17 = (v6074 >> 0x3c)
   t18 = (v6083 >> 0x20)
   t19 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t20 = (v6092 ^ v6070)
   t21 = (v6117 * v6057)
   t22 = (v6130 ^ v6128)
   t23 = (v6134 * v6128)
   t24 = (v6145 >> 0x3c)
   t25 = (v6154 >> 0x20)
   t26 = (v6156 >> (zext<64>(extract<7:0>(v6147)) & 0x3f))
   t27 = (v6163 ^ v6141)
   t28 = (v6170 * v6128)
   t29 = (v6177 ^ v6124)
   t30 = (v6262 ^ v6255)
   t31 = concat(0x0, ((v6276 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v6291)
   t33 = (v6303 ^ v6301)
   t34 = (v6305 * v6301)
   t35 = (v6316 >> 0x3c)
   t36 = (v6325 >> 0x20)
   t37 = (v6327 >> (zext<64>(extract<7:0>(v6318)) & 0x3f))
   t38 = (v6334 ^ v6312)
   t39 = (v6356 * v6301)
   t40 = (v6363 ^ v6124)
   t41 = (v6374 ^ v6367)
   t42 = concat(0x0, ((v6388 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v6403)
   t44 = (v6415 ^ v6413)
   t45 = (v6417 * v6413)
   t46 = (v6428 >> 0x3c)
   t47 = (v6437 >> 0x20)
   t48 = (v6439 >> (zext<64>(extract<7:0>(v6430)) & 0x3f))
   t49 = (v6446 ^ v6424)
   t50 = (v6473 * v6413)
   t51 = concat(extract<63:8>(v6484), (((v6276 == 1) ? 0x1 : 0x0) & ((v6388 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, (0x1 & (((v6276 == 1) ? 0x1 : 0x0) & ((v6388 == 1) ? 0x1 : 0x0))))
   t53 = (v6480 ^ v6124)
   t54 = (v6509 ^ v6502)
   t55 = concat(0x0, ((v6523 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v6538)
   t57 = (v6550 ^ v6548)
   t58 = (v6552 * v6548)
   t59 = (v6563 >> 0x3c)
   t60 = (v6572 >> 0x20)
   t61 = (v6574 >> (zext<64>(extract<7:0>(v6565)) & 0x3f))
   t62 = (v6581 ^ v6559)
   t63 = (v6599 * v6548)
   t64 = (v6606 ^ v6124)
   t65 = (v6636 - v6628)
   t66 = (v6650 ^ v6646)
   t67 = (v6652 * v6646)
   t68 = (v6663 >> 0x3c)
   t69 = (v6672 >> 0x20)
   t70 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
   t71 = (v6688 + v6638)
   t72 = (v6681 ^ v6659)
   t73 = (v6698 * v6646)
   t74 = (v6711 ^ v6709)
   t75 = (v6713 * v6709)
   t76 = (v6724 >> 0x3c)
   t77 = (v6733 >> 0x20)
   t78 = (v6735 >> (zext<64>(extract<7:0>(v6726)) & 0x3f))
   t79 = (v6742 ^ v6720)
   t80 = (v6749 * v6709)
   t81 = (v6756 ^ v6705)
   t82 = (v6767 ^ v6760)
   t83 = (v6791 ^ v6789)
   t84 = (v6793 * v6789)
   t85 = (v6804 >> 0x3c)
   t86 = (v6813 >> 0x20)
   t87 = (v6815 >> (zext<64>(extract<7:0>(v6806)) & 0x3f))
   t88 = (v6822 ^ v6800)
   t89 = (v6829 * v6789)
   t90 = (v6836 ^ v6705)
   t91 = (v6847 ^ v6840)
   t92 = (v6871 ^ v6869)
   t93 = (v6873 * v6869)
   t94 = (v6884 >> 0x3c)
   t95 = (v6893 >> 0x20)
   t96 = (v6895 >> (zext<64>(extract<7:0>(v6886)) & 0x3f))
   t97 = (v6902 ^ v6880)
   t98 = (v6909 * v6869)
   t99 = (v6916 ^ v6705)
  t100 = (v6927 ^ v6920)
  t101 = zext<?>(v6948)
  t102 = zext<?>(v6951)
  t103 = (v6690 * v6952)
  t104 = (v6974 | v6776)
  t105 = (v6976 | v6929)
  t106 = concat(0x1a74e2c6e88d74, ((v6988 == 0) ? 0x1 : 0x0))
  t107 = (v6970 + v6628)
  t108 = (v7087 - v6992)
  t109 = (v7080 - v6992)
  t110 = (v7185 + v7135)
  t111 = (v7280 - v7272)
  t112 = concat(extract<63:8>(v6856), 0x0)
  t113 = (v7589 - v6992)
  t114 = (v7623 + v7615)
  t115 = (v7272 + v3303)
  t116 = (v7641 + v7689)
  t117 = (v7522 - v7766)
  t118 = (v7762 + v7788)
  t119 = (v7758 - v7792)
  t120 = (v7800 * v7814)
  t121 = (v7840 - v7766)
  t122 = (v7851 - v7788)
  t123 = (v7788 + v7847)
  t124 = (v7859 - v7847)
  t125 = (v7766 + v7867)
  t126 = (v7776 - v7867)
  t127 = (v7954 - v7956)
  t128 = (v7808 | v7786)
  t129 = (v7986 | v7966)
  t130 = (v7993 * v7958)
  t131 = (v8335 - v7956)
  t132 = (v8337 - v8011)
  t133 = (v8353 - v8011)
  t134 = (v8011 + v7956)
  t135 = (v8429 - v8420)
  t136 = (v8439 + v8431)
  t137 = (v8494 + v8502)
  t138 = (v8560 * v8547)
  t139 = (v8584 * v8582)
  t140 = (v8586 + v8549)
  t141 = (v8578 * v8543)
  t142 = (v8604 + v8598)
  t143 = (v8616 + v8598)
  t144 = zext<?>(v8677)
  t145 = zext<?>(v8685)
  t146 = zext<?>(v8696)
  t147 = zext<?>(v8705)
  t148 = zext<?>(v8710)
  t149 = zext<?>(v8718)
  t150 = zext<?>(v8726)
  t151 = (v8734 >> 0x1c)
  t152 = zext<?>(v8743)
  t153 = zext<?>(v8746)
  t154 = zext<?>(v8765)
  t155 = zext<?>(v8768)
  t156 = concat(0x0, (((~(v8785) & ~(v8789)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((~(v8802) & ~(v8806)) == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v8810)
  t159 = zext<?>(v8821)
  t160 = zext<?>(v8830)
  t161 = (v8831 << 0x1c)
  t162 = (v8727 | v8841)
  t163 = zext<?>(v8855)
  t164 = zext<?>(v8863)
  t165 = (v8675 >> 0x38)
  t166 = concat(0x0, extract<7:0>(v8878))
  t167 = concat(extract<63:8>(v8747), (((~(v8896) & ~(v8900)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v8904)
  t169 = concat(extract<63:8>(v8905), ((v8918 == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, ((((~(v8785) & ~(v8789)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)))
  t171 = concat(0x0, (((((~(v8785) & ~(v8789)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8896) & ~(v8900)) == 1) ? 0x1 : 0x0)))
  t172 = concat(extract<63:8>(v8905), (((~(v8938) & ~(v8942)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v8946)
  t174 = zext<?>(v8955)
  t175 = concat(extract<63:8>(v8956), ((v8969 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (extract<7:0>(v8878) + (((((~(v8785) & ~(v8789)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8896) & ~(v8900)) == 1) ? 0x1 : 0x0))))
  t177 = concat(0x0, ((((~(v8802) & ~(v8806)) == 1) ? 0x1 : 0x0) & ((v8969 == 1) ? 0x1 : 0x0)))
  t178 = concat(0x0, (((((~(v8802) & ~(v8806)) == 1) ? 0x1 : 0x0) & ((v8969 == 1) ? 0x1 : 0x0)) | (((~(v8938) & ~(v8942)) == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, ((((((~(v8802) & ~(v8806)) == 1) ? 0x1 : 0x0) & ((v8969 == 1) ? 0x1 : 0x0)) | (((~(v8938) & ~(v8942)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8878)))
  t180 = concat(0x0, ((extract<7:0>(v8878) + (((((~(v8785) & ~(v8789)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8896) & ~(v8900)) == 1) ? 0x1 : 0x0))) - ((((((~(v8802) & ~(v8806)) == 1) ? 0x1 : 0x0) & ((v8969 == 1) ? 0x1 : 0x0)) | (((~(v8938) & ~(v8942)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8878))))
  t181 = zext<?>(v9020)
  t182 = (v9021 << 0x38)
  t183 = (v8848 & v9030)
  t184 = (v9032 | v9023)
  t185 = (v9046 - v9039)
  t186 = (v9056 * v9060)
  t187 = (v9283 - v9039)
  t188 = (v9307 - v9062)
  t189 = (v9062 + v9039)
  t190 = (v9333 - v9062)
  t191 = (v9514 * v7966)
  t192 = (v9526 - v9522)
  t193 = -(v9540)
  t194 = (v9550 + v9564)
  t195 = -(v9584)
  t196 = concat(extract<63:8>(v9058), 0x42)
  t197 = (v9676 * v9659)
  t198 = (v9716 * v9718)
  t199 = (v9724 * v9718)
  t200 = (v9732 * v9730)
  t201 = (v9734 + v9720)
  t202 = (v9726 * v9714)
  t203 = (v9750 * v9718)
  t204 = (v9718 * v9730)
  t205 = (v9752 + v9746)
  t206 = (v9756 + v9746)
  t207 = (v9808 - v9810)
  t208 = (v9820 + v9810)
  t209 = (v9843 - v9845)
  t210 = (v9847 - v9836)
  t211 = (v9863 + v9855)
  t212 = (v9873 | v6383)
  t213 = (v9875 | v6271)
  t214 = concat(extract<63:8>(v9891), ((v9896 == 0) ? 0x1 : 0x0))
  t215 = concat(extract<63:8>(v9891), (((v9896 == 0) ? 0x1 : 0x0) & 0x42))
  t216 = zext<?>(v9915)
  t217 = (v9925 * v9865)
  t218 = (v9947 - v9932)
  t219 = (v9963 + v9955)
  t220 = (v9865 - v9932)
  t221 = (v9932 + v9845)
  t222 = (v9981 + v9836)
  t223 = (v10009 + v10021)
  t224 = (v10071 | v6849)
  t225 = (v10073 | v6769)
  t226 = concat(0x0, ((v10092 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v10246)
  t228 = zext<?>(v10249)
  t229 = zext<?>(v10257)
  t230 = zext<?>(v10260)
  t231 = zext<?>(v10268)
  t232 = zext<?>(v10278)
  t233 = zext<?>(v10288)
  t234 = zext<?>(v10296)
  t235 = zext<?>(v10331)
  t236 = (v10339 * v4349)
  t237 = extract<127:64>((zext<?>(v10339) * 0x988143d3e18c3430))
  t238 = (v10353 * v10346)
  t239 = (v10349 | v10355)
  t240 = (v10359 + zext<?>(v10368))
  t241 = (v9845 - v10434)
  t242 = (v10404 + v10442)
  t243 = (v10450 * v7966)
  t244 = (v10430 + v10458)
  t245 = (v10426 - v10462)
  t246 = (v10442 + v9938)
  t247 = (v10492 - v10434)
  t248 = (v10502 - v10458)
  t249 = (v10524 - v10458)
  t250 = (v10548 + v10540)
  t251 = (v10458 + v10434)
  t252 = (v10607 - v10605)
  t253 = (v10617 + v10609)
  t254 = (v10619 * v10627)
  t255 = (v10629 + v10605)
  t256 = (v10641 - v10633)
  t257 = (v10655 - v10633)
  t258 = (v10675 + v10673)
  t259 = (v10633 + v3303)
  t260 = (v10701 + v10693)
  t261 = (v10772 * v10627)
  t262 = (v10764 - v10780)
  t263 = (v10792 + v10784)
  t264 = (v10794 + 0x25fd2)
  t265 = (v10822 + v10814)
  t266 = (v10844 + v10836)
  t267 = (v10866 + v10858)
  t268 = (v10888 + v10780)
  t269 = (v10936 + v10928)
  t270 = (v10938 + v7699)
  t271 = zext<?>(v11034)
  t272 = zext<?>(v11761)
  t273 = zext<?>(v11838)
  t274 = zext<?>(v11915)
  t275 = zext<?>(v12068)
  t276 = zext<?>(v12297)
  t277 = zext<?>(v12336)
  t278 = zext<?>(v12413)
  t279 = zext<?>(v12528)
  t280 = zext<?>(v12567)
  t281 = zext<?>(v12606)
  t282 = (v12863 ^ v12740)
  t283 = (v12872 & v12865)
  t284 = (v12865 >> 0x2a)
  t285 = zext<?>(v13020)
  t286 = zext<?>(v13747)
  t287 = zext<?>(v13824)
  t288 = zext<?>(v13901)
  t289 = zext<?>(v14054)
  t290 = zext<?>(v14283)
  t291 = zext<?>(v14322)
  t292 = zext<?>(v14399)
  t293 = zext<?>(v14514)
  t294 = zext<?>(v14553)
  t295 = zext<?>(v14592)
  t296 = (v14734 << 0x2a)
  t297 = (v14736 | v12966)
  t298 = (v14840 ^ v14743)
  t299 = zext<?>(v15000)
  t300 = zext<?>(v15803)
  t301 = zext<?>(v15880)
  t302 = zext<?>(v16299)
  t303 = zext<?>(v16376)
  t304 = zext<?>(v16491)
  t305 = zext<?>(v16530)
  t306 = zext<?>(v16569)
  t307 = (v16883 ^ v16717)
  t308 = zext<?>(v17027)
  t309 = (v17102 * v17100)
  t310 = (v17108 >> 0x20)
  t311 = (v17117 >> 0x3c)
  t312 = (v17110 >> (zext<64>(extract<7:0>(v17119)) & 0x3f))
  t313 = (v17126 ^ v17104)
  t314 = (v17133 * v17100)
  t315 = (v17140 ^ v17098)
  t316 = (v17151 * v17144)
  t317 = (v17157 ^ v17098)
  t318 = (v17159 ^ v17153)
  t319 = (v17173 * v17144)
  t320 = (v17179 ^ v17175)
  t321 = (v17188 * v17144)
  t322 = (v17194 - v17190)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v3316)
  t408 = extract<55:48>(v3316)
  t409 = extract<47:40>(v3316)
  t410 = extract<39:32>(v3316)
  t411 = extract<31:24>(v3316)
  t412 = extract<23:16>(v3316)
  t413 = extract<15:8>(v3316)
  t414 = extract<63:56>(v3329)
  t415 = extract<55:48>(v3329)
  t416 = extract<47:40>(v3329)
  t417 = extract<39:32>(v3329)
  t418 = extract<31:24>(v3329)
  t419 = extract<23:16>(v3329)
  t420 = extract<15:8>(v3329)
  t421 = extract<63:56>(v3355)
  t422 = extract<55:48>(v3355)
  t423 = extract<47:40>(v3355)
  t424 = extract<39:32>(v3355)
  t425 = extract<31:24>(v3355)
  t426 = extract<23:16>(v3355)
  t427 = extract<15:8>(v3355)
  t428 = extract<63:56>(v3368)
  t429 = extract<55:48>(v3368)
  t430 = extract<47:40>(v3368)
  t431 = extract<39:32>(v3368)
  t432 = extract<31:24>(v3368)
  t433 = extract<23:16>(v3368)
  t434 = extract<15:8>(v3368)
  t435 = extract<63:56>(v3394)
  t436 = extract<55:48>(v3394)
  t437 = extract<47:40>(v3394)
  t438 = extract<39:32>(v3394)
  t439 = extract<31:24>(v3394)
  t440 = extract<23:16>(v3394)
  t441 = extract<15:8>(v3394)
  t442 = extract<63:56>(v3407)
  t443 = extract<55:48>(v3407)
  t444 = extract<47:40>(v3407)
  t445 = extract<39:32>(v3407)
  t446 = extract<31:24>(v3407)
  t447 = extract<23:16>(v3407)
  t448 = extract<15:8>(v3407)
  t449 = extract<63:56>(v3420)
  t450 = extract<55:48>(v3420)
  t451 = extract<47:40>(v3420)
  t452 = extract<39:32>(v3420)
  t453 = extract<31:24>(v3420)
  t454 = extract<23:16>(v3420)
  t455 = extract<15:8>(v3420)
  t456 = extract<63:56>(v3433)
  t457 = extract<55:48>(v3433)
  t458 = extract<47:40>(v3433)
  t459 = extract<39:32>(v3433)
  t460 = extract<31:24>(v3433)
  t461 = extract<23:16>(v3433)
  t462 = extract<15:8>(v3433)
  t463 = extract<63:56>(v3446)
  t464 = extract<55:48>(v3446)
  t465 = extract<47:40>(v3446)
  t466 = extract<39:32>(v3446)
  t467 = extract<31:24>(v3446)
  t468 = extract<23:16>(v3446)
  t469 = extract<15:8>(v3446)
  t470 = extract<63:56>(v3459)
  t471 = extract<55:48>(v3459)
  t472 = extract<47:40>(v3459)
  t473 = extract<39:32>(v3459)
  t474 = extract<31:24>(v3459)
  t475 = extract<23:16>(v3459)
  t476 = extract<15:8>(v3459)
  t477 = extract<63:56>(v3498)
  t478 = extract<55:48>(v3498)
  t479 = extract<47:40>(v3498)
  t480 = extract<39:32>(v3498)
  t481 = extract<31:24>(v3498)
  t482 = extract<23:16>(v3498)
  t483 = extract<15:8>(v3498)
  t484 = extract<63:56>(v5124)
  t485 = extract<55:48>(v5124)
  t486 = extract<47:40>(v5124)
  t487 = extract<39:32>(v5124)
  t488 = extract<31:24>(v5124)
  t489 = extract<23:16>(v5124)
  t490 = extract<15:8>(v5124)
  t491 = extract<63:56>(v6271)
  t492 = extract<55:48>(v6271)
  t493 = extract<47:40>(v6271)
  t494 = extract<39:32>(v6271)
  t495 = extract<31:24>(v6271)
  t496 = extract<23:16>(v6271)
  t497 = extract<15:8>(v6271)
  t498 = extract<31:0>(v6289)
  t499 = extract<63:56>(v6383)
  t500 = extract<55:48>(v6383)
  t501 = extract<47:40>(v6383)
  t502 = extract<39:32>(v6383)
  t503 = extract<31:24>(v6383)
  t504 = extract<23:16>(v6383)
  t505 = extract<15:8>(v6383)
  t506 = extract<31:0>(v6401)
  t507 = extract<63:56>(v6518)
  t508 = extract<55:48>(v6518)
  t509 = extract<47:40>(v6518)
  t510 = extract<39:32>(v6518)
  t511 = extract<31:24>(v6518)
  t512 = extract<23:16>(v6518)
  t513 = extract<15:8>(v6518)
  t514 = extract<31:0>(v6536)
  t515 = ((v6523 == 1) ? 0x1 : 0x0)
  t516 = extract<63:56>(v6610)
  t517 = extract<55:48>(v6610)
  t518 = extract<47:40>(v6610)
  t519 = extract<39:32>(v6610)
  t520 = extract<31:24>(v6610)
  t521 = extract<23:16>(v6610)
  t522 = extract<15:8>(v6610)
  t523 = extract<63:56>(v6769)
  t524 = extract<55:48>(v6769)
  t525 = extract<47:40>(v6769)
  t526 = extract<39:32>(v6769)
  t527 = extract<31:24>(v6769)
  t528 = extract<23:16>(v6769)
  t529 = extract<15:8>(v6769)
  t530 = extract<63:56>(v6849)
  t531 = extract<55:48>(v6849)
  t532 = extract<47:40>(v6849)
  t533 = extract<39:32>(v6849)
  t534 = extract<31:24>(v6849)
  t535 = extract<23:16>(v6849)
  t536 = extract<15:8>(v6849)
  t537 = extract<63:56>(v6929)
  t538 = extract<55:48>(v6929)
  t539 = extract<47:40>(v6929)
  t540 = extract<39:32>(v6929)
  t541 = extract<31:24>(v6929)
  t542 = extract<23:16>(v6929)
  t543 = extract<15:8>(v6929)
  t544 = (0x1 & (((v6276 == 1) ? 0x1 : 0x0) & ((v6388 == 1) ? 0x1 : 0x0)))
  t545 = zext<?>(v6947)
  t546 = (v6948 & v6538)
  t547 = extract<63:56>(v6952)
  t548 = extract<55:48>(v6952)
  t549 = extract<47:40>(v6952)
  t550 = extract<39:32>(v6952)
  t551 = extract<31:24>(v6951)
  t552 = extract<23:16>(v6951)
  t553 = extract<15:8>(v6951)
  t554 = extract<63:56>(v6992)
  t555 = extract<55:48>(v6992)
  t556 = extract<47:40>(v6992)
  t557 = extract<39:32>(v6992)
  t558 = extract<31:24>(v6992)
  t559 = extract<23:16>(v6992)
  t560 = extract<15:8>(v6992)
  t561 = extract<63:56>(v7699)
  t562 = extract<55:48>(v7699)
  t563 = extract<47:40>(v7699)
  t564 = extract<39:32>(v7699)
  t565 = extract<31:24>(v7699)
  t566 = extract<23:16>(v7699)
  t567 = extract<15:8>(v7699)
  t568 = extract<63:56>(v7935)
  t569 = extract<55:48>(v7935)
  t570 = extract<47:40>(v7935)
  t571 = extract<39:32>(v7935)
  t572 = extract<31:24>(v7935)
  t573 = extract<23:16>(v7935)
  t574 = extract<15:8>(v7935)
  t575 = extract<63:56>(v7966)
  t576 = extract<55:48>(v7966)
  t577 = extract<47:40>(v7966)
  t578 = extract<39:32>(v7966)
  t579 = extract<31:24>(v7966)
  t580 = extract<23:16>(v7966)
  t581 = extract<15:8>(v7966)
  t582 = extract<63:56>(v7993)
  t583 = extract<55:48>(v7993)
  t584 = extract<47:40>(v7993)
  t585 = extract<39:32>(v7993)
  t586 = extract<31:24>(v7993)
  t587 = extract<23:16>(v7993)
  t588 = extract<15:8>(v7993)
  t589 = extract<63:56>(v8399)
  t590 = extract<55:48>(v8399)
  t591 = extract<47:40>(v8399)
  t592 = extract<39:32>(v8399)
  t593 = extract<31:24>(v8399)
  t594 = extract<23:16>(v8399)
  t595 = extract<15:8>(v8399)
  t596 = extract<63:56>(v8506)
  t597 = extract<55:48>(v8506)
  t598 = extract<47:40>(v8506)
  t599 = extract<39:32>(v8506)
  t600 = extract<31:24>(v8506)
  t601 = extract<23:16>(v8506)
  t602 = extract<15:8>(v8506)
  t603 = extract<63:56>(v8560)
  t604 = extract<55:48>(v8560)
  t605 = extract<47:40>(v8560)
  t606 = extract<39:32>(v8560)
  t607 = extract<31:24>(v8560)
  t608 = extract<23:16>(v8560)
  t609 = extract<15:8>(v8560)
  t610 = extract<63:56>(v8652)
  t611 = extract<55:48>(v8652)
  t612 = extract<47:40>(v8652)
  t613 = extract<39:32>(v8652)
  t614 = extract<31:24>(v8652)
  t615 = extract<23:16>(v8652)
  t616 = extract<15:8>(v8652)
  t617 = extract<31:0>(v8675)
  t618 = extract<31:0>(v8427)
  t619 = (v8685 - v8677)
  t620 = (v8705 & 0xfffffff)
  t621 = (v8685 & 0xfffffff)
  t622 = (v8696 & 0xfffffff)
  t623 = extract<31:0>(v8736)
  t624 = (v8743 & 0xfffffff)
  t625 = (v8710 - v8718)
  t626 = (v8726 - v8718)
  t627 = (v8765 + extract<31:0>(v8791))
  t628 = (v8810 - v8768)
  t629 = (v8821 - extract<31:0>(v8808))
  t630 = (v8810 & 0xfffffff)
  t631 = (v8830 & 0xfffffff)
  t632 = (v8746 - v8855)
  t633 = extract<31:0>(v8791)
  t634 = (v8904 & 0xfffffff)
  t635 = (v8863 - v8855)
  t636 = (v8768 + extract<31:0>(v8808))
  t637 = -(v8946)
  t638 = (v8955 & 0xfffffff)
  t639 = ((extract<7:0>(v8878) + (((((~(v8785) & ~(v8789)) == 1) ? 0x1 : 0x0) & ((v8918 == 1) ? 0x1 : 0x0)) | (((~(v8896) & ~(v8900)) == 1) ? 0x1 : 0x0))) - ((((((~(v8802) & ~(v8806)) == 1) ? 0x1 : 0x0) & ((v8969 == 1) ? 0x1 : 0x0)) | (((~(v8938) & ~(v8942)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8878)))
  t640 = zext<?>(v9019)
  t641 = extract<63:56>(v9371)
  t642 = extract<55:48>(v9371)
  t643 = extract<47:40>(v9371)
  t644 = extract<39:32>(v9371)
  t645 = extract<31:24>(v9371)
  t646 = extract<23:16>(v9371)
  t647 = extract<15:8>(v9371)
  t648 = extract<63:56>(v9695)
  t649 = extract<55:48>(v9695)
  t650 = extract<47:40>(v9695)
  t651 = extract<39:32>(v9695)
  t652 = extract<31:24>(v9695)
  t653 = extract<23:16>(v9695)
  t654 = extract<15:8>(v9695)
  t655 = (((v9896 == 0) ? 0x1 : 0x0) & 0x42)
  t656 = zext<?>(v9914)
  t657 = extract<63:56>(v10096)
  t658 = extract<55:48>(v10096)
  t659 = extract<47:40>(v10096)
  t660 = extract<39:32>(v10096)
  t661 = extract<31:24>(v10096)
  t662 = extract<23:16>(v10096)
  t663 = extract<15:8>(v10096)
  t664 = extract<63:56>(v10109)
  t665 = extract<55:48>(v10109)
  t666 = extract<47:40>(v10109)
  t667 = extract<39:32>(v10109)
  t668 = extract<31:24>(v10109)
  t669 = extract<23:16>(v10109)
  t670 = extract<15:8>(v10109)
  t671 = extract<63:56>(v10122)
  t672 = extract<55:48>(v10122)
  t673 = extract<47:40>(v10122)
  t674 = extract<39:32>(v10122)
  t675 = extract<31:24>(v10122)
  t676 = extract<23:16>(v10122)
  t677 = extract<15:8>(v10122)
  t678 = extract<63:56>(v10135)
  t679 = extract<55:48>(v10135)
  t680 = extract<47:40>(v10135)
  t681 = extract<39:32>(v10135)
  t682 = extract<31:24>(v10135)
  t683 = extract<23:16>(v10135)
  t684 = extract<15:8>(v10135)
  t685 = extract<63:56>(v10148)
  t686 = extract<55:48>(v10148)
  t687 = extract<47:40>(v10148)
  t688 = extract<39:32>(v10148)
  t689 = extract<31:24>(v10148)
  t690 = extract<23:16>(v10148)
  t691 = extract<15:8>(v10148)
  t692 = extract<63:56>(v10161)
  t693 = extract<55:48>(v10161)
  t694 = extract<47:40>(v10161)
  t695 = extract<39:32>(v10161)
  t696 = extract<31:24>(v10161)
  t697 = extract<23:16>(v10161)
  t698 = extract<15:8>(v10161)
  t699 = extract<63:56>(v9606)
  t700 = extract<55:48>(v9606)
  t701 = extract<47:40>(v9606)
  t702 = extract<39:32>(v9606)
  t703 = extract<31:24>(v9606)
  t704 = extract<23:16>(v9606)
  t705 = extract<15:8>(v9606)
  t706 = extract<63:56>(v9687)
  t707 = extract<55:48>(v9687)
  t708 = extract<47:40>(v9687)
  t709 = extract<39:32>(v9687)
  t710 = extract<31:24>(v9687)
  t711 = extract<23:16>(v9687)
  t712 = extract<15:8>(v9687)
  t713 = extract<63:56>(v10196)
  t714 = extract<55:48>(v10196)
  t715 = extract<47:40>(v10196)
  t716 = extract<39:32>(v10196)
  t717 = extract<31:24>(v10196)
  t718 = extract<23:16>(v10196)
  t719 = extract<15:8>(v10196)
  t720 = extract<63:56>(v9800)
  t721 = extract<55:48>(v9800)
  t722 = extract<47:40>(v9800)
  t723 = extract<39:32>(v9800)
  t724 = extract<31:24>(v9800)
  t725 = extract<23:16>(v9800)
  t726 = extract<15:8>(v9800)
  t727 = extract<63:56>(v9824)
  t728 = extract<55:48>(v9824)
  t729 = extract<47:40>(v9824)
  t730 = extract<39:32>(v9824)
  t731 = extract<31:24>(v9824)
  t732 = extract<23:16>(v9824)
  t733 = extract<15:8>(v9824)
  t734 = extract<63:56>(v10031)
  t735 = extract<55:48>(v10031)
  t736 = extract<47:40>(v10031)
  t737 = extract<39:32>(v10031)
  t738 = extract<31:24>(v10031)
  t739 = extract<23:16>(v10031)
  t740 = extract<15:8>(v10031)
  t741 = (v10246 & 0x1)
  t742 = (v10257 & extract<31:0>(v6536))
  t743 = (v10260 & v10249)
  t744 = (extract<31:0>(v10244) | 0x1)
  t745 = (v10268 | 0x1)
  t746 = (v10288 & v10278)
  t747 = (0x1 & v10296)
  t748 = extract<63:56>(v10374)
  t749 = extract<55:48>(v10374)
  t750 = extract<47:40>(v10374)
  t751 = extract<39:32>(v10374)
  t752 = extract<31:24>(v10374)
  t753 = extract<23:16>(v10374)
  t754 = extract<15:8>(v10374)
  t755 = extract<63:56>(v10366)
  t756 = extract<55:48>(v10366)
  t757 = extract<47:40>(v10366)
  t758 = extract<39:32>(v10366)
  t759 = extract<31:24>(v10366)
  t760 = extract<23:16>(v10366)
  t761 = extract<15:8>(v10366)
  t762 = extract<63:56>(v10586)
  t763 = extract<55:48>(v10586)
  t764 = extract<47:40>(v10586)
  t765 = extract<39:32>(v10586)
  t766 = extract<31:24>(v10586)
  t767 = extract<23:16>(v10586)
  t768 = extract<15:8>(v10586)
  t769 = extract<63:56>(v10717)
  t770 = extract<55:48>(v10717)
  t771 = extract<47:40>(v10717)
  t772 = extract<39:32>(v10717)
  t773 = extract<31:24>(v10717)
  t774 = extract<23:16>(v10717)
  t775 = extract<15:8>(v10717)
  t776 = concat(v10383, v10384, v10385, v10386, v10387, v10388, v10389, v10390, v10394, v10395, v10396, v10397, v10398, v10399, v10400, v10401)
  t777 = extract<63:56>(v10980)
  t778 = extract<55:48>(v10980)
  t779 = extract<47:40>(v10980)
  t780 = extract<39:32>(v10980)
  t781 = extract<31:24>(v10980)
  t782 = extract<23:16>(v10980)
  t783 = extract<15:8>(v10980)
  t784 = extract<63:56>(v10986)
  t785 = extract<55:48>(v10986)
  t786 = extract<47:40>(v10986)
  t787 = extract<39:32>(v10986)
  t788 = extract<31:24>(v10986)
  t789 = extract<23:16>(v10986)
  t790 = extract<15:8>(v10986)
  t791 = extract<63:56>(v10992)
  t792 = extract<55:48>(v10992)
  t793 = extract<47:40>(v10992)
  t794 = extract<39:32>(v10992)
  t795 = extract<31:24>(v10992)
  t796 = extract<23:16>(v10992)
  t797 = extract<15:8>(v10992)
  t798 = extract<63:56>(v11000)
  t799 = extract<55:48>(v11000)
  t800 = extract<47:40>(v11000)
  t801 = extract<39:32>(v11000)
  t802 = extract<31:24>(v11000)
  t803 = extract<23:16>(v11000)
  t804 = extract<15:8>(v11000)
  t805 = extract<63:56>(v11012)
  t806 = extract<55:48>(v11012)
  t807 = extract<47:40>(v11012)
  t808 = extract<39:32>(v11012)
  t809 = extract<31:24>(v11012)
  t810 = extract<23:16>(v11012)
  t811 = extract<15:8>(v11012)
  t812 = extract<63:56>(v11281)
  t813 = extract<55:48>(v11281)
  t814 = extract<47:40>(v11281)
  t815 = extract<39:32>(v11281)
  t816 = extract<31:24>(v11281)
  t817 = extract<23:16>(v11281)
  t818 = extract<15:8>(v11281)
  t819 = extract<63:56>(v11328)
  t820 = extract<55:48>(v11328)
  t821 = extract<47:40>(v11328)
  t822 = extract<39:32>(v11328)
  t823 = extract<31:24>(v11328)
  t824 = extract<23:16>(v11328)
  t825 = extract<15:8>(v11328)
  t826 = extract<63:56>(v11030)
  t827 = extract<55:48>(v11030)
  t828 = extract<47:40>(v11030)
  t829 = extract<39:32>(v11030)
  t830 = extract<31:24>(v11030)
  t831 = extract<23:16>(v11030)
  t832 = extract<15:8>(v11030)
  t833 = extract<63:56>(v11010)
  t834 = extract<55:48>(v11010)
  t835 = extract<47:40>(v11010)
  t836 = extract<39:32>(v11010)
  t837 = extract<31:24>(v11010)
  t838 = extract<23:16>(v11010)
  t839 = extract<15:8>(v11010)
  t840 = extract<63:56>(v11406)
  t841 = extract<55:48>(v11406)
  t842 = extract<47:40>(v11406)
  t843 = extract<39:32>(v11406)
  t844 = extract<31:24>(v11406)
  t845 = extract<23:16>(v11406)
  t846 = extract<15:8>(v11406)
  t847 = extract<63:56>(v11014)
  t848 = extract<55:48>(v11014)
  t849 = extract<47:40>(v11014)
  t850 = extract<39:32>(v11014)
  t851 = extract<31:24>(v11014)
  t852 = extract<23:16>(v11014)
  t853 = extract<15:8>(v11014)
  t854 = extract<63:56>(v11016)
  t855 = extract<55:48>(v11016)
  t856 = extract<47:40>(v11016)
  t857 = extract<39:32>(v11016)
  t858 = extract<31:24>(v11016)
  t859 = extract<23:16>(v11016)
  t860 = extract<15:8>(v11016)
  t861 = extract<63:56>(v11022)
  t862 = extract<55:48>(v11022)
  t863 = extract<47:40>(v11022)
  t864 = extract<39:32>(v11022)
  t865 = extract<31:24>(v11022)
  t866 = extract<23:16>(v11022)
  t867 = extract<15:8>(v11022)
  t868 = extract<63:56>(v11403)
  t869 = extract<55:48>(v11403)
  t870 = extract<47:40>(v11403)
  t871 = extract<39:32>(v11403)
  t872 = extract<31:24>(v11403)
  t873 = extract<23:16>(v11403)
  t874 = extract<15:8>(v11403)
  t875 = extract<63:56>(v11032)
  t876 = extract<55:48>(v11032)
  t877 = extract<47:40>(v11032)
  t878 = extract<39:32>(v11032)
  t879 = extract<31:24>(v11032)
  t880 = extract<23:16>(v11032)
  t881 = extract<15:8>(v11032)
  t882 = extract<63:56>(v11037)
  t883 = extract<55:48>(v11037)
  t884 = extract<47:40>(v11037)
  t885 = extract<39:32>(v11037)
  t886 = extract<31:24>(v11037)
  t887 = extract<23:16>(v11037)
  t888 = extract<15:8>(v11037)
  t889 = concat(v11094, v11095, v11096, v11097, v11098, v11099, v11100, v11101, v11075, v11076, v11077, v11078, v11079, v11080, v11081, v11082)
  t890 = concat(v11124, v11125, v11126, v11127, v11128, v11129, v11130, v11131, v11105, v11106, v11107, v11108, v11109, v11110, v11111, v11112)
  t891 = concat(v11165, v11166, v11167, v11168, v11169, v11170, v11171, v11172, v11154, v11155, v11156, v11157, v11158, v11159, v11160, v11161)
  t892 = concat(v11271, v11272, v11273, v11274, v11275, v11276, v11277, v11278, v11233, v11234, v11235, v11236, v11237, v11238, v11239, v11240)
  t893 = concat(v11461, v11462, v11463, v11464, v11465, v11466, v11467, v11468, v11450, v11451, v11452, v11453, v11454, v11455, v11456, v11457)
  t894 = concat(v11483, v11484, v11485, v11486, v11487, v11488, v11489, v11490, v11472, v11473, v11474, v11475, v11476, v11477, v11478, v11479)
  t895 = concat(v11524, v11525, v11526, v11527, v11528, v11529, v11530, v11531, v11505, v11506, v11507, v11508, v11509, v11510, v11511, v11512)
  t896 = concat(v11584, v11585, v11586, v11587, v11588, v11589, v11590, v11591, v11565, v11566, v11567, v11568, v11569, v11570, v11571, v11572)
  t897 = concat(v11614, v11615, v11616, v11617, v11618, v11619, v11620, v11621, v11595, v11596, v11597, v11598, v11599, v11600, v11601, v11602)
  t898 = concat(v11625, v11626, v11627, v11628, v11629, v11630, v11631, v11632, v11606, v11607, v11608, v11609, v11610, v11611, v11612, v11613)
  t899 = extract<63:56>(v12752)
  t900 = extract<55:48>(v12752)
  t901 = extract<47:40>(v12752)
  t902 = extract<39:32>(v12752)
  t903 = extract<31:24>(v12752)
  t904 = extract<23:16>(v12752)
  t905 = extract<15:8>(v12752)
  t906 = extract<63:56>(v12744)
  t907 = extract<55:48>(v12744)
  t908 = extract<47:40>(v12744)
  t909 = extract<39:32>(v12744)
  t910 = extract<31:24>(v12744)
  t911 = extract<23:16>(v12744)
  t912 = extract<15:8>(v12744)
  t913 = extract<63:56>(v12746)
  t914 = extract<55:48>(v12746)
  t915 = extract<47:40>(v12746)
  t916 = extract<39:32>(v12746)
  t917 = extract<31:24>(v12746)
  t918 = extract<23:16>(v12746)
  t919 = extract<15:8>(v12746)
  t920 = extract<63:56>(v12756)
  t921 = extract<55:48>(v12756)
  t922 = extract<47:40>(v12756)
  t923 = extract<39:32>(v12756)
  t924 = extract<31:24>(v12756)
  t925 = extract<23:16>(v12756)
  t926 = extract<15:8>(v12756)
  t927 = extract<63:56>(v12754)
  t928 = extract<55:48>(v12754)
  t929 = extract<47:40>(v12754)
  t930 = extract<39:32>(v12754)
  t931 = extract<31:24>(v12754)
  t932 = extract<23:16>(v12754)
  t933 = extract<15:8>(v12754)
  t934 = extract<63:56>(v12874)
  t935 = extract<55:48>(v12874)
  t936 = extract<47:40>(v12874)
  t937 = extract<39:32>(v12874)
  t938 = extract<31:24>(v12874)
  t939 = extract<23:16>(v12874)
  t940 = extract<15:8>(v12874)
  t941 = extract<63:56>(v12758)
  t942 = extract<55:48>(v12758)
  t943 = extract<47:40>(v12758)
  t944 = extract<39:32>(v12758)
  t945 = extract<31:24>(v12758)
  t946 = extract<23:16>(v12758)
  t947 = extract<15:8>(v12758)
  t948 = extract<63:56>(v12740)
  t949 = extract<55:48>(v12740)
  t950 = extract<47:40>(v12740)
  t951 = extract<39:32>(v12740)
  t952 = extract<31:24>(v12740)
  t953 = extract<23:16>(v12740)
  t954 = extract<15:8>(v12740)
  t955 = extract<63:56>(v12925)
  t956 = extract<55:48>(v12925)
  t957 = extract<47:40>(v12925)
  t958 = extract<39:32>(v12925)
  t959 = extract<31:24>(v12925)
  t960 = extract<23:16>(v12925)
  t961 = extract<15:8>(v12925)
  t962 = concat(v12618, v12619, v12620, v12621, v12622, v12623, v12624, v12625, v12571, v12572, v12573, v12574, v12575, v12576, v12577, v12578)
  t963 = extract<63:56>(v12966)
  t964 = extract<55:48>(v12966)
  t965 = extract<47:40>(v12966)
  t966 = extract<39:32>(v12966)
  t967 = extract<31:24>(v12966)
  t968 = extract<23:16>(v12966)
  t969 = extract<15:8>(v12966)
  t970 = extract<63:56>(v12972)
  t971 = extract<55:48>(v12972)
  t972 = extract<47:40>(v12972)
  t973 = extract<39:32>(v12972)
  t974 = extract<31:24>(v12972)
  t975 = extract<23:16>(v12972)
  t976 = extract<15:8>(v12972)
  t977 = extract<63:56>(v12978)
  t978 = extract<55:48>(v12978)
  t979 = extract<47:40>(v12978)
  t980 = extract<39:32>(v12978)
  t981 = extract<31:24>(v12978)
  t982 = extract<23:16>(v12978)
  t983 = extract<15:8>(v12978)
  t984 = extract<63:56>(v12986)
  t985 = extract<55:48>(v12986)
  t986 = extract<47:40>(v12986)
  t987 = extract<39:32>(v12986)
  t988 = extract<31:24>(v12986)
  t989 = extract<23:16>(v12986)
  t990 = extract<15:8>(v12986)
  t991 = extract<63:56>(v13016)
  t992 = extract<55:48>(v13016)
  t993 = extract<47:40>(v13016)
  t994 = extract<39:32>(v13016)
  t995 = extract<31:24>(v13016)
  t996 = extract<23:16>(v13016)
  t997 = extract<15:8>(v13016)
  t998 = extract<63:56>(v12996)
  t999 = extract<55:48>(v12996)
  t1000 = extract<47:40>(v12996)
  t1001 = extract<39:32>(v12996)
  t1002 = extract<31:24>(v12996)
  t1003 = extract<23:16>(v12996)
  t1004 = extract<15:8>(v12996)
  t1005 = extract<63:56>(v13000)
  t1006 = extract<55:48>(v13000)
  t1007 = extract<47:40>(v13000)
  t1008 = extract<39:32>(v13000)
  t1009 = extract<31:24>(v13000)
  t1010 = extract<23:16>(v13000)
  t1011 = extract<15:8>(v13000)
  t1012 = extract<63:56>(v13002)
  t1013 = extract<55:48>(v13002)
  t1014 = extract<47:40>(v13002)
  t1015 = extract<39:32>(v13002)
  t1016 = extract<31:24>(v13002)
  t1017 = extract<23:16>(v13002)
  t1018 = extract<15:8>(v13002)
  t1019 = extract<63:56>(v13008)
  t1020 = extract<55:48>(v13008)
  t1021 = extract<47:40>(v13008)
  t1022 = extract<39:32>(v13008)
  t1023 = extract<31:24>(v13008)
  t1024 = extract<23:16>(v13008)
  t1025 = extract<15:8>(v13008)
  t1026 = extract<63:56>(v13389)
  t1027 = extract<55:48>(v13389)
  t1028 = extract<47:40>(v13389)
  t1029 = extract<39:32>(v13389)
  t1030 = extract<31:24>(v13389)
  t1031 = extract<23:16>(v13389)
  t1032 = extract<15:8>(v13389)
  t1033 = extract<63:56>(v13018)
  t1034 = extract<55:48>(v13018)
  t1035 = extract<47:40>(v13018)
  t1036 = extract<39:32>(v13018)
  t1037 = extract<31:24>(v13018)
  t1038 = extract<23:16>(v13018)
  t1039 = extract<15:8>(v13018)
  t1040 = extract<63:56>(v13023)
  t1041 = extract<55:48>(v13023)
  t1042 = extract<47:40>(v13023)
  t1043 = extract<39:32>(v13023)
  t1044 = extract<31:24>(v13023)
  t1045 = extract<23:16>(v13023)
  t1046 = extract<15:8>(v13023)
  t1047 = concat(v13080, v13081, v13082, v13083, v13084, v13085, v13086, v13087, v13061, v13062, v13063, v13064, v13065, v13066, v13067, v13068)
  t1048 = concat(v13110, v13111, v13112, v13113, v13114, v13115, v13116, v13117, v13091, v13092, v13093, v13094, v13095, v13096, v13097, v13098)
  t1049 = concat(v13151, v13152, v13153, v13154, v13155, v13156, v13157, v13158, v13140, v13141, v13142, v13143, v13144, v13145, v13146, v13147)
  t1050 = concat(v13257, v13258, v13259, v13260, v13261, v13262, v13263, v13264, v13219, v13220, v13221, v13222, v13223, v13224, v13225, v13226)
  t1051 = concat(v13447, v13448, v13449, v13450, v13451, v13452, v13453, v13454, v13436, v13437, v13438, v13439, v13440, v13441, v13442, v13443)
  t1052 = concat(v13469, v13470, v13471, v13472, v13473, v13474, v13475, v13476, v13458, v13459, v13460, v13461, v13462, v13463, v13464, v13465)
  t1053 = concat(v13510, v13511, v13512, v13513, v13514, v13515, v13516, v13517, v13491, v13492, v13493, v13494, v13495, v13496, v13497, v13498)
  t1054 = concat(v13570, v13571, v13572, v13573, v13574, v13575, v13576, v13577, v13551, v13552, v13553, v13554, v13555, v13556, v13557, v13558)
  t1055 = concat(v13600, v13601, v13602, v13603, v13604, v13605, v13606, v13607, v13581, v13582, v13583, v13584, v13585, v13586, v13587, v13588)
  t1056 = concat(v13611, v13612, v13613, v13614, v13615, v13616, v13617, v13618, v13592, v13593, v13594, v13595, v13596, v13597, v13598, v13599)
  t1057 = extract<63:56>(v14726)
  t1058 = extract<55:48>(v14726)
  t1059 = extract<47:40>(v14726)
  t1060 = extract<39:32>(v14726)
  t1061 = extract<31:24>(v14726)
  t1062 = extract<23:16>(v14726)
  t1063 = extract<15:8>(v14726)
  t1064 = extract<63:56>(v14732)
  t1065 = extract<55:48>(v14732)
  t1066 = extract<47:40>(v14732)
  t1067 = extract<39:32>(v14732)
  t1068 = extract<31:24>(v14732)
  t1069 = extract<23:16>(v14732)
  t1070 = extract<15:8>(v14732)
  t1071 = extract<63:56>(v14842)
  t1072 = extract<55:48>(v14842)
  t1073 = extract<47:40>(v14842)
  t1074 = extract<39:32>(v14842)
  t1075 = extract<31:24>(v14842)
  t1076 = extract<23:16>(v14842)
  t1077 = extract<15:8>(v14842)
  t1078 = concat(v14604, v14605, v14606, v14607, v14608, v14609, v14610, v14611, v14557, v14558, v14559, v14560, v14561, v14562, v14563, v14564)
  t1079 = extract<63:56>(v14952)
  t1080 = extract<55:48>(v14952)
  t1081 = extract<47:40>(v14952)
  t1082 = extract<39:32>(v14952)
  t1083 = extract<31:24>(v14952)
  t1084 = extract<23:16>(v14952)
  t1085 = extract<15:8>(v14952)
  t1086 = extract<63:56>(v14958)
  t1087 = extract<55:48>(v14958)
  t1088 = extract<47:40>(v14958)
  t1089 = extract<39:32>(v14958)
  t1090 = extract<31:24>(v14958)
  t1091 = extract<23:16>(v14958)
  t1092 = extract<15:8>(v14958)
  t1093 = extract<63:56>(v14996)
  t1094 = extract<55:48>(v14996)
  t1095 = extract<47:40>(v14996)
  t1096 = extract<39:32>(v14996)
  t1097 = extract<31:24>(v14996)
  t1098 = extract<23:16>(v14996)
  t1099 = extract<15:8>(v14996)
  t1100 = extract<63:56>(v14980)
  t1101 = extract<55:48>(v14980)
  t1102 = extract<47:40>(v14980)
  t1103 = extract<39:32>(v14980)
  t1104 = extract<31:24>(v14980)
  t1105 = extract<23:16>(v14980)
  t1106 = extract<15:8>(v14980)
  t1107 = extract<63:56>(v14982)
  t1108 = extract<55:48>(v14982)
  t1109 = extract<47:40>(v14982)
  t1110 = extract<39:32>(v14982)
  t1111 = extract<31:24>(v14982)
  t1112 = extract<23:16>(v14982)
  t1113 = extract<15:8>(v14982)
  t1114 = extract<63:56>(v14988)
  t1115 = extract<55:48>(v14988)
  t1116 = extract<47:40>(v14988)
  t1117 = extract<39:32>(v14988)
  t1118 = extract<31:24>(v14988)
  t1119 = extract<23:16>(v14988)
  t1120 = extract<15:8>(v14988)
  t1121 = extract<63:56>(v15369)
  t1122 = extract<55:48>(v15369)
  t1123 = extract<47:40>(v15369)
  t1124 = extract<39:32>(v15369)
  t1125 = extract<31:24>(v15369)
  t1126 = extract<23:16>(v15369)
  t1127 = extract<15:8>(v15369)
  t1128 = concat(v15090, v15091, v15092, v15093, v15094, v15095, v15096, v15097, v15071, v15072, v15073, v15074, v15075, v15076, v15077, v15078)
  t1129 = concat(v15131, v15132, v15133, v15134, v15135, v15136, v15137, v15138, v15120, v15121, v15122, v15123, v15124, v15125, v15126, v15127)
  t1130 = concat(v15449, v15450, v15451, v15452, v15453, v15454, v15455, v15456, v15438, v15439, v15440, v15441, v15442, v15443, v15444, v15445)
  t1131 = concat(v15490, v15491, v15492, v15493, v15494, v15495, v15496, v15497, v15471, v15472, v15473, v15474, v15475, v15476, v15477, v15478)
  t1132 = concat(v15550, v15551, v15552, v15553, v15554, v15555, v15556, v15557, v15531, v15532, v15533, v15534, v15535, v15536, v15537, v15538)
  t1133 = concat(v15580, v15581, v15582, v15583, v15584, v15585, v15586, v15587, v15561, v15562, v15563, v15564, v15565, v15566, v15567, v15568)
  t1134 = concat(v15591, v15592, v15593, v15594, v15595, v15596, v15597, v15598, v15572, v15573, v15574, v15575, v15576, v15577, v15578, v15579)
  t1135 = extract<63:56>(v16733)
  t1136 = extract<55:48>(v16733)
  t1137 = extract<47:40>(v16733)
  t1138 = extract<39:32>(v16733)
  t1139 = extract<31:24>(v16733)
  t1140 = extract<23:16>(v16733)
  t1141 = extract<15:8>(v16733)
  t1142 = extract<63:56>(v16721)
  t1143 = extract<55:48>(v16721)
  t1144 = extract<47:40>(v16721)
  t1145 = extract<39:32>(v16721)
  t1146 = extract<31:24>(v16721)
  t1147 = extract<23:16>(v16721)
  t1148 = extract<15:8>(v16721)
  t1149 = extract<63:56>(v16731)
  t1150 = extract<55:48>(v16731)
  t1151 = extract<47:40>(v16731)
  t1152 = extract<39:32>(v16731)
  t1153 = extract<31:24>(v16731)
  t1154 = extract<23:16>(v16731)
  t1155 = extract<15:8>(v16731)
  t1156 = extract<63:56>(v16735)
  t1157 = extract<55:48>(v16735)
  t1158 = extract<47:40>(v16735)
  t1159 = extract<39:32>(v16735)
  t1160 = extract<31:24>(v16735)
  t1161 = extract<23:16>(v16735)
  t1162 = extract<15:8>(v16735)
  t1163 = extract<63:56>(v16737)
  t1164 = extract<55:48>(v16737)
  t1165 = extract<47:40>(v16737)
  t1166 = extract<39:32>(v16737)
  t1167 = extract<31:24>(v16737)
  t1168 = extract<23:16>(v16737)
  t1169 = extract<15:8>(v16737)
  t1170 = extract<63:56>(v16885)
  t1171 = extract<55:48>(v16885)
  t1172 = extract<47:40>(v16885)
  t1173 = extract<39:32>(v16885)
  t1174 = extract<31:24>(v16885)
  t1175 = extract<23:16>(v16885)
  t1176 = extract<15:8>(v16885)
  t1177 = extract<63:56>(v16717)
  t1178 = extract<55:48>(v16717)
  t1179 = extract<47:40>(v16717)
  t1180 = extract<39:32>(v16717)
  t1181 = extract<31:24>(v16717)
  t1182 = extract<23:16>(v16717)
  t1183 = extract<15:8>(v16717)
  t1184 = concat(v16581, v16582, v16583, v16584, v16585, v16586, v16587, v16588, v16534, v16535, v16536, v16537, v16538, v16539, v16540, v16541)
  t1185 = extract<63:56>(v16993)
  t1186 = extract<55:48>(v16993)
  t1187 = extract<47:40>(v16993)
  t1188 = extract<39:32>(v16993)
  t1189 = extract<31:24>(v16993)
  t1190 = extract<23:16>(v16993)
  t1191 = extract<15:8>(v16993)
  t1192 = extract<63:56>(v17023)
  t1193 = extract<55:48>(v17023)
  t1194 = extract<47:40>(v17023)
  t1195 = extract<39:32>(v17023)
  t1196 = extract<31:24>(v17023)
  t1197 = extract<23:16>(v17023)
  t1198 = extract<15:8>(v17023)
  t1199 = extract<7:0>(v17190)
  t1200 = (0x2 * extract<7:0>(v17190))
  t1201 = (0x3 * extract<7:0>(v17190))
  t1202 = (0x4 * extract<7:0>(v17190))
  t1203 = (0x5 * extract<7:0>(v17190))
  t1204 = (0x6 * extract<7:0>(v17190))
  t1205 = (0x7 * extract<7:0>(v17190))
  t1206 = (0x8 * extract<7:0>(v17190))
  t1207 = (0x9 * extract<7:0>(v17190))
  t1208 = (0xa * extract<7:0>(v17190))
  t1209 = (0xb * extract<7:0>(v17190))
  t1210 = (0xc * extract<7:0>(v17190))
  t1211 = (0xd * extract<7:0>(v17190))
  t1212 = (0xe * extract<7:0>(v17190))
  t1213 = (0xf * extract<7:0>(v17190))
  t1214 = (0x10 * extract<7:0>(v17190))
  t1215 = (0x11 * extract<7:0>(v17190))
  t1216 = (0x12 * extract<7:0>(v17190))
  t1217 = (0x13 * extract<7:0>(v17190))
  t1218 = (0x14 * extract<7:0>(v17190))
  t1219 = (0x15 * extract<7:0>(v17190))
  t1220 = (0x16 * extract<7:0>(v17190))
  t1221 = (0x17 * extract<7:0>(v17190))
  t1222 = (0x18 * extract<7:0>(v17190))
  t1223 = (0x19 * extract<7:0>(v17190))
  t1224 = (0x1a * extract<7:0>(v17190))
  t1225 = (0x1b * extract<7:0>(v17190))
  t1226 = (0x1c * extract<7:0>(v17190))
  t1227 = (0x1d * extract<7:0>(v17190))
  t1228 = (0x1e * extract<7:0>(v17190))
  t1229 = (0x1f * extract<7:0>(v17190))
  t1230 = (0x20 * extract<7:0>(v17190))
  t1231 = (0x21 * extract<7:0>(v17190))
  t1232 = (0x22 * extract<7:0>(v17190))
  t1233 = (0x23 * extract<7:0>(v17190))
  t1234 = (0x24 * extract<7:0>(v17190))
  t1235 = (0x25 * extract<7:0>(v17190))
  t1236 = (0x26 * extract<7:0>(v17190))
  t1237 = (0x27 * extract<7:0>(v17190))
  t1238 = (0x28 * extract<7:0>(v17190))
  t1239 = (0x29 * extract<7:0>(v17190))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417ff866: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428d2649: mov rbp, rsp
    rbp = v2770;

    // 0x1428d2653: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1428d265b: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1428d2663: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428d2699: mov r8, r14
    r8 = v2794;

    // 0x1428d269c: xor r8, rdi
    r8 = v2827;

    // 0x1428d26a3: mov rcx, r8
    rcx = v2838;

    // 0x1428d26aa: mov r9, r8
    r9 = v2838;

    // 0x1428d26b7: mov r15, r9
    r15 = v2867;

    // 0x1428d26c4: mov r9, r14
    r9 = v2794;

    // 0x1428d26c7: xor r9, r8
    r9 = v2876;

    // 0x1428d26ce: mov rcx, r9
    rcx = v2887;

    // 0x1428d26d5: mov r10, r9
    r10 = v2887;

    // 0x1428d2710: mov r9, r14
    r9 = v2794;

    // 0x1428d2713: xor r9, rdi
    r9 = v2967;

    // 0x1428d271a: mov rcx, r9
    rcx = v2978;

    // 0x1428d2721: mov r10, r9
    r10 = v2978;

    // 0x1428d2755: or rcx, r8
    rcx = v2947;

    // 0x1428d2766: mov r9, r14
    r9 = v2794;

    // 0x1428d2769: xor r9, r8
    r9 = v3081;

    // 0x1428d2770: mov rcx, r9
    rcx = v3092;

    // 0x1428d2777: mov r10, r9
    r10 = v3092;

    // 0x1428d27b7: imul rcx, r8
    rcx = v3180;

    // 0x1428d27bb: mov r15, r8
    r15 = v3173;

    // 0x1428d27eb: mov r9, r8
    r9 = v3232;

    // 0x1428d2801: mov r8, r11
    r8 = v2792;

    // 0x1428d2807: imul rsi, r9
    rsi = v3254;

    // 0x1428d2815: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1428d2820: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1428d2829: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1428d2841: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1428d284a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1428d2859: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1428d2868: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1428d2877: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1428d2886: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1428d2895: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1428d28a4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1428d28b3: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1428d28e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1428d2921: imul rax, r15
    rax = v3545;

    // 0x1428d292b: mov rdx, r8
    rdx = v3270;

    // 0x1428d293b: imul rcx, r9
    rcx = v3565;

    // 0x1428d294f: mov rax, rdi
    rax = v3238;

    // 0x1428d29a4: add r8, rcx
    r8 = v3718;

    // 0x1428d29a7: mov rsi, r14
    rsi = v2794;

    // 0x1428d29b8: mov rax, rsi
    rax = v3736;

    // 0x1428d29be: mov r10, rax
    r10 = v3747;

    // 0x1428d29d5: mov rsi, r14
    rsi = v2794;

    // 0x1428d29d8: mov rax, r14
    rax = v2794;

    // 0x1428d29f6: mov rcx, rax
    rcx = v3799;

    // 0x1428d29ff: add rcx, r10
    rcx = v3752;

    // 0x1428d2a24: lea r9, [rcx + rax]
    r9 = v3853;

    // 0x1428d2a32: add rax, rcx
    rax = v3857;

    // 0x1428d2a45: mov r10, rax
    r10 = v3859;

    // 0x1428d2a4e: mov r11, rcx
    r11 = v3822;

    // 0x1428d2a68: mov r11, r9
    r11 = v3924;

    // 0x1428d2aa0: mov rsi, rcx
    rsi = v4037;

    // 0x1428d2ab4: mov r14, rbx
    r14 = v2796;

    // 0x1428d2b10: sub rdx, rcx
    rdx = v4145;

    // 0x1428d2b20: mov r15, qword ptr [rbp - 0x100]
    r15 = v3270;

    // 0x1428d2b2a: add rax, rcx
    rax = v4173;

    // 0x1428d2b31: add rax, rsi
    rax = v4181;

    // 0x1428d2b4d: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2794;

    // 0x1428d2b65: add rcx, rax
    rcx = v4215;

    // 0x1428d2b72: imul rax, qword ptr [rbp - 0x28]
    rax = t1;

    // 0x1428d2b7e: sub rax, rdx
    rax = t2;

    // 0x1428d2b81: add rax, rcx
    rax = t3;

    // 0x1428d2b84: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3459;

    // 0x1428d2b8b: sub rbx, rdx
    rbx = t4;

    // 0x1428d2b8e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3234;

    // 0x1428d2b95: imul rcx, rbx
    rcx = v4256;

    // 0x1428d2b99: sub rax, rcx
    rax = t5;

    // 0x1428d2ba6: add rsi, rax
    rsi = t6;

    // 0x1428d2ba9: mov r8, rbx
    r8 = v4256;

    // 0x1428d2baf: add rdx, rcx
    rdx = t7;

    // 0x1428d2bb7: add rdx, rsi
    rdx = v4298;

    // 0x1428d2bba: sub r8, rsi
    r8 = v4290;

    // 0x1428d2bc2: mov r11, rdi
    r11 = v4121;

    // 0x1428d2bd2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3485;

    // 0x1428d2bd9: sub rax, rsi
    rax = v4345;

    // 0x1428d2bdc: mov rcx, rax
    rcx = v4349;

    // 0x1428d2beb: mov r10, qword ptr [rbp - 0x160]
    r10 = v3472;

    // 0x1428d2bf2: sbb rax, r10
    rax = v4370;

    // 0x1428d2bfc: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3660;

    // 0x1428d2c03: or rdi, r11
    rdi = v4393;

    // 0x1428d2c06: imul rax, rdi
    rax = v4374;

    // 0x1428d2c0a: imul rcx, rdi
    rcx = v4357;

    // 0x1428d2c0e: add rcx, rsi
    rcx = v4406;

    // 0x1428d2c11: adc rax, r10
    rax = v4402;

    // 0x1428d2c1e: mov rsi, r15
    rsi = v4171;

    // 0x1428d2c63: mov r11, rcx
    r11 = v4478;

    // 0x1428d2c66: mov r13, rcx
    r13 = v4478;

    // 0x1428d2c69: xor r11, r10
    r11 = v4482;

    // 0x1428d2c70: mov rcx, r11
    rcx = v4495;

    // 0x1428d2c77: mov r9, r11
    r9 = v4495;

    // 0x1428d2c95: mov r12, r13
    r12 = v4486;

    // 0x1428d2c98: xor r12, r15
    r12 = v4531;

    // 0x1428d2c9f: mov rcx, r12
    rcx = v4553;

    // 0x1428d2ca6: mov r11, r12
    r11 = v4553;

    // 0x1428d2ce1: mov r15, r13
    r15 = v4486;

    // 0x1428d2ceb: xor r15, r9
    r15 = v4633;

    // 0x1428d2cf2: mov rcx, r15
    rcx = v4655;

    // 0x1428d2cf9: mov r12, r15
    r12 = v4655;

    // 0x1428d2d46: mov r9, r13
    r9 = v4486;

    // 0x1428d2d49: xor r9, r8
    r9 = v4779;

    // 0x1428d2d50: mov rcx, r9
    rcx = v4790;

    // 0x1428d2d57: mov r10, r9
    r10 = v4790;

    // 0x1428d2d94: mov r8, rcx
    r8 = v4871;

    // 0x1428d2d9e: mov r10, r9
    r10 = v4884;

    // 0x1428d2dab: mov rcx, r10
    rcx = v4890;

    // 0x1428d2dae: sub rcx, rax
    rcx = v4898;

    // 0x1428d2db1: add rax, r12
    rax = v4888;

    // 0x1428d2db4: imul rcx, rdi
    rcx = v4900;

    // 0x1428d2e12: add rcx, rbx
    rcx = t8;

    // 0x1428d2e1f: add rax, rcx
    rax = t9;

    // 0x1428d2e3f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3234;

    // 0x1428d2e46: imul rax, r15
    rax = v5020;

    // 0x1428d2e4a: add r9, rax
    r9 = t10;

    // 0x1428d2e51: mov rcx, r12
    rcx = v4888;

    // 0x1428d2e54: sub rcx, r9
    rcx = t11;

    // 0x1428d2e57: mov r11, r9
    r11 = v5061;

    // 0x1428d2e5a: add rcx, rdx
    rcx = v5075;

    // 0x1428d2e6a: add rdx, rbx
    rdx = t12;

    // 0x1428d2e6d: sub rdx, rax
    rdx = t13;

    // 0x1428d2e70: mov r9, qword ptr [rbp - 0x10]
    r9 = v3690;

    // 0x1428d2e78: add r11, rcx
    r11 = v5083;

    // 0x1428d2e7f: sub rdx, rcx
    rdx = v5110;

    // 0x1428d2e8c: add rbx, rdx
    rbx = t14;

    // 0x1428d2eb9: mov r9, rdx
    r9 = v5216;

    // 0x1428d2f07: mov rax, r10
    rax = v4890;

    // 0x1428d2f0a: sub rax, r13
    rax = v5314;

    // 0x1428d2f0d: imul rax, rdi
    rax = v5316;

    // 0x1428d2f1c: mov rax, r10
    rax = v4890;

    // 0x1428d2f1f: sub rax, rcx
    rax = v5343;

    // 0x1428d2f22: imul rax, rdi
    rax = v5345;

    // 0x1428d2f2e: sub r10, rdx
    r10 = v4890;

    // 0x1428d2f31: mov rsi, rdx
    rsi = v5368;

    // 0x1428d2f34: imul r10, rdi
    r10 = v5372;

    // 0x1428d2f49: mov rax, r12
    rax = v4888;

    // 0x1428d2f4c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3381;

    // 0x1428d2f66: mov r10, r11
    r10 = v5428;

    // 0x1428d2f69: imul r10, qword ptr [rbp - 0x70]
    r10 = v5436;

    // 0x1428d2f8e: add r13, r12
    r13 = v4888;

    // 0x1428d2f91: mov rax, qword ptr [rbp - 0x40]
    rax = v4121;

    // 0x1428d2fb2: add rcx, r12
    rcx = v4888;

    // 0x1428d2fbc: add rsi, r12
    rsi = v4888;

    // 0x1428d2fc6: imul rdi, r15
    rdi = v5469;

    // 0x1428d2fca: mov r12, r15
    r12 = v5055;

    // 0x1428d2fdb: mov r15, rdx
    r15 = v5408;

    // 0x1428d2fec: mov r9, rcx
    r9 = v5571;

    // 0x1428d3039: add rax, r11
    rax = v5428;

    // 0x1428d3042: mov r9, qword ptr [rbp - 0x10]
    r9 = v3690;

    // 0x1428d305d: sub rcx, rax
    rcx = v5764;

    // 0x1428d3073: add r8, rax
    r8 = v5798;

    // 0x1428d3076: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4121;

    // 0x1428d307e: add r8, rdx
    r8 = v5806;

    // 0x1428d30af: mov r8, r12
    r8 = v5567;

    // 0x1428d30b2: imul rax, r12
    rax = v5867;

    // 0x1428d30ea: sub rcx, rsi
    rcx = v5929;

    // 0x1428d3101: add rax, rsi
    rax = v5955;

    // 0x1428d3111: mov r10, rcx
    r10 = v5973;

    // 0x1428d311e: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1428d3125: xor rsi, rax
    rsi = v5983;

    // 0x1428d312c: mov rcx, rsi
    rcx = v5994;

    // 0x1428d3133: mov r9, rsi
    r9 = v5994;

    // 0x1428d3141: add r10, rdx
    r10 = v5981;

    // 0x1428d3159: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3446;

    // 0x1428d3160: mov rsi, rdi
    rsi = v6059;

    // 0x1428d3163: xor rsi, rdx
    rsi = t15;

    // 0x1428d3166: imul rsi, rdx
    rsi = t16;

    // 0x1428d316a: mov rcx, rsi
    rcx = v6070;

    // 0x1428d316d: shr rcx, 0x3c
    rcx = t17;

    // 0x1428d3171: mov rax, rsi
    rax = v6070;

    // 0x1428d3174: shr rax, 0x20
    rax = t18;

    // 0x1428d3178: shr rax, cl
    rax = t19;

    // 0x1428d3186: xor rax, rsi
    rax = t20;

    // 0x1428d3189: imul rax, rdx
    rax = t21;

    // 0x1428d3197: mov rsi, rdi
    rsi = v6059;

    // 0x1428d319a: mov r12, rdi
    r12 = v6059;

    // 0x1428d319d: xor rsi, rdx
    rsi = t22;

    // 0x1428d31a0: imul rsi, rdx
    rsi = t23;

    // 0x1428d31a4: mov rcx, rsi
    rcx = v6141;

    // 0x1428d31a7: shr rcx, 0x3c
    rcx = t24;

    // 0x1428d31ab: mov rdi, rsi
    rdi = v6141;

    // 0x1428d31ae: shr rdi, 0x20
    rdi = t25;

    // 0x1428d31b2: shr rdi, cl
    rdi = t26;

    // 0x1428d31b5: xor rdi, rsi
    rdi = t27;

    // 0x1428d31b8: imul rdi, rdx
    rdi = t28;

    // 0x1428d31c9: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6183;

    // 0x1428d31e8: mov r10, r8
    r10 = v5875;

    // 0x1428d31f8: imul rbx, rcx
    rbx = v6243;

    // 0x1428d31fc: xor rdi, rax
    rdi = t29;

    // 0x1428d320b: xor rsi, rdi
    rsi = t30;

    // 0x1428d3215: sete cl
    rcx = t31;

    // 0x1428d3218: mov r15d, ecx
    r15 = t32;

    // 0x1428d322b: mov rdi, r12
    rdi = v6132;

    // 0x1428d322e: xor rdi, rsi
    rdi = t33;

    // 0x1428d3231: imul rdi, rsi
    rdi = t34;

    // 0x1428d3235: mov rcx, rdi
    rcx = v6312;

    // 0x1428d3238: shr rcx, 0x3c
    rcx = t35;

    // 0x1428d323c: mov r8, rdi
    r8 = v6312;

    // 0x1428d323f: shr r8, 0x20
    r8 = t36;

    // 0x1428d3243: shr r8, cl
    r8 = t37;

    // 0x1428d3246: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4982;

    // 0x1428d324a: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5324;

    // 0x1428d3255: xor r8, rdi
    r8 = t38;

    // 0x1428d3258: imul r8, rsi
    r8 = t39;

    // 0x1428d325c: xor r8, rax
    r8 = t40;

    // 0x1428d326b: xor rsi, r8
    rsi = t41;

    // 0x1428d3275: sete cl
    rcx = t42;

    // 0x1428d3278: mov r13d, ecx
    r13 = t43;

    // 0x1428d328b: mov rdi, r12
    rdi = v6132;

    // 0x1428d328e: xor rdi, rsi
    rdi = t44;

    // 0x1428d3291: imul rdi, rsi
    rdi = t45;

    // 0x1428d3295: mov rcx, rdi
    rcx = v6424;

    // 0x1428d3298: shr rcx, 0x3c
    rcx = t46;

    // 0x1428d329c: mov r9, rdi
    r9 = v6424;

    // 0x1428d329f: shr r9, 0x20
    r9 = t47;

    // 0x1428d32a3: shr r9, cl
    r9 = t48;

    // 0x1428d32a6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5226;

    // 0x1428d32ad: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5510;

    // 0x1428d32be: xor r9, rdi
    r9 = t49;

    // 0x1428d32c1: imul r9, rsi
    r9 = t50;

    // 0x1428d32c5: mov ecx, r15d
    rcx = t32;

    // 0x1428d32c8: and cl, r13b
    rcx = t51;

    // 0x1428d32ce: and sil, cl
    rsi = t52;

    // 0x1428d32d1: xor r9, rax
    r9 = t53;

    // 0x1428d32e0: xor rdi, r9
    rdi = t54;

    // 0x1428d32ea: sete cl
    rcx = t55;

    // 0x1428d32ed: mov r11d, ecx
    r11 = t56;

    // 0x1428d3300: mov r9, r12
    r9 = v6132;

    // 0x1428d3303: xor r9, rdi
    r9 = t57;

    // 0x1428d3306: imul r9, rdi
    r9 = t58;

    // 0x1428d330a: mov rcx, r9
    rcx = v6559;

    // 0x1428d330d: shr rcx, 0x3c
    rcx = t59;

    // 0x1428d3311: mov r10, r9
    r10 = v6559;

    // 0x1428d3314: shr r10, 0x20
    r10 = t60;

    // 0x1428d3318: shr r10, cl
    r10 = t61;

    // 0x1428d331b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5124;

    // 0x1428d331f: mov r14, qword ptr [rbp - 0x98]
    r14 = v5487;

    // 0x1428d332a: xor r10, r9
    r10 = t62;

    // 0x1428d332d: imul r10, rdi
    r10 = t63;

    // 0x1428d3331: xor r10, rax
    r10 = t64;

    // 0x1428d333e: mov rdx, r10
    rdx = v6610;

    // 0x1428d3341: sub rdx, rbx
    rdx = t65;

    // 0x1428d334e: mov r10, qword ptr [rbp - 0x38]
    r10 = v3355;

    // 0x1428d3352: mov r8, r10
    r8 = v6648;

    // 0x1428d3355: xor r8, rdi
    r8 = t66;

    // 0x1428d3358: imul r8, rdi
    r8 = t67;

    // 0x1428d335c: mov rcx, r8
    rcx = v6659;

    // 0x1428d335f: shr rcx, 0x3c
    rcx = t68;

    // 0x1428d3363: mov rax, r8
    rax = v6659;

    // 0x1428d3366: shr rax, 0x20
    rax = t69;

    // 0x1428d336a: shr rax, cl
    rax = t70;

    // 0x1428d3377: add r14, rdx
    r14 = t71;

    // 0x1428d337a: xor rax, r8
    rax = t72;

    // 0x1428d337d: imul rax, rdi
    rax = t73;

    // 0x1428d338b: mov rdi, r10
    rdi = v6648;

    // 0x1428d338e: xor rdi, rdx
    rdi = t74;

    // 0x1428d3391: imul rdi, rdx
    rdi = t75;

    // 0x1428d3395: mov rcx, rdi
    rcx = v6720;

    // 0x1428d3398: shr rcx, 0x3c
    rcx = t76;

    // 0x1428d339c: mov r8, rdi
    r8 = v6720;

    // 0x1428d339f: shr r8, 0x20
    r8 = t77;

    // 0x1428d33a3: shr r8, cl
    r8 = t78;

    // 0x1428d33a6: xor r8, rdi
    r8 = t79;

    // 0x1428d33a9: imul r8, rdx
    r8 = t80;

    // 0x1428d33ad: xor r8, rax
    r8 = t81;

    // 0x1428d33ba: xor rcx, r8
    rcx = t82;

    // 0x1428d33bd: mov r9, rcx
    r9 = v6769;

    // 0x1428d33d1: mov rdi, r10
    rdi = v6648;

    // 0x1428d33d4: xor rdi, rdx
    rdi = t83;

    // 0x1428d33d7: imul rdi, rdx
    rdi = t84;

    // 0x1428d33db: mov rcx, rdi
    rcx = v6800;

    // 0x1428d33de: shr rcx, 0x3c
    rcx = t85;

    // 0x1428d33e2: mov r8, rdi
    r8 = v6800;

    // 0x1428d33e5: shr r8, 0x20
    r8 = t86;

    // 0x1428d33e9: shr r8, cl
    r8 = t87;

    // 0x1428d33ec: xor r8, rdi
    r8 = t88;

    // 0x1428d33ef: imul r8, rdx
    r8 = t89;

    // 0x1428d33f3: xor r8, rax
    r8 = t90;

    // 0x1428d3400: xor rcx, r8
    rcx = t91;

    // 0x1428d3403: mov r15, rcx
    r15 = v6849;

    // 0x1428d3417: mov r8, r10
    r8 = v6648;

    // 0x1428d341a: xor r8, rdx
    r8 = t92;

    // 0x1428d341d: imul r8, rdx
    r8 = t93;

    // 0x1428d3421: mov rcx, r8
    rcx = v6880;

    // 0x1428d3424: shr rcx, 0x3c
    rcx = t94;

    // 0x1428d3428: mov rdi, r8
    rdi = v6880;

    // 0x1428d342b: shr rdi, 0x20
    rdi = t95;

    // 0x1428d342f: shr rdi, cl
    rdi = t96;

    // 0x1428d3432: xor rdi, r8
    rdi = t97;

    // 0x1428d3435: imul rdi, rdx
    rdi = t98;

    // 0x1428d3439: xor rdi, rax
    rdi = t99;

    // 0x1428d3446: xor rcx, rdi
    rcx = t100;

    // 0x1428d3450: movzx eax, sil
    rax = t101;

    // 0x1428d3454: and eax, r11d
    rax = t102;

    // 0x1428d345b: imul r14, rax
    r14 = t103;

    // 0x1428d345f: mov rax, r15
    rax = v6856;

    // 0x1428d3462: or rax, r9
    rax = t104;

    // 0x1428d3465: or rax, rcx
    rax = t105;

    // 0x1428d3468: setne dl
    rdx = t106;

    // 0x1428d346b: add r14, rbx
    r14 = t107;

    // 0x1428d346e: mov rax, qword ptr [rbp - 0x10]
    rax = v3690;

    // 0x1428d3474: mov r9, qword ptr [rbp - 0x20]
    r9 = v4882;

    // 0x1428d3489: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4486;

    // 0x1428d3490: xor rdi, rax
    rdi = v7029;

    // 0x1428d3497: mov rcx, rdi
    rcx = v7040;

    // 0x1428d349e: mov rsi, rdi
    rsi = v7040;

    // 0x1428d34bd: sub r10, r14
    r10 = t108;

    // 0x1428d34cb: sub rsi, r14
    rsi = t109;

    // 0x1428d34ce: mov rax, r14
    rax = v6992;

    // 0x1428d34d5: sub rsi, r10
    rsi = v7114;

    // 0x1428d34e2: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3342;

    // 0x1428d34e9: mov r8, r13
    r8 = v7145;

    // 0x1428d34f3: mov rcx, r8
    rcx = v7156;

    // 0x1428d34fa: mov rbx, r8
    rbx = v7156;

    // 0x1428d350e: add rdx, rsi
    rdx = t110;

    // 0x1428d3522: mov rdi, r13
    rdi = v7145;

    // 0x1428d352c: mov rcx, rdi
    rcx = v7217;

    // 0x1428d3533: mov r8, rdi
    r8 = v7217;

    // 0x1428d3548: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4121;

    // 0x1428d3553: add r14, rax
    r14 = v7122;

    // 0x1428d3560: sub r11, r14
    r11 = t111;

    // 0x1428d358c: mov rdi, r13
    rdi = v7145;

    // 0x1428d358f: mov rax, r13
    rax = v7145;

    // 0x1428d3599: mov rcx, rdi
    rcx = v7341;

    // 0x1428d35a0: mov r8, rdi
    r8 = v7341;

    // 0x1428d35c1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5353;

    // 0x1428d35c5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5525;

    // 0x1428d35cc: mov r13, qword ptr [rcx + rsi]
    r13 = v6341;

    // 0x1428d35d0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5382;

    // 0x1428d35d4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5544;

    // 0x1428d35db: mov rcx, qword ptr [rcx + rsi]
    rcx = v6341;

    // 0x1428d35e6: sete r15b
    r15 = t112;

    // 0x1428d35f8: mov rdi, rax
    rdi = v7332;

    // 0x1428d3602: mov rcx, rdi
    rcx = v7438;

    // 0x1428d3609: mov r9, rdi
    r9 = v7438;

    // 0x1428d361d: mov r8, qword ptr [rbp - 0x80]
    r8 = v5820;

    // 0x1428d3621: mov r12, qword ptr [rbp - 0x78]
    r12 = v6027;

    // 0x1428d3652: mov rdi, rax
    rdi = v7332;

    // 0x1428d3655: mov r12, rax
    r12 = v7332;

    // 0x1428d365f: mov rcx, rdi
    rcx = v7531;

    // 0x1428d3666: mov r8, rdi
    r8 = v7531;

    // 0x1428d366d: shr r8, cl
    r8 = v7546;

    // 0x1428d3681: mov rcx, r8
    rcx = v7571;

    // 0x1428d3684: sub rcx, qword ptr [rbp - 0x18]
    rcx = t113;

    // 0x1428d3688: sub rcx, r10
    rcx = v7591;

    // 0x1428d368b: sub rcx, rdx
    rcx = v7599;

    // 0x1428d368e: sub rcx, r11
    rcx = v7607;

    // 0x1428d369b: add rax, rcx
    rax = t114;

    // 0x1428d369e: add r14, qword ptr [rbp - 0x168]
    r14 = t115;

    // 0x1428d36a5: add r14, r11
    r14 = v7633;

    // 0x1428d36a8: and r15b, byte ptr [rbp - 0x58]
    r15 = t112;

    // 0x1428d36ac: and r15b, r9b
    r15 = t112;

    // 0x1428d36ba: mov r15, rcx
    r15 = v7665;

    // 0x1428d36cb: add r14, rcx
    r14 = t116;

    // 0x1428d36ce: add r14, rax
    r14 = v7691;

    // 0x1428d36d5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4059;

    // 0x1428d36e1: mov rax, qword ptr [rbp - 0x128]
    rax = v3513;

    // 0x1428d36eb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3316;

    // 0x1428d36ef: sub rdx, rax
    rdx = v7746;

    // 0x1428d36f2: mov rcx, rdx
    rcx = v7748;

    // 0x1428d36f5: mov r11, rdx
    r11 = v7748;

    // 0x1428d36f8: mov r8, qword ptr [rbp - 0x70]
    r8 = v3173;

    // 0x1428d36fc: imul rcx, r8
    rcx = v7756;

    // 0x1428d3700: add rax, rcx
    rax = v7762;

    // 0x1428d3703: mov r10, r12
    r10 = v7522;

    // 0x1428d3706: sub r12, rax
    r12 = t117;

    // 0x1428d3709: mov rdx, r12
    rdx = v7776;

    // 0x1428d370c: mov r9, qword ptr [rbp - 0x120]
    r9 = v6221;

    // 0x1428d3713: imul rdx, r9
    rdx = v7784;

    // 0x1428d3717: add rcx, rdx
    rcx = t118;

    // 0x1428d371a: sub r11, rcx
    r11 = t119;

    // 0x1428d371d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6952;

    // 0x1428d3721: mov rsi, rbx
    rsi = v7808;

    // 0x1428d3724: mov r14, qword ptr [rbp - 0x10]
    r14 = v7097;

    // 0x1428d3728: or rsi, r14
    rsi = v7810;

    // 0x1428d3733: mov rdi, r13
    rdi = v7402;

    // 0x1428d3739: imul r11, rsi
    r11 = t120;

    // 0x1428d373d: sub rdi, rax
    rdi = t121;

    // 0x1428d3740: sub rdi, rdx
    rdi = t122;

    // 0x1428d3743: lea rcx, [rdx + r11]
    rcx = t123;

    // 0x1428d3747: sub rdi, r11
    rdi = t124;

    // 0x1428d374a: add rax, rcx
    rax = t125;

    // 0x1428d374d: sub r12, rcx
    r12 = t126;

    // 0x1428d3755: add rax, rdi
    rax = v7877;

    // 0x1428d3758: sub r12, rdi
    r12 = v7885;

    // 0x1428d375b: or r15, qword ptr [rbp - 0x38]
    r15 = v7290;

    // 0x1428d3767: add r12, rax
    r12 = v7897;

    // 0x1428d376e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3329;

    // 0x1428d3775: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3446;

    // 0x1428d377c: sub rcx, r15
    rcx = t127;

    // 0x1428d377f: or rbx, r9
    rbx = t128;

    // 0x1428d3786: mov rax, r8
    rax = v7760;

    // 0x1428d3789: or rax, r14
    rax = v7984;

    // 0x1428d378c: or rax, rbx
    rax = t129;

    // 0x1428d3793: imul rax, rcx
    rax = t130;

    // 0x1428d3797: mov r8, rcx
    r8 = v7958;

    // 0x1428d37c8: mov rcx, r10
    rcx = v7774;

    // 0x1428d37d9: mov rdi, r10
    rdi = v7774;

    // 0x1428d380e: mov r9, r10
    r9 = v7774;

    // 0x1428d3860: mov rcx, r12
    rcx = v8317;

    // 0x1428d3863: sub rcx, r15
    rcx = t131;

    // 0x1428d3866: sub rcx, rax
    rcx = t132;

    // 0x1428d3869: mov rdx, r8
    rdx = v8015;

    // 0x1428d386c: sub rdx, rax
    rdx = t133;

    // 0x1428d386f: add rax, r15
    rax = t134;

    // 0x1428d3872: mov r11, qword ptr [rbp - 0x20]
    r11 = v7011;

    // 0x1428d387a: add rax, rcx
    rax = v8363;

    // 0x1428d387d: sub rdx, rcx
    rdx = v8355;

    // 0x1428d3880: mov r10, qword ptr [rbp - 0x30]
    r10 = v7913;

    // 0x1428d3888: add rdx, rax
    rdx = v8377;

    // 0x1428d38a0: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3368;

    // 0x1428d38a7: mov rcx, r8
    rcx = v8427;

    // 0x1428d38aa: sub rcx, rax
    rcx = t135;

    // 0x1428d38b7: add rdx, rcx
    rdx = t136;

    // 0x1428d38ba: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4750;

    // 0x1428d38c8: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4620;

    // 0x1428d38d6: or rsi, r10
    rsi = v8460;

    // 0x1428d38f0: imul rdx, rsi
    rdx = v8441;

    // 0x1428d38f4: add rcx, rdx
    rcx = t137;

    // 0x1428d38fe: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3156;

    // 0x1428d3905: or rax, qword ptr [rbp - 0xc0]
    rax = v3052;

    // 0x1428d390c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2954;

    // 0x1428d3913: or rdx, rax
    rdx = v8527;

    // 0x1428d3924: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3381;

    // 0x1428d392f: or rdx, qword ptr [rbp - 0x10]
    rdx = v7097;

    // 0x1428d3933: or rdx, qword ptr [rbp - 0x28]
    rdx = v7966;

    // 0x1428d393e: imul rdx, rdi
    rdx = t138;

    // 0x1428d394c: mov rsi, rdx
    rsi = v8578;

    // 0x1428d394f: imul rsi, r9
    rsi = t139;

    // 0x1428d3953: add rsi, rcx
    rsi = t140;

    // 0x1428d3956: imul rdx, rax
    rdx = t141;

    // 0x1428d3968: add rax, rdx
    rax = t142;

    // 0x1428d396f: add r9, rdx
    r9 = t143;

    // 0x1428d3976: add rsi, rax
    rsi = v8590;

    // 0x1428d3979: sub r9, rax
    r9 = v8620;

    // 0x1428d3980: add r9, rsi
    r9 = v8632;

    // 0x1428d398a: mov r10, qword ptr [rbp - 0x128]
    r10 = v3513;

    // 0x1428d3994: mov r11, r8
    r11 = v8427;

    // 0x1428d3997: or eax, r11d
    rax = t144;

    // 0x1428d399a: add r8d, r10d
    r8 = t145;

    // 0x1428d399d: mov r9d, r8d
    r9 = t145;

    // 0x1428d39a0: sub r8d, eax
    r8 = t146;

    // 0x1428d39a3: mov eax, r11d
    rax = t147;

    // 0x1428d39ab: and eax, esi
    rax = t148;

    // 0x1428d39ad: and r9d, esi
    r9 = t149;

    // 0x1428d39b0: and r8d, esi
    r8 = t150;

    // 0x1428d39b3: mov rcx, r11
    rcx = v8675;

    // 0x1428d39b6: shr rcx, 0x1c
    rcx = t151;

    // 0x1428d39ba: mov edi, ecx
    rdi = t152;

    // 0x1428d39bc: and edi, esi
    rdi = t153;

    // 0x1428d39c4: mov rdx, r10
    rdx = v8671;

    // 0x1428d39cb: lea ebx, [rdx + rcx]
    rbx = t154;

    // 0x1428d39ce: or ecx, edx
    rcx = t155;

    // 0x1428d39d6: seta r15b
    r15 = t156;

    // 0x1428d39df: seta al
    rax = t157;

    // 0x1428d39e2: add ebx, r15d
    rbx = t158;

    // 0x1428d39e5: mov r9d, ebx
    r9 = t158;

    // 0x1428d39e8: sub ebx, ecx
    rbx = t159;

    // 0x1428d39ea: sub ebx, eax
    rbx = t160;

    // 0x1428d39ec: mov esi, ebx
    rsi = t160;

    // 0x1428d39ee: shl rbx, 0x1c
    rbx = t161;

    // 0x1428d39f2: or r8, rbx
    r8 = t162;

    // 0x1428d39f5: and r9d, r12d
    r9 = t163;

    // 0x1428d39f8: and esi, r12d
    rsi = t164;

    // 0x1428d39ff: shr r11, 0x38
    r11 = t165;

    // 0x1428d3a06: or bl, r11b
    rbx = t166;

    // 0x1428d3a0c: seta dil
    rdi = t167;

    // 0x1428d3a10: add edx, r15d
    rdx = t168;

    // 0x1428d3a19: sete dl
    rdx = t169;

    // 0x1428d3a1c: and r15b, dl
    r15 = t170;

    // 0x1428d3a1f: or r15b, dil
    r15 = t171;

    // 0x1428d3a25: seta dl
    rdx = t172;

    // 0x1428d3a28: add ecx, eax
    rcx = t173;

    // 0x1428d3a2a: neg ecx
    rcx = t174;

    // 0x1428d3a32: sete cl
    rcx = t175;

    // 0x1428d3a35: add r10b, r11b
    r10 = t166;

    // 0x1428d3a38: add r10b, r15b
    r10 = t176;

    // 0x1428d3a3b: and al, cl
    rax = t177;

    // 0x1428d3a3d: or al, dl
    rax = t178;

    // 0x1428d3a3f: add al, bl
    rax = t179;

    // 0x1428d3a41: sub r10b, al
    r10 = t180;

    // 0x1428d3a44: movzx eax, r10b
    rax = t181;

    // 0x1428d3a48: shl rax, 0x38
    rax = t182;

    // 0x1428d3a56: and r8, r10
    r8 = t183;

    // 0x1428d3a59: or r8, rax
    r8 = t184;

    // 0x1428d3a5c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3394;

    // 0x1428d3a63: sub rax, r8
    rax = t185;

    // 0x1428d3a66: mov rcx, rax
    rcx = v9048;

    // 0x1428d3a69: mov r11, rax
    r11 = v9048;

    // 0x1428d3a6c: mov r14, qword ptr [rbp - 0x18]
    r14 = v7993;

    // 0x1428d3a70: imul rcx, r14
    rcx = t186;

    // 0x1428d3a7a: mov rdi, r13
    rdi = v7402;

    // 0x1428d3b03: sub r13, r8
    r13 = t187;

    // 0x1428d3b06: sub r13, rcx
    r13 = t188;

    // 0x1428d3b09: add r13, rax
    r13 = v9315;

    // 0x1428d3b0c: lea rax, [rcx + r8]
    rax = t189;

    // 0x1428d3b10: mov rdx, r11
    rdx = v9058;

    // 0x1428d3b13: sub rdx, rcx
    rdx = t190;

    // 0x1428d3b16: mov r9, qword ptr [rbp - 0x20]
    r9 = v7011;

    // 0x1428d3b1e: add rax, r13
    rax = v9331;

    // 0x1428d3b21: sub rdx, r13
    rdx = v9335;

    // 0x1428d3b24: mov r8, qword ptr [rbp - 0x30]
    r8 = v7913;

    // 0x1428d3b2c: add rdx, rax
    rdx = v9349;

    // 0x1428d3b40: mov rdi, qword ptr [rbp - 0x130]
    rdi = v4486;

    // 0x1428d3b47: mov rdx, rdi
    rdx = v9392;

    // 0x1428d3b4a: xor rdx, rax
    rdx = v9390;

    // 0x1428d3b51: mov rcx, rdx
    rcx = v9403;

    // 0x1428d3b58: mov rsi, rdx
    rsi = v9403;

    // 0x1428d3b73: mov rdx, rdi
    rdx = v9392;

    // 0x1428d3b76: xor rdx, rax
    rdx = v9443;

    // 0x1428d3b7d: mov rcx, rdx
    rcx = v9454;

    // 0x1428d3b80: mov rdi, rdx
    rdi = v9454;

    // 0x1428d3ba5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2794;

    // 0x1428d3bac: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4037;

    // 0x1428d3bb3: sub rax, rsi
    rax = v9512;

    // 0x1428d3bb6: imul rax, qword ptr [rbp - 0x28]
    rax = t191;

    // 0x1428d3bc5: sub rdx, rax
    rdx = t192;

    // 0x1428d3bcd: add rdx, rax
    rdx = v9522;

    // 0x1428d3beb: sub rdi, rdx
    rdi = t193;

    // 0x1428d3bee: add rax, rdi
    rax = t194;

    // 0x1428d3bf5: add rax, rdx
    rax = v9540;

    // 0x1428d3bf8: lea rcx, [rax + rsi]
    rcx = v9584;

    // 0x1428d3bfc: neg rax
    rax = t195;

    // 0x1428d3c03: add rax, rcx
    rax = v9592;

    // 0x1428d3c06: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v3407;

    // 0x1428d3c0d: sub rcx, rsi
    rcx = v9614;

    // 0x1428d3c13: mov r11b, byte ptr [rbp - 2]
    r11 = t196;

    // 0x1428d3c20: mov r15, qword ptr [rbp - 0x48]
    r15 = v7665;

    // 0x1428d3c24: or rdi, r15
    rdi = v9637;

    // 0x1428d3c27: imul rdi, rcx
    rdi = v9616;

    // 0x1428d3c2b: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3420;

    // 0x1428d3c32: sub rcx, rsi
    rcx = v9657;

    // 0x1428d3c35: or r14, r8
    r14 = v9060;

    // 0x1428d3c38: mov r12, r8
    r12 = v9365;

    // 0x1428d3c3b: or r14, r9
    r14 = v9667;

    // 0x1428d3c3e: imul r14, rcx
    r14 = t197;

    // 0x1428d3c42: add rdi, rsi
    rdi = v9653;

    // 0x1428d3c45: add r14, rsi
    r14 = v9683;

    // 0x1428d3c5a: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v3433;

    // 0x1428d3c61: imul rsi, r14
    rsi = t198;

    // 0x1428d3c65: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8560;

    // 0x1428d3c6c: imul r10, r14
    r10 = t199;

    // 0x1428d3c7a: mov rcx, r10
    rcx = v9726;

    // 0x1428d3c7d: imul rcx, r8
    rcx = t200;

    // 0x1428d3c81: add rcx, rsi
    rcx = t201;

    // 0x1428d3c84: imul r10, rdx
    r10 = t202;

    // 0x1428d3c92: imul rdx, r14
    rdx = t203;

    // 0x1428d3c96: imul r14, r8
    r14 = t204;

    // 0x1428d3c9a: add rdx, r10
    rdx = t205;

    // 0x1428d3c9d: add r14, r10
    r14 = t206;

    // 0x1428d3ca4: add rcx, rdx
    rcx = v9738;

    // 0x1428d3ca7: sub r14, rdx
    r14 = v9768;

    // 0x1428d3cae: add r14, rcx
    r14 = v9780;

    // 0x1428d3cb1: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3446;

    // 0x1428d3cb8: mov rcx, qword ptr [rbp - 0x178]
    rcx = v8317;

    // 0x1428d3cbf: sub r12, rcx
    r12 = t207;

    // 0x1428d3cc2: imul r12, qword ptr [rbp - 0x170]
    r12 = v9812;

    // 0x1428d3cca: add r12, rcx
    r12 = t208;

    // 0x1428d3cd7: mov r10, qword ptr [rbp - 0x68]
    r10 = v4059;

    // 0x1428d3cde: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3459;

    // 0x1428d3ce5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3381;

    // 0x1428d3cec: sub rdx, r13
    rdx = t209;

    // 0x1428d3cef: sub rdx, rcx
    rdx = t210;

    // 0x1428d3cfc: add rsi, rdx
    rsi = t211;

    // 0x1428d3cff: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6518;

    // 0x1428d3d06: or rdx, qword ptr [rbp - 0x190]
    rdx = t212;

    // 0x1428d3d10: or r11b, bl
    r11 = t196;

    // 0x1428d3d13: or rdx, qword ptr [rbp - 0x198]
    rdx = t213;

    // 0x1428d3d1a: setne dl
    rdx = t214;

    // 0x1428d3d1d: or dl, bl
    rdx = t214;

    // 0x1428d3d1f: and dl, r11b
    rdx = t215;

    // 0x1428d3d22: movzx edx, dl
    rdx = t216;

    // 0x1428d3d25: or rdx, qword ptr [rbp - 0x10]
    rdx = v9916;

    // 0x1428d3d29: or rdx, r9
    rdx = v9918;

    // 0x1428d3d2c: imul rdx, rsi
    rdx = t217;

    // 0x1428d3d3d: mov r8, r11
    r8 = v9938;

    // 0x1428d3d43: sub r8, rdx
    r8 = t218;

    // 0x1428d3d50: add r9, r8
    r9 = t219;

    // 0x1428d3d53: sub rsi, rdx
    rsi = t220;

    // 0x1428d3d56: add rdx, r13
    rdx = t221;

    // 0x1428d3d59: add rdx, rcx
    rdx = t222;

    // 0x1428d3d61: sub rsi, r9
    rsi = v9973;

    // 0x1428d3d64: add rdx, r9
    rdx = v9989;

    // 0x1428d3d75: add rdx, r15
    rdx = t223;

    // 0x1428d3d78: add rdx, rsi
    rdx = v10023;

    // 0x1428d3d8d: mov r8, qword ptr [rbp - 0x180]
    r8 = v6929;

    // 0x1428d3d94: or r8, qword ptr [rbp - 0x188]
    r8 = t224;

    // 0x1428d3d9d: or r8, qword ptr [rbp - 0x98]
    r8 = t225;

    // 0x1428d3da4: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v2673;

    // 0x1428d3dab: mov r9, qword ptr [rbp - 0x60]
    r9 = v7699;

    // 0x1428d3db2: mov r9, qword ptr [rbp - 0x78]
    r9 = v7935;

    // 0x1428d3dba: mov r9, qword ptr [rbp - 0xe0]
    r9 = v8399;

    // 0x1428d3dc5: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8506;

    // 0x1428d3dd3: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8652;

    // 0x1428d3de1: mov r9, qword ptr [rbp - 0xf8]
    r9 = v9371;

    // 0x1428d3dfd: mov rax, qword ptr [rbp - 0x18]
    rax = v9695;

    // 0x1428d3e1d: mov r12, r8
    r12 = v10094;

    // 0x1428d3e20: sete bl
    rbx = t226;

    // 0x1428d3e23: mov eax, dword ptr [rbp - 0xb0]
    rax = t227;

    // 0x1428d3e29: and eax, dword ptr [rbp - 0xd8]
    rax = t228;

    // 0x1428d3e2f: mov edx, dword ptr [rbp - 0x118]
    rdx = t229;

    // 0x1428d3e35: and edx, dword ptr [rbp - 0x114]
    rdx = t230;

    // 0x1428d3e3b: and edx, eax
    rdx = t231;

    // 0x1428d3e3d: mov rax, qword ptr [rbp - 0x108]
    rax = v3660;

    // 0x1428d3e44: or ebx, eax
    rbx = t232;

    // 0x1428d3e46: mov r14, qword ptr [rbp - 0x120]
    r14 = v6221;

    // 0x1428d3e4d: or edx, r14d
    rdx = t233;

    // 0x1428d3e50: and edx, ebx
    rdx = t234;

    // 0x1428d3e52: mov edi, edx
    rdi = t234;

    // 0x1428d3e54: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4854;

    // 0x1428d3e5d: mov rax, qword ptr [rbp - 0x140]
    rax = v4750;

    // 0x1428d3e6c: and eax, edi
    rax = t235;

    // 0x1428d3e6e: or eax, esi
    rax = t235;

    // 0x1428d3e70: mov rdi, rax
    rdi = v10339;

    // 0x1428d3e73: mul qword ptr [rbp - 0x1c8]
    rax = t236;
    rdx = t237;

    // 0x1428d3e7a: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v4374;

    // 0x1428d3e81: imul rsi, rdi
    rsi = t238;

    // 0x1428d3e85: or rdx, rsi
    rdx = t239;

    // 0x1428d3e88: add rax, qword ptr [rbp - 0x158]
    rax = v10348;

    // 0x1428d3e8f: adc rdx, qword ptr [rbp - 0x160]
    rdx = t240;

    // 0x1428d3ea7: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v3498;

    // 0x1428d3eae: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v3840;

    // 0x1428d3eb5: sub rdx, rdi
    rdx = v10412;

    // 0x1428d3eb8: mov rax, rdx
    rax = v10416;

    // 0x1428d3ebb: mov rsi, rdx
    rsi = v10416;

    // 0x1428d3ebe: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3173;

    // 0x1428d3ec2: imul rax, rbx
    rax = v10424;

    // 0x1428d3ec6: add rdi, rax
    rdi = v10430;

    // 0x1428d3ec9: sub r13, rdi
    r13 = t241;

    // 0x1428d3ecc: add rcx, r13
    rcx = t242;

    // 0x1428d3ecf: imul rcx, qword ptr [rbp - 0x28]
    rcx = t243;

    // 0x1428d3ed4: add rax, rcx
    rax = t244;

    // 0x1428d3ed7: sub rsi, rax
    rsi = t245;

    // 0x1428d3eda: add r13, r11
    r13 = t246;

    // 0x1428d3edd: mov r8, qword ptr [rbp - 0x10]
    r8 = v7097;

    // 0x1428d3ee5: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7408;

    // 0x1428d3eec: sub rdx, rdi
    rdx = t247;

    // 0x1428d3eef: sub rdx, rsi
    rdx = v10494;

    // 0x1428d3ef2: sub rdx, rcx
    rdx = t248;

    // 0x1428d3ef5: mov r10, qword ptr [rbp - 0x20]
    r10 = v7011;

    // 0x1428d3efd: sub r13, rsi
    r13 = v10478;

    // 0x1428d3f00: sub r13, rcx
    r13 = t249;

    // 0x1428d3f03: sub r13, rdx
    r13 = v10532;

    // 0x1428d3f10: add rax, r13
    rax = t250;

    // 0x1428d3f18: add rcx, rdi
    rcx = t251;

    // 0x1428d3f1b: add rcx, rsi
    rcx = v10562;

    // 0x1428d3f1e: add rcx, rdx
    rcx = v10570;

    // 0x1428d3f21: add rcx, rax
    rcx = v10578;

    // 0x1428d3f2c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v6099;

    // 0x1428d3f33: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6610;

    // 0x1428d3f3a: sub rdx, rcx
    rdx = t252;

    // 0x1428d3f47: add rax, rdx
    rax = t253;

    // 0x1428d3f4a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6952;

    // 0x1428d3f4e: imul rax, rdi
    rax = t254;

    // 0x1428d3f52: add rax, rcx
    rax = t255;

    // 0x1428d3f5f: sub rcx, rax
    rcx = t256;

    // 0x1428d3f66: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7571;

    // 0x1428d3f6d: sub rdx, rax
    rdx = t257;

    // 0x1428d3f70: sub rdx, rcx
    rdx = v10657;

    // 0x1428d3f73: mov rsi, rdx
    rsi = v10665;

    // 0x1428d3f80: add rdx, rsi
    rdx = t258;

    // 0x1428d3f83: add rax, qword ptr [rbp - 0x168]
    rax = t259;

    // 0x1428d3f8a: add rax, rcx
    rax = v10685;

    // 0x1428d3f97: add rcx, rax
    rcx = t260;

    // 0x1428d3f9a: mov r11, qword ptr [rbp - 0x48]
    r11 = v7665;

    // 0x1428d3fa2: add rcx, rdx
    rcx = v10703;

    // 0x1428d3fb7: mov rax, rbx
    rax = v10428;

    // 0x1428d3fba: imul rdx, rbx
    rdx = v10736;

    // 0x1428d3fcb: imul rcx, r14
    rcx = v10746;

    // 0x1428d3fd9: imul rax, rsi
    rax = v10758;

    // 0x1428d3fe3: imul rsi, rdi
    rsi = t261;

    // 0x1428d3fe7: sub rdx, rsi
    rdx = t262;

    // 0x1428d3ff4: add rdi, rdx
    rdi = t263;

    // 0x1428d3ff7: add rdi, 0x25fd2
    rdi = t264;

    // 0x1428d4002: sub rdx, rdi
    rdx = v10784;

    // 0x1428d400f: add r8, rdx
    r8 = t265;

    // 0x1428d4016: sub rdx, r8
    rdx = v10814;

    // 0x1428d4023: add r9, rdx
    r9 = t266;

    // 0x1428d402b: sub rdx, r9
    rdx = v10836;

    // 0x1428d4038: add r10, rdx
    r10 = t267;

    // 0x1428d4049: add rax, rsi
    rax = t268;

    // 0x1428d404c: add rax, rdi
    rax = v10896;

    // 0x1428d404f: add rax, r8
    rax = v10904;

    // 0x1428d4052: add rax, r9
    rax = v10912;

    // 0x1428d4055: add rax, r10
    rax = v10920;

    // 0x1428d4062: add rcx, rax
    rcx = t269;

    // 0x1428d4065: add rcx, qword ptr [rbp - 0x60]
    rcx = t270;

    // 0x1428d4070: pop rbp
    rbp = v2057;

    // 0x1403deabd: mov rsp, r12
    rsp = v10242;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10109;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10122;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10135;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10161;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9606;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9687;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10196;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9800;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9824;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10031;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t271;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10586;

    // 0x14038d2f8: pop rax
    rax = v11012;

    // 0x14038d313: pop rax
    rax = v11281;

    // 0x14038d3d5: pop rbx
    rbx = v11030;

    // 0x14038d3d6: pop rax
    rax = v11328;

    // 0x1414e58c8: mov rax, qword ptr [r12 + 0xb8]
    rax = v11390;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11706;

    // 0x14038efcd: mov rsp, r12
    rsp = v11673;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t272;
    zmm0 = t273;
    zmm0 = t274;
    zmm0 = t275;
    zmm0 = t276;
    zmm0 = t277;
    zmm0 = t278;
    zmm0 = t279;
    zmm0 = t280;
    zmm0 = t281;

    // 0x14038f004: mov r12, rsp
    r12 = v11746;

    // 0x14274adb4: mov rcx, qword ptr [r12]
    rcx = v10980;

    // 0x14274adbd: mov rsi, qword ptr [r12 + 0x48]
    rsi = v10992;

    // 0x14274adc2: mov rdi, qword ptr [r12 + 0x80]
    rdi = v11000;

    // 0x14274adda: mov r9, qword ptr [r12 + 0xf8]
    r9 = v11016;

    // 0x14274ade2: mov r10, qword ptr [r12 + 0x148]
    r10 = v11403;

    // 0x14274adea: mov r11, qword ptr [r12 + 0x150]
    r11 = v11032;

    // 0x14274adf2: mov rbx, qword ptr [r12 + 0x168]
    rbx = v11037;

    // 0x14274ae3d: xor rsi, rcx
    rsi = t282;

    // 0x14274ae4a: and rdi, rsi
    rdi = t283;

    // 0x14274ae66: shr rsi, 0x2a
    rsi = t284;

    // 0x14049046e: mov rsp, r12
    rsp = v12721;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12874;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10986;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12758;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11000;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11010;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12826;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11014;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12740;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11022;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11403;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11032;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t285;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12925;

    // 0x14038d2f8: pop rax
    rax = v12998;

    // 0x14038d313: pop rax
    rax = v13267;

    // 0x14038d3d5: pop rbx
    rbx = v13016;

    // 0x14038d3d6: pop rax
    rax = v13314;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v13376;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v13692;

    // 0x14038efcd: mov rsp, r12
    rsp = v13659;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;
    zmm0 = t291;
    zmm0 = t292;
    zmm0 = t293;
    zmm0 = t294;
    zmm0 = t295;

    // 0x14038f004: mov r12, rsp
    r12 = v13732;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v12986;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v13018;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v13023;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t296;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t297;

    // 0x140063577: xor r9, rdi
    r9 = t298;

    // 0x140394d5d: mov rsp, r12
    rsp = v14707;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v14842;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12978;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v14796;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v14798;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v14882;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v13000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13002;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13008;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v13389;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v14772;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t299;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v14796;

    // 0x14038d2f8: pop rax
    rax = v14978;

    // 0x14038d313: pop rax
    rax = v15247;

    // 0x14038d3d5: pop rbx
    rbx = v14996;

    // 0x14038d3d6: pop rax
    rax = v15294;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v15356;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v15672;

    // 0x14038efcd: mov rsp, r12
    rsp = v15639;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t300;
    zmm0 = t301;
    zmm0 = t302;
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;
    zmm0 = t306;

    // 0x14038f004: mov r12, rsp
    r12 = v15712;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v14952;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v14958;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v14980;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v14982;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v14988;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v15369;

    // 0x1417c3243: xor rdi, rdx
    rdi = t307;

    // 0x1417c3275: pop rbp
    rbp = v14988;

    // 0x14044baf9: mov rsp, r12
    rsp = v16684;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v16885;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v14952;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v14958;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v16717;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v16846;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v14980;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v14982;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v16715;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v15369;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = t308;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v17030;

    // 0x1401b0888: mov rdi, rcx
    rdi = v16973;

    // 0x1401b0895: mov rdx, rcx
    rdx = v16973;

    // 0x1401b0898: imul rdx, rax
    rdx = t309;

    // 0x1401b089c: mov rbx, rdx
    rbx = v17104;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t310;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v17104;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t311;

    // 0x1401b08aa: shr rbx, cl
    rbx = t312;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t313;

    // 0x1401b08b0: imul rbx, rax
    rbx = t314;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t315;

    // 0x1401b08c1: imul rax, rbx
    rax = t316;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t317;

    // 0x1401b08d2: xor rcx, rax
    rcx = t318;

    // 0x1401b08df: imul rax, rbx
    rax = t319;

    // 0x1401b08ed: xor r8, rax
    r8 = t320;

    // 0x1401b08fa: imul rax, rbx
    rax = t321;

    // 0x1401b0905: sub r9, rax
    r9 = t322;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fedd8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c68e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417ff877: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417ff888: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428d2648: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428d26ff: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2954;

    // 0x1428d2735: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2916;

    // 0x1428d274c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3052;

    // 0x1428d2798: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d279f: mov qword ptr [rbp - 0x1b0], r8
    *(uint64_t*)0x7fff001fec80 = v3156;

    // 0x1428d27be: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x1428d27cc: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xb5eb7a92fd9a4c9;

    // 0x1428d27e4: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xb5eb7a92fd9a4ca;

    // 0x1428d280b: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3234;

    // 0x1428d2819: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3303;

    // 0x1428d2825: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t407;
    *(uint8_t*)0x7fff001fee0e = t408;
    *(uint8_t*)0x7fff001fee0d = t409;
    *(uint8_t*)0x7fff001fee0c = t410;
    *(uint8_t*)0x7fff001fee0b = t411;
    *(uint8_t*)0x7fff001fee0a = t412;
    *(uint8_t*)0x7fff001fee09 = t413;
    *(uint64_t*)0x7fff001fee08 = v3316;

    // 0x1428d282e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t414;
    *(uint8_t*)0x7fff001fed56 = t415;
    *(uint8_t*)0x7fff001fed55 = t416;
    *(uint8_t*)0x7fff001fed54 = t417;
    *(uint8_t*)0x7fff001fed53 = t418;
    *(uint8_t*)0x7fff001fed52 = t419;
    *(uint8_t*)0x7fff001fed51 = t420;
    *(uint64_t*)0x7fff001fed50 = v3329;

    // 0x1428d283a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3342;

    // 0x1428d2846: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x1428d2852: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t428;
    *(uint8_t*)0x7fff001fec8e = t429;
    *(uint8_t*)0x7fff001fec8d = t430;
    *(uint8_t*)0x7fff001fec8c = t431;
    *(uint8_t*)0x7fff001fec8b = t432;
    *(uint8_t*)0x7fff001fec8a = t433;
    *(uint8_t*)0x7fff001fec89 = t434;
    *(uint64_t*)0x7fff001fec88 = v3368;

    // 0x1428d2861: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3381;

    // 0x1428d2870: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t435;
    *(uint8_t*)0x7fff001fed3e = t436;
    *(uint8_t*)0x7fff001fed3d = t437;
    *(uint8_t*)0x7fff001fed3c = t438;
    *(uint8_t*)0x7fff001fed3b = t439;
    *(uint8_t*)0x7fff001fed3a = t440;
    *(uint8_t*)0x7fff001fed39 = t441;
    *(uint64_t*)0x7fff001fed38 = v3394;

    // 0x1428d287f: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t442;
    *(uint8_t*)0x7fff001fec5e = t443;
    *(uint8_t*)0x7fff001fec5d = t444;
    *(uint8_t*)0x7fff001fec5c = t445;
    *(uint8_t*)0x7fff001fec5b = t446;
    *(uint8_t*)0x7fff001fec5a = t447;
    *(uint8_t*)0x7fff001fec59 = t448;
    *(uint64_t*)0x7fff001fec58 = v3407;

    // 0x1428d288e: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t449;
    *(uint8_t*)0x7fff001fec56 = t450;
    *(uint8_t*)0x7fff001fec55 = t451;
    *(uint8_t*)0x7fff001fec54 = t452;
    *(uint8_t*)0x7fff001fec53 = t453;
    *(uint8_t*)0x7fff001fec52 = t454;
    *(uint8_t*)0x7fff001fec51 = t455;
    *(uint64_t*)0x7fff001fec50 = v3420;

    // 0x1428d289d: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t456;
    *(uint8_t*)0x7fff001fec4e = t457;
    *(uint8_t*)0x7fff001fec4d = t458;
    *(uint8_t*)0x7fff001fec4c = t459;
    *(uint8_t*)0x7fff001fec4b = t460;
    *(uint8_t*)0x7fff001fec4a = t461;
    *(uint8_t*)0x7fff001fec49 = t462;
    *(uint64_t*)0x7fff001fec48 = v3433;

    // 0x1428d28ac: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t463;
    *(uint8_t*)0x7fff001fed6e = t464;
    *(uint8_t*)0x7fff001fed6d = t465;
    *(uint8_t*)0x7fff001fed6c = t466;
    *(uint8_t*)0x7fff001fed6b = t467;
    *(uint8_t*)0x7fff001fed6a = t468;
    *(uint8_t*)0x7fff001fed69 = t469;
    *(uint64_t*)0x7fff001fed68 = v3446;

    // 0x1428d28bb: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t470;
    *(uint8_t*)0x7fff001fece6 = t471;
    *(uint8_t*)0x7fff001fece5 = t472;
    *(uint8_t*)0x7fff001fece4 = t473;
    *(uint8_t*)0x7fff001fece3 = t474;
    *(uint8_t*)0x7fff001fece2 = t475;
    *(uint8_t*)0x7fff001fece1 = t476;
    *(uint64_t*)0x7fff001fece0 = v3459;

    // 0x1428d28ca: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3472;

    // 0x1428d28d9: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3485;

    // 0x1428d28e8: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t477;
    *(uint8_t*)0x7fff001fec3e = t478;
    *(uint8_t*)0x7fff001fec3d = t479;
    *(uint8_t*)0x7fff001fec3c = t480;
    *(uint8_t*)0x7fff001fec3b = t481;
    *(uint8_t*)0x7fff001fec3a = t482;
    *(uint8_t*)0x7fff001fec39 = t483;
    *(uint64_t*)0x7fff001fec38 = v3498;

    // 0x1428d28fd: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3513;

    // 0x1428d292e: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3270;

    // 0x1428d296e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe871753eba4dc6df;

    // 0x1428d2975: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3660;

    // 0x1428d2988: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe871753eba4dc6e0;

    // 0x1428d298f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3690;

    // 0x1428d29de: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x1428d2a13: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3840;

    // 0x1428d2a62: cmp r11, r9
    *(bytes<0>*)<sym> = 0xfffffff94bd3ed44;

    // 0x1428d2a85: cmp r10, r9
    *(bytes<0>*)<sym> = 0x3146d7b004;

    // 0x1428d2a8d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8082008;

    // 0x1428d2aa3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint64_t*)0x7fff001fec78 = v4037;

    // 0x1428d2ad8: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x8c9e891a3ede5be5;

    // 0x1428d2aeb: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x8c9e891a3ede5be6;

    // 0x1428d2afc: mov qword ptr [rdx + r8], rsi
    *(uint8_t*)0x1403375bf = 0x13;
    *(uint8_t*)0x1403375be = 0x3e;
    *(uint8_t*)0x1403375bd = 0xc8;
    *(uint8_t*)0x1403375bc = 0x37;
    *(uint8_t*)0x1403375bb = 0xf2;
    *(uint8_t*)0x1403375ba = 0xfb;
    *(uint8_t*)0x1403375b9 = 0xa2;
    *(uint64_t*)0x1403375b8 = v4044;

    // 0x1428d2bc5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4121;

    // 0x1428d2bdf: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v4349;

    // 0x1428d2bf5: mov qword ptr [rbp - 0x1d0], rax
    *(uint64_t*)0x7fff001fec60 = v4374;

    // 0x1428d2c8e: mov qword ptr [rbp - 0x1c0], r12
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x1428d2cd0: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4620;

    // 0x1428d2ce4: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v4486;

    // 0x1428d2d07: movdqu xmmword ptr [r8 + rdx], xmm1
    *(uint8_t*)0xf = 0x20;
    *(uint8_t*)0xe = 0x6a;
    *(uint8_t*)0xd = 0xf;
    *(uint8_t*)0xc = 0xe9;
    *(uint8_t*)0xb = 0x63;
    *(uint8_t*)0xa = 0xce;
    *(uint8_t*)0x9 = 0x8c;
    *(uint8_t*)0x8 = 0xa3;
    *(uint8_t*)0x7 = 0x98;
    *(uint8_t*)0x6 = 0x81;
    *(uint8_t*)0x5 = 0x43;
    *(uint8_t*)0x4 = 0xd3;
    *(uint8_t*)0x3 = 0xe1;
    *(uint8_t*)0x2 = 0x8c;
    *(uint8_t*)0x1 = 0x34;
    *(uint128_t*)0x0 = 0x206a0fe963ce8ca3988143d3e18c3430;

    // 0x1428d2d14: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4593;

    // 0x1428d2d2d: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v4750;

    // 0x1428d2d78: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdf49cc19469f2722;

    // 0x1428d2d7f: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4854;

    // 0x1428d2dc7: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fec20 = 0x96d9568f;

    // 0x1428d2e01: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4982;

    // 0x1428d2e7b: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t484;
    *(uint8_t*)0x7fff001fedde = t485;
    *(uint8_t*)0x7fff001feddd = t486;
    *(uint8_t*)0x7fff001feddc = t487;
    *(uint8_t*)0x7fff001feddb = t488;
    *(uint8_t*)0x7fff001fedda = t489;
    *(uint8_t*)0x7fff001fedd9 = t490;
    *(uint64_t*)0x7fff001fedd8 = v5124;

    // 0x1428d2ebe: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5226;

    // 0x1428d2eff: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4882;

    // 0x1428d2f11: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5324;

    // 0x1428d2f26: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5353;

    // 0x1428d2f38: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5382;

    // 0x1428d2f99: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5487;

    // 0x1428d2fab: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5510;

    // 0x1428d2fb5: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5525;

    // 0x1428d2fbf: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5544;

    // 0x1428d2ff8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1428d300e: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d3081: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5820;

    // 0x1428d3144: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v6027;

    // 0x1428d317f: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v6099;

    // 0x1428d31ce: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4059;

    // 0x1428d31e1: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6221;

    // 0x1428d320e: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t491;
    *(uint8_t*)0x7fff001fec9e = t492;
    *(uint8_t*)0x7fff001fec9d = t493;
    *(uint8_t*)0x7fff001fec9c = t494;
    *(uint8_t*)0x7fff001fec9b = t495;
    *(uint8_t*)0x7fff001fec9a = t496;
    *(uint8_t*)0x7fff001fec99 = t497;
    *(uint64_t*)0x7fff001fec98 = v6271;

    // 0x1428d3218: mov r15d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1428d321b: mov dword ptr [rbp - 0x118], ecx
    *(uint32_t*)0x7fff001fed18 = t498;

    // 0x1428d3251: mov qword ptr [r9 + r13], rcx
    *(uint8_t*)0x7fff001fec27 = 0x46;
    *(uint8_t*)0x7fff001fec26 = 0xaa;
    *(uint8_t*)0x7fff001fec25 = 0x93;
    *(uint8_t*)0x7fff001fec24 = 0xfd;
    *(uint8_t*)0x7fff001fec23 = 0x65;
    *(uint8_t*)0x7fff001fec22 = 0xe8;
    *(uint8_t*)0x7fff001fec21 = 0xd7;
    *(uint64_t*)0x7fff001fec20 = v6341;

    // 0x1428d326e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t499;
    *(uint8_t*)0x7fff001feca6 = t500;
    *(uint8_t*)0x7fff001feca5 = t501;
    *(uint8_t*)0x7fff001feca4 = t502;
    *(uint8_t*)0x7fff001feca3 = t503;
    *(uint8_t*)0x7fff001feca2 = t504;
    *(uint8_t*)0x7fff001feca1 = t505;
    *(uint64_t*)0x7fff001feca0 = v6383;

    // 0x1428d3278: mov r13d, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x1428d327b: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = t506;

    // 0x1428d32e3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t507;
    *(uint8_t*)0x7fff001fed96 = t508;
    *(uint8_t*)0x7fff001fed95 = t509;
    *(uint8_t*)0x7fff001fed94 = t510;
    *(uint8_t*)0x7fff001fed93 = t511;
    *(uint8_t*)0x7fff001fed92 = t512;
    *(uint8_t*)0x7fff001fed91 = t513;
    *(uint64_t*)0x7fff001fed90 = v6518;

    // 0x1428d32ed: mov r11d, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1428d32f0: mov dword ptr [rbp - 0x114], ecx
    *(uint8_t*)0x7fff001fed1c = t515;
    *(uint32_t*)0x7fff001fed1c = t514;

    // 0x1428d3326: mov dword ptr [r14 + rcx], r8d
    *(uint8_t*)0x13 = 0xd5;
    *(uint8_t*)0x12 = 0x6e;
    *(uint8_t*)0x11 = 0x4a;
    *(uint8_t*)0x10 = 0x92;
    *(uint32_t*)0x10 = 0xd56e4a92;

    // 0x1428d3334: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t516;
    *(uint8_t*)0x7fff001fed7e = t517;
    *(uint8_t*)0x7fff001fed7d = t518;
    *(uint8_t*)0x7fff001fed7c = t519;
    *(uint8_t*)0x7fff001fed7b = t520;
    *(uint8_t*)0x7fff001fed7a = t521;
    *(uint8_t*)0x7fff001fed79 = t522;
    *(uint64_t*)0x7fff001fed78 = v6610;

    // 0x1428d33c0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t523;
    *(uint8_t*)0x7fff001fed9e = t524;
    *(uint8_t*)0x7fff001fed9d = t525;
    *(uint8_t*)0x7fff001fed9c = t526;
    *(uint8_t*)0x7fff001fed9b = t527;
    *(uint8_t*)0x7fff001fed9a = t528;
    *(uint8_t*)0x7fff001fed99 = t529;
    *(uint64_t*)0x7fff001fed98 = v6769;

    // 0x1428d3406: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t530;
    *(uint8_t*)0x7fff001fecae = t531;
    *(uint8_t*)0x7fff001fecad = t532;
    *(uint8_t*)0x7fff001fecac = t533;
    *(uint8_t*)0x7fff001fecab = t534;
    *(uint8_t*)0x7fff001fecaa = t535;
    *(uint8_t*)0x7fff001feca9 = t536;
    *(uint64_t*)0x7fff001feca8 = v6849;

    // 0x1428d3449: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t537;
    *(uint8_t*)0x7fff001fecb6 = t538;
    *(uint8_t*)0x7fff001fecb5 = t539;
    *(uint8_t*)0x7fff001fecb4 = t540;
    *(uint8_t*)0x7fff001fecb3 = t541;
    *(uint8_t*)0x7fff001fecb2 = t542;
    *(uint8_t*)0x7fff001fecb1 = t543;
    *(uint64_t*)0x7fff001fecb0 = v6929;

    // 0x1428d3450: movzx eax, sil
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x1428d3454: and eax, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x1428d3457: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t547;
    *(uint8_t*)0x7fff001fede6 = t548;
    *(uint8_t*)0x7fff001fede5 = t549;
    *(uint8_t*)0x7fff001fede4 = t550;
    *(uint8_t*)0x7fff001fede3 = t551;
    *(uint8_t*)0x7fff001fede2 = t552;
    *(uint8_t*)0x7fff001fede1 = t553;
    *(uint64_t*)0x7fff001fede0 = v6952;

    // 0x1428d347b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v7011;

    // 0x1428d34c3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7097;

    // 0x1428d34d1: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v6992;

    // 0x1428d3566: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7290;

    // 0x1428d357b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa918b98bea4f5d13;

    // 0x1428d35be: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xef3257bfe056cdb5;

    // 0x1428d35df: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7408;

    // 0x1428d3625: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x23;
    *(uint8_t*)0x7fff001ff009 = 0x70;
    *(uint64_t*)0x7fff001ff008 = v7471;

    // 0x1428d363d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x56954fb8ab893a16;

    // 0x1428d367a: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v7571;

    // 0x1428d36bd: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7665;

    // 0x1428d36d1: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t561;
    *(uint8_t*)0x7fff001fedd6 = t562;
    *(uint8_t*)0x7fff001fedd5 = t563;
    *(uint8_t*)0x7fff001fedd4 = t564;
    *(uint8_t*)0x7fff001fedd3 = t565;
    *(uint8_t*)0x7fff001fedd2 = t566;
    *(uint8_t*)0x7fff001fedd1 = t567;
    *(uint64_t*)0x7fff001fedd0 = v7699;

    // 0x1428d375f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v7913;

    // 0x1428d376a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t568;
    *(uint8_t*)0x7fff001fedbe = t569;
    *(uint8_t*)0x7fff001fedbd = t570;
    *(uint8_t*)0x7fff001fedbc = t571;
    *(uint8_t*)0x7fff001fedbb = t572;
    *(uint8_t*)0x7fff001fedba = t573;
    *(uint8_t*)0x7fff001fedb9 = t574;
    *(uint64_t*)0x7fff001fedb8 = v7935;

    // 0x1428d3782: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t575;
    *(uint8_t*)0x7fff001fee0e = t576;
    *(uint8_t*)0x7fff001fee0d = t577;
    *(uint8_t*)0x7fff001fee0c = t578;
    *(uint8_t*)0x7fff001fee0b = t579;
    *(uint8_t*)0x7fff001fee0a = t580;
    *(uint8_t*)0x7fff001fee09 = t581;
    *(uint64_t*)0x7fff001fee08 = v7966;

    // 0x1428d378f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t582;
    *(uint8_t*)0x7fff001fee1e = t583;
    *(uint8_t*)0x7fff001fee1d = t584;
    *(uint8_t*)0x7fff001fee1c = t585;
    *(uint8_t*)0x7fff001fee1b = t586;
    *(uint8_t*)0x7fff001fee1a = t587;
    *(uint8_t*)0x7fff001fee19 = t588;
    *(uint64_t*)0x7fff001fee18 = v7993;

    // 0x1428d37e8: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d37ef: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x1913065;

    // 0x1428d3820: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428d3834: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x139d555;

    // 0x1428d3859: mov qword ptr [rbp - 0x178], r12
    *(uint64_t*)0x7fff001fecb8 = v8317;

    // 0x1428d388b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t589;
    *(uint8_t*)0x7fff001fed56 = t590;
    *(uint8_t*)0x7fff001fed55 = t591;
    *(uint8_t*)0x7fff001fed54 = t592;
    *(uint8_t*)0x7fff001fed53 = t593;
    *(uint8_t*)0x7fff001fed52 = t594;
    *(uint8_t*)0x7fff001fed51 = t595;
    *(uint64_t*)0x7fff001fed50 = v8399;

    // 0x1428d38dc: mov qword ptr [rbp - 0x170], rsi
    *(uint64_t*)0x7fff001fecc0 = v8474;

    // 0x1428d38f7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t596;
    *(uint8_t*)0x7fff001fed8e = t597;
    *(uint8_t*)0x7fff001fed8d = t598;
    *(uint8_t*)0x7fff001fed8c = t599;
    *(uint8_t*)0x7fff001fed8b = t600;
    *(uint8_t*)0x7fff001fed8a = t601;
    *(uint8_t*)0x7fff001fed89 = t602;
    *(uint64_t*)0x7fff001fed88 = v8506;

    // 0x1428d3937: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t603;
    *(uint8_t*)0x7fff001fed46 = t604;
    *(uint8_t*)0x7fff001fed45 = t605;
    *(uint8_t*)0x7fff001fed44 = t606;
    *(uint8_t*)0x7fff001fed43 = t607;
    *(uint8_t*)0x7fff001fed42 = t608;
    *(uint8_t*)0x7fff001fed41 = t609;
    *(uint64_t*)0x7fff001fed40 = v8560;

    // 0x1428d3983: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t610;
    *(uint8_t*)0x7fff001fed76 = t611;
    *(uint8_t*)0x7fff001fed75 = t612;
    *(uint8_t*)0x7fff001fed74 = t613;
    *(uint8_t*)0x7fff001fed73 = t614;
    *(uint8_t*)0x7fff001fed72 = t615;
    *(uint8_t*)0x7fff001fed71 = t616;
    *(uint64_t*)0x7fff001fed70 = v8652;

    // 0x1428d3997: or eax, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x1428d399a: add r8d, r10d
    *(bytes<0>*)<sym> = t618;

    // 0x1428d39a0: sub r8d, eax
    *(bytes<0>*)<sym> = t619;

    // 0x1428d39a3: mov eax, r11d
    *(bytes<0>*)<sym> = t617;

    // 0x1428d39ab: and eax, esi
    *(bytes<0>*)<sym> = t620;

    // 0x1428d39ad: and r9d, esi
    *(bytes<0>*)<sym> = t621;

    // 0x1428d39b0: and r8d, esi
    *(bytes<0>*)<sym> = t622;

    // 0x1428d39ba: mov edi, ecx
    *(bytes<0>*)<sym> = t623;

    // 0x1428d39bc: and edi, esi
    *(bytes<0>*)<sym> = t624;

    // 0x1428d39cb: lea ebx, [rdx + rcx]
    *(bytes<0>*)<sym> = t623;

    // 0x1428d39ce: or ecx, edx
    *(bytes<0>*)<sym> = t623;

    // 0x1428d39d3: cmp eax, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x1428d39dc: cmp r8d, r9d
    *(bytes<0>*)<sym> = t626;

    // 0x1428d39e2: add ebx, r15d
    *(bytes<0>*)<sym> = t627;

    // 0x1428d39e8: sub ebx, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1428d39ea: sub ebx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1428d39f5: and r9d, r12d
    *(bytes<0>*)<sym> = t630;

    // 0x1428d39f8: and esi, r12d
    *(bytes<0>*)<sym> = t631;

    // 0x1428d3a09: cmp edi, r9d
    *(bytes<0>*)<sym> = t632;

    // 0x1428d3a10: add edx, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x1428d3a13: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t634;

    // 0x1428d3a22: cmp esi, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x1428d3a28: add ecx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1428d3a2a: neg ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1428d3a2c: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t638;

    // 0x1428d3a44: movzx eax, r10b
    *(bytes<0>*)<sym> = t639;
    *(bytes<0>*)<sym> = t640;

    // 0x1428d3a96: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xf5e8d772;

    // 0x1428d3a9e: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1428d3ac4: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xaa93fd7;

    // 0x1428d3acb: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0xaa93fd7;

    // 0x1428d3ae1: test r15d, 0xff00001
    *(bytes<0>*)<sym> = 0x5500000;

    // 0x1428d3aef: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xf5500000;

    // 0x1428d3b2f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t641;
    *(uint8_t*)0x7fff001fed3e = t642;
    *(uint8_t*)0x7fff001fed3d = t643;
    *(uint8_t*)0x7fff001fed3c = t644;
    *(uint8_t*)0x7fff001fed3b = t645;
    *(uint8_t*)0x7fff001fed3a = t646;
    *(uint8_t*)0x7fff001fed39 = t647;
    *(uint64_t*)0x7fff001fed38 = v9371;

    // 0x1428d3c48: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t648;
    *(uint8_t*)0x7fff001fee1e = t649;
    *(uint8_t*)0x7fff001fee1d = t650;
    *(uint8_t*)0x7fff001fee1c = t651;
    *(uint8_t*)0x7fff001fee1b = t652;
    *(uint8_t*)0x7fff001fee1a = t653;
    *(uint8_t*)0x7fff001fee19 = t654;
    *(uint64_t*)0x7fff001fee18 = v9695;

    // 0x1428d3d22: movzx edx, dl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1428d3daf: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v10096;

    // 0x1428d3db6: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v10109;

    // 0x1428d3dc1: mov qword ptr [r8 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t671;
    *(uint8_t*)0x7fff001fee76 = t672;
    *(uint8_t*)0x7fff001fee75 = t673;
    *(uint8_t*)0x7fff001fee74 = t674;
    *(uint8_t*)0x7fff001fee73 = t675;
    *(uint8_t*)0x7fff001fee72 = t676;
    *(uint8_t*)0x7fff001fee71 = t677;
    *(uint64_t*)0x7fff001fee70 = v10122;

    // 0x1428d3dcc: mov qword ptr [r8 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t678;
    *(uint8_t*)0x7fff001feece = t679;
    *(uint8_t*)0x7fff001feecd = t680;
    *(uint8_t*)0x7fff001feecc = t681;
    *(uint8_t*)0x7fff001feecb = t682;
    *(uint8_t*)0x7fff001feeca = t683;
    *(uint8_t*)0x7fff001feec9 = t684;
    *(uint64_t*)0x7fff001feec8 = v10135;

    // 0x1428d3dda: mov qword ptr [r8 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t685;
    *(uint8_t*)0x7fff001feeee = t686;
    *(uint8_t*)0x7fff001feeed = t687;
    *(uint8_t*)0x7fff001feeec = t688;
    *(uint8_t*)0x7fff001feeeb = t689;
    *(uint8_t*)0x7fff001feeea = t690;
    *(uint8_t*)0x7fff001feee9 = t691;
    *(uint64_t*)0x7fff001feee8 = v10148;

    // 0x1428d3de8: mov qword ptr [r8 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t692;
    *(uint8_t*)0x7fff001fef2e = t693;
    *(uint8_t*)0x7fff001fef2d = t694;
    *(uint8_t*)0x7fff001fef2c = t695;
    *(uint8_t*)0x7fff001fef2b = t696;
    *(uint8_t*)0x7fff001fef2a = t697;
    *(uint8_t*)0x7fff001fef29 = t698;
    *(uint64_t*)0x7fff001fef28 = v10161;

    // 0x1428d3def: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t699;
    *(uint8_t*)0x7fff001fef36 = t700;
    *(uint8_t*)0x7fff001fef35 = t701;
    *(uint8_t*)0x7fff001fef34 = t702;
    *(uint8_t*)0x7fff001fef33 = t703;
    *(uint8_t*)0x7fff001fef32 = t704;
    *(uint8_t*)0x7fff001fef31 = t705;
    *(uint64_t*)0x7fff001fef30 = v9606;

    // 0x1428d3df6: mov qword ptr [r8 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t706;
    *(uint8_t*)0x7fff001fef3e = t707;
    *(uint8_t*)0x7fff001fef3d = t708;
    *(uint8_t*)0x7fff001fef3c = t709;
    *(uint8_t*)0x7fff001fef3b = t710;
    *(uint8_t*)0x7fff001fef3a = t711;
    *(uint8_t*)0x7fff001fef39 = t712;
    *(uint64_t*)0x7fff001fef38 = v9687;

    // 0x1428d3e01: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t713;
    *(uint8_t*)0x7fff001fef46 = t714;
    *(uint8_t*)0x7fff001fef45 = t715;
    *(uint8_t*)0x7fff001fef44 = t716;
    *(uint8_t*)0x7fff001fef43 = t717;
    *(uint8_t*)0x7fff001fef42 = t718;
    *(uint8_t*)0x7fff001fef41 = t719;
    *(uint64_t*)0x7fff001fef40 = v10196;

    // 0x1428d3e08: mov qword ptr [r8 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t720;
    *(uint8_t*)0x7fff001fef66 = t721;
    *(uint8_t*)0x7fff001fef65 = t722;
    *(uint8_t*)0x7fff001fef64 = t723;
    *(uint8_t*)0x7fff001fef63 = t724;
    *(uint8_t*)0x7fff001fef62 = t725;
    *(uint8_t*)0x7fff001fef61 = t726;
    *(uint64_t*)0x7fff001fef60 = v9800;

    // 0x1428d3e0f: mov qword ptr [r8 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t727;
    *(uint8_t*)0x7fff001fef96 = t728;
    *(uint8_t*)0x7fff001fef95 = t729;
    *(uint8_t*)0x7fff001fef94 = t730;
    *(uint8_t*)0x7fff001fef93 = t731;
    *(uint8_t*)0x7fff001fef92 = t732;
    *(uint8_t*)0x7fff001fef91 = t733;
    *(uint64_t*)0x7fff001fef90 = v9824;

    // 0x1428d3e16: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t734;
    *(uint8_t*)0x7fff001fef9e = t735;
    *(uint8_t*)0x7fff001fef9d = t736;
    *(uint8_t*)0x7fff001fef9c = t737;
    *(uint8_t*)0x7fff001fef9b = t738;
    *(uint8_t*)0x7fff001fef9a = t739;
    *(uint8_t*)0x7fff001fef99 = t740;
    *(uint64_t*)0x7fff001fef98 = v10031;

    // 0x1428d3e23: mov eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t506;

    // 0x1428d3e29: and eax, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t741;

    // 0x1428d3e2f: mov edx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t498;

    // 0x1428d3e35: and edx, dword ptr [rbp - 0x114]
    *(bytes<0>*)<sym> = t742;

    // 0x1428d3e3b: and edx, eax
    *(bytes<0>*)<sym> = t743;

    // 0x1428d3e44: or ebx, eax
    *(bytes<0>*)<sym> = t744;

    // 0x1428d3e4d: or edx, r14d
    *(bytes<0>*)<sym> = t745;

    // 0x1428d3e50: and edx, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x1428d3e6c: and eax, edi
    *(bytes<0>*)<sym> = t747;

    // 0x1428d3e96: mov qword ptr [r8 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t748;
    *(uint8_t*)0x7fff001fefae = t749;
    *(uint8_t*)0x7fff001fefad = t750;
    *(uint8_t*)0x7fff001fefac = t751;
    *(uint8_t*)0x7fff001fefab = t752;
    *(uint8_t*)0x7fff001fefaa = t753;
    *(uint8_t*)0x7fff001fefa9 = t754;
    *(uint64_t*)0x7fff001fefa8 = v10374;

    // 0x1428d3e9d: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t755;
    *(uint8_t*)0x7fff001fefa6 = t756;
    *(uint8_t*)0x7fff001fefa5 = t757;
    *(uint8_t*)0x7fff001fefa4 = t758;
    *(uint8_t*)0x7fff001fefa3 = t759;
    *(uint8_t*)0x7fff001fefa2 = t760;
    *(uint8_t*)0x7fff001fefa1 = t761;
    *(uint64_t*)0x7fff001fefa0 = v10366;

    // 0x1428d3f24: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t762;
    *(uint8_t*)0x7fff001fefb6 = t763;
    *(uint8_t*)0x7fff001fefb5 = t764;
    *(uint8_t*)0x7fff001fefb4 = t765;
    *(uint8_t*)0x7fff001fefb3 = t766;
    *(uint8_t*)0x7fff001fefb2 = t767;
    *(uint8_t*)0x7fff001fefb1 = t768;
    *(uint64_t*)0x7fff001fefb0 = v10586;

    // 0x1428d3fa5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v10717;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t776;

    // 0x1403deacd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x1403dead1;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t777;
    *(uint8_t*)0x7fff001fee3e = t778;
    *(uint8_t*)0x7fff001fee3d = t779;
    *(uint8_t*)0x7fff001fee3c = t780;
    *(uint8_t*)0x7fff001fee3b = t781;
    *(uint8_t*)0x7fff001fee3a = t782;
    *(uint8_t*)0x7fff001fee39 = t783;
    *(uint64_t*)0x7fff001fee38 = v10980;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t784;
    *(uint8_t*)0x7fff001fee66 = t785;
    *(uint8_t*)0x7fff001fee65 = t786;
    *(uint8_t*)0x7fff001fee64 = t787;
    *(uint8_t*)0x7fff001fee63 = t788;
    *(uint8_t*)0x7fff001fee62 = t789;
    *(uint8_t*)0x7fff001fee61 = t790;
    *(uint64_t*)0x7fff001fee60 = v10986;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v10990;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t791;
    *(uint8_t*)0x7fff001fee86 = t792;
    *(uint8_t*)0x7fff001fee85 = t793;
    *(uint8_t*)0x7fff001fee84 = t794;
    *(uint8_t*)0x7fff001fee83 = t795;
    *(uint8_t*)0x7fff001fee82 = t796;
    *(uint8_t*)0x7fff001fee81 = t797;
    *(uint64_t*)0x7fff001fee80 = v10992;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t798;
    *(uint8_t*)0x7fff001feebe = t799;
    *(uint8_t*)0x7fff001feebd = t800;
    *(uint8_t*)0x7fff001feebc = t801;
    *(uint8_t*)0x7fff001feebb = t802;
    *(uint8_t*)0x7fff001feeba = t803;
    *(uint8_t*)0x7fff001feeb9 = t804;
    *(uint64_t*)0x7fff001feeb8 = v11000;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t805;
    *(uint8_t*)0x7fff001fee2e = t806;
    *(uint8_t*)0x7fff001fee2d = t807;
    *(uint8_t*)0x7fff001fee2c = t808;
    *(uint8_t*)0x7fff001fee2b = t809;
    *(uint8_t*)0x7fff001fee2a = t810;
    *(uint8_t*)0x7fff001fee29 = t811;
    *(uint64_t*)0x7fff001fee28 = v11012;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v11267;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t812;
    *(uint8_t*)0x7fff001fee2e = t813;
    *(uint8_t*)0x7fff001fee2d = t814;
    *(uint8_t*)0x7fff001fee2c = t815;
    *(uint8_t*)0x7fff001fee2b = t816;
    *(uint8_t*)0x7fff001fee2a = t817;
    *(uint8_t*)0x7fff001fee29 = t818;
    *(uint64_t*)0x7fff001fee28 = v11281;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v11315;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t819;
    *(uint8_t*)0x7fff001fee26 = t820;
    *(uint8_t*)0x7fff001fee25 = t821;
    *(uint8_t*)0x7fff001fee24 = t822;
    *(uint8_t*)0x7fff001fee23 = t823;
    *(uint8_t*)0x7fff001fee22 = t824;
    *(uint8_t*)0x7fff001fee21 = t825;
    *(uint64_t*)0x7fff001fee20 = v11328;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t826;
    *(uint8_t*)0x7fff001fee1e = t827;
    *(uint8_t*)0x7fff001fee1d = t828;
    *(uint8_t*)0x7fff001fee1c = t829;
    *(uint8_t*)0x7fff001fee1b = t830;
    *(uint8_t*)0x7fff001fee1a = t831;
    *(uint8_t*)0x7fff001fee19 = t832;
    *(uint64_t*)0x7fff001fee18 = v11030;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v11390;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t833;
    *(uint8_t*)0x7fff001fef1e = t834;
    *(uint8_t*)0x7fff001fef1d = t835;
    *(uint8_t*)0x7fff001fef1c = t836;
    *(uint8_t*)0x7fff001fef1b = t837;
    *(uint8_t*)0x7fff001fef1a = t838;
    *(uint8_t*)0x7fff001fef19 = t839;
    *(uint64_t*)0x7fff001fef18 = v11010;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t840;
    *(uint8_t*)0x7fff001fef26 = t841;
    *(uint8_t*)0x7fff001fef25 = t842;
    *(uint8_t*)0x7fff001fef24 = t843;
    *(uint8_t*)0x7fff001fef23 = t844;
    *(uint8_t*)0x7fff001fef22 = t845;
    *(uint8_t*)0x7fff001fef21 = t846;
    *(uint64_t*)0x7fff001fef20 = v11406;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t847;
    *(uint8_t*)0x7fff001fef2e = t848;
    *(uint8_t*)0x7fff001fef2d = t849;
    *(uint8_t*)0x7fff001fef2c = t850;
    *(uint8_t*)0x7fff001fef2b = t851;
    *(uint8_t*)0x7fff001fef2a = t852;
    *(uint8_t*)0x7fff001fef29 = t853;
    *(uint64_t*)0x7fff001fef28 = v11014;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t854;
    *(uint8_t*)0x7fff001fef36 = t855;
    *(uint8_t*)0x7fff001fef35 = t856;
    *(uint8_t*)0x7fff001fef34 = t857;
    *(uint8_t*)0x7fff001fef33 = t858;
    *(uint8_t*)0x7fff001fef32 = t859;
    *(uint8_t*)0x7fff001fef31 = t860;
    *(uint64_t*)0x7fff001fef30 = v11016;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v11018;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t861;
    *(uint8_t*)0x7fff001fef56 = t862;
    *(uint8_t*)0x7fff001fef55 = t863;
    *(uint8_t*)0x7fff001fef54 = t864;
    *(uint8_t*)0x7fff001fef53 = t865;
    *(uint8_t*)0x7fff001fef52 = t866;
    *(uint8_t*)0x7fff001fef51 = t867;
    *(uint64_t*)0x7fff001fef50 = v11022;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v11024;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t868;
    *(uint8_t*)0x7fff001fef86 = t869;
    *(uint8_t*)0x7fff001fef85 = t870;
    *(uint8_t*)0x7fff001fef84 = t871;
    *(uint8_t*)0x7fff001fef83 = t872;
    *(uint8_t*)0x7fff001fef82 = t873;
    *(uint8_t*)0x7fff001fef81 = t874;
    *(uint64_t*)0x7fff001fef80 = v11403;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t875;
    *(uint8_t*)0x7fff001fef8e = t876;
    *(uint8_t*)0x7fff001fef8d = t877;
    *(uint8_t*)0x7fff001fef8c = t878;
    *(uint8_t*)0x7fff001fef8b = t879;
    *(uint8_t*)0x7fff001fef8a = t880;
    *(uint8_t*)0x7fff001fef89 = t881;
    *(uint64_t*)0x7fff001fef88 = v11032;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = v10383;
    *(uint8_t*)0x7fff001fef9e = v10384;
    *(uint8_t*)0x7fff001fef9d = v10385;
    *(uint8_t*)0x7fff001fef9c = v10386;
    *(uint8_t*)0x7fff001fef9b = v10387;
    *(uint8_t*)0x7fff001fef9a = v10388;
    *(uint8_t*)0x7fff001fef99 = v10389;
    *(uint8_t*)0x7fff001fef97 = v10394;
    *(uint8_t*)0x7fff001fef96 = v10395;
    *(uint8_t*)0x7fff001fef95 = v10396;
    *(uint8_t*)0x7fff001fef94 = v10397;
    *(uint8_t*)0x7fff001fef93 = v10398;
    *(uint8_t*)0x7fff001fef92 = v10399;
    *(uint8_t*)0x7fff001fef91 = v10400;
    *(uint128_t*)0x7fff001fef90 = v11034;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t882;
    *(uint8_t*)0x7fff001fefa6 = t883;
    *(uint8_t*)0x7fff001fefa5 = t884;
    *(uint8_t*)0x7fff001fefa4 = t885;
    *(uint8_t*)0x7fff001fefa3 = t886;
    *(uint8_t*)0x7fff001fefa2 = t887;
    *(uint8_t*)0x7fff001fefa1 = t888;
    *(uint64_t*)0x7fff001fefa0 = v11037;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x1414e58e3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v11706;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11728;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t889;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v11094;
    *(uint8_t*)0x7fff001fed9e = v11095;
    *(uint8_t*)0x7fff001fed9d = v11096;
    *(uint8_t*)0x7fff001fed9c = v11097;
    *(uint8_t*)0x7fff001fed9b = v11098;
    *(uint8_t*)0x7fff001fed9a = v11099;
    *(uint8_t*)0x7fff001fed99 = v11100;
    *(uint8_t*)0x7fff001fed97 = v11075;
    *(uint8_t*)0x7fff001fed96 = v11076;
    *(uint8_t*)0x7fff001fed95 = v11077;
    *(uint8_t*)0x7fff001fed94 = v11078;
    *(uint8_t*)0x7fff001fed93 = v11079;
    *(uint8_t*)0x7fff001fed92 = v11080;
    *(uint8_t*)0x7fff001fed91 = v11081;
    *(uint128_t*)0x7fff001fed90 = v11761;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t890;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v11124;
    *(uint8_t*)0x7fff001fedbe = v11125;
    *(uint8_t*)0x7fff001fedbd = v11126;
    *(uint8_t*)0x7fff001fedbc = v11127;
    *(uint8_t*)0x7fff001fedbb = v11128;
    *(uint8_t*)0x7fff001fedba = v11129;
    *(uint8_t*)0x7fff001fedb9 = v11130;
    *(uint8_t*)0x7fff001fedb7 = v11105;
    *(uint8_t*)0x7fff001fedb6 = v11106;
    *(uint8_t*)0x7fff001fedb5 = v11107;
    *(uint8_t*)0x7fff001fedb4 = v11108;
    *(uint8_t*)0x7fff001fedb3 = v11109;
    *(uint8_t*)0x7fff001fedb2 = v11110;
    *(uint8_t*)0x7fff001fedb1 = v11111;
    *(uint128_t*)0x7fff001fedb0 = v11838;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t891;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v11165;
    *(uint8_t*)0x7fff001fedde = v11166;
    *(uint8_t*)0x7fff001feddd = v11167;
    *(uint8_t*)0x7fff001feddc = v11168;
    *(uint8_t*)0x7fff001feddb = v11169;
    *(uint8_t*)0x7fff001fedda = v11170;
    *(uint8_t*)0x7fff001fedd9 = v11171;
    *(uint8_t*)0x7fff001fedd7 = v11154;
    *(uint8_t*)0x7fff001fedd6 = v11155;
    *(uint8_t*)0x7fff001fedd5 = v11156;
    *(uint8_t*)0x7fff001fedd4 = v11157;
    *(uint8_t*)0x7fff001fedd3 = v11158;
    *(uint8_t*)0x7fff001fedd2 = v11159;
    *(uint8_t*)0x7fff001fedd1 = v11160;
    *(uint128_t*)0x7fff001fedd0 = v11915;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t892;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v11271;
    *(uint8_t*)0x7fff001fee1e = v11272;
    *(uint8_t*)0x7fff001fee1d = v11273;
    *(uint8_t*)0x7fff001fee1c = v11274;
    *(uint8_t*)0x7fff001fee1b = v11275;
    *(uint8_t*)0x7fff001fee1a = v11276;
    *(uint8_t*)0x7fff001fee19 = v11277;
    *(uint8_t*)0x7fff001fee17 = v11233;
    *(uint8_t*)0x7fff001fee16 = v11234;
    *(uint8_t*)0x7fff001fee15 = v11235;
    *(uint8_t*)0x7fff001fee14 = v11236;
    *(uint8_t*)0x7fff001fee13 = v11237;
    *(uint8_t*)0x7fff001fee12 = v11238;
    *(uint8_t*)0x7fff001fee11 = v11239;
    *(uint128_t*)0x7fff001fee10 = v12068;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t893;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v11461;
    *(uint8_t*)0x7fff001fee7e = v11462;
    *(uint8_t*)0x7fff001fee7d = v11463;
    *(uint8_t*)0x7fff001fee7c = v11464;
    *(uint8_t*)0x7fff001fee7b = v11465;
    *(uint8_t*)0x7fff001fee7a = v11466;
    *(uint8_t*)0x7fff001fee79 = v11467;
    *(uint8_t*)0x7fff001fee77 = v11450;
    *(uint8_t*)0x7fff001fee76 = v11451;
    *(uint8_t*)0x7fff001fee75 = v11452;
    *(uint8_t*)0x7fff001fee74 = v11453;
    *(uint8_t*)0x7fff001fee73 = v11454;
    *(uint8_t*)0x7fff001fee72 = v11455;
    *(uint8_t*)0x7fff001fee71 = v11456;
    *(uint128_t*)0x7fff001fee70 = v12297;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t894;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v11483;
    *(uint8_t*)0x7fff001fee8e = v11484;
    *(uint8_t*)0x7fff001fee8d = v11485;
    *(uint8_t*)0x7fff001fee8c = v11486;
    *(uint8_t*)0x7fff001fee8b = v11487;
    *(uint8_t*)0x7fff001fee8a = v11488;
    *(uint8_t*)0x7fff001fee89 = v11489;
    *(uint8_t*)0x7fff001fee87 = v11472;
    *(uint8_t*)0x7fff001fee86 = v11473;
    *(uint8_t*)0x7fff001fee85 = v11474;
    *(uint8_t*)0x7fff001fee84 = v11475;
    *(uint8_t*)0x7fff001fee83 = v11476;
    *(uint8_t*)0x7fff001fee82 = v11477;
    *(uint8_t*)0x7fff001fee81 = v11478;
    *(uint128_t*)0x7fff001fee80 = v12336;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t895;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v11524;
    *(uint8_t*)0x7fff001feeae = v11525;
    *(uint8_t*)0x7fff001feead = v11526;
    *(uint8_t*)0x7fff001feeac = v11527;
    *(uint8_t*)0x7fff001feeab = v11528;
    *(uint8_t*)0x7fff001feeaa = v11529;
    *(uint8_t*)0x7fff001feea9 = v11530;
    *(uint8_t*)0x7fff001feea7 = v11505;
    *(uint8_t*)0x7fff001feea6 = v11506;
    *(uint8_t*)0x7fff001feea5 = v11507;
    *(uint8_t*)0x7fff001feea4 = v11508;
    *(uint8_t*)0x7fff001feea3 = v11509;
    *(uint8_t*)0x7fff001feea2 = v11510;
    *(uint8_t*)0x7fff001feea1 = v11511;
    *(uint128_t*)0x7fff001feea0 = v12413;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t896;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v11584;
    *(uint8_t*)0x7fff001feede = v11585;
    *(uint8_t*)0x7fff001feedd = v11586;
    *(uint8_t*)0x7fff001feedc = v11587;
    *(uint8_t*)0x7fff001feedb = v11588;
    *(uint8_t*)0x7fff001feeda = v11589;
    *(uint8_t*)0x7fff001feed9 = v11590;
    *(uint8_t*)0x7fff001feed7 = v11565;
    *(uint8_t*)0x7fff001feed6 = v11566;
    *(uint8_t*)0x7fff001feed5 = v11567;
    *(uint8_t*)0x7fff001feed4 = v11568;
    *(uint8_t*)0x7fff001feed3 = v11569;
    *(uint8_t*)0x7fff001feed2 = v11570;
    *(uint8_t*)0x7fff001feed1 = v11571;
    *(uint128_t*)0x7fff001feed0 = v12528;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t897;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v11614;
    *(uint8_t*)0x7fff001feeee = v11615;
    *(uint8_t*)0x7fff001feeed = v11616;
    *(uint8_t*)0x7fff001feeec = v11617;
    *(uint8_t*)0x7fff001feeeb = v11618;
    *(uint8_t*)0x7fff001feeea = v11619;
    *(uint8_t*)0x7fff001feee9 = v11620;
    *(uint8_t*)0x7fff001feee7 = v11595;
    *(uint8_t*)0x7fff001feee6 = v11596;
    *(uint8_t*)0x7fff001feee5 = v11597;
    *(uint8_t*)0x7fff001feee4 = v11598;
    *(uint8_t*)0x7fff001feee3 = v11599;
    *(uint8_t*)0x7fff001feee2 = v11600;
    *(uint8_t*)0x7fff001feee1 = v11601;
    *(uint128_t*)0x7fff001feee0 = v12567;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t898;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v11625;
    *(uint8_t*)0x7fff001feefe = v11626;
    *(uint8_t*)0x7fff001feefd = v11627;
    *(uint8_t*)0x7fff001feefc = v11628;
    *(uint8_t*)0x7fff001feefb = v11629;
    *(uint8_t*)0x7fff001feefa = v11630;
    *(uint8_t*)0x7fff001feef9 = v11631;
    *(uint8_t*)0x7fff001feef7 = v11606;
    *(uint8_t*)0x7fff001feef6 = v11607;
    *(uint8_t*)0x7fff001feef5 = v11608;
    *(uint8_t*)0x7fff001feef4 = v11609;
    *(uint8_t*)0x7fff001feef3 = v11610;
    *(uint8_t*)0x7fff001feef2 = v11611;
    *(uint8_t*)0x7fff001feef1 = v11612;
    *(uint128_t*)0x7fff001feef0 = v12606;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274adfa: mov qword ptr [r8 - 8], r9
    *(uint8_t*)0x7fff001feff7 = t899;
    *(uint8_t*)0x7fff001feff6 = t900;
    *(uint8_t*)0x7fff001feff5 = t901;
    *(uint8_t*)0x7fff001feff4 = t902;
    *(uint8_t*)0x7fff001feff3 = t903;
    *(uint8_t*)0x7fff001feff2 = t904;
    *(uint8_t*)0x7fff001feff1 = t905;
    *(uint64_t*)0x7fff001feff0 = v12752;

    // 0x14274adfe: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t906;
    *(uint8_t*)0x7fff001fefee = t907;
    *(uint8_t*)0x7fff001fefed = t908;
    *(uint8_t*)0x7fff001fefec = t909;
    *(uint8_t*)0x7fff001fefeb = t910;
    *(uint8_t*)0x7fff001fefea = t911;
    *(uint8_t*)0x7fff001fefe9 = t912;
    *(uint64_t*)0x7fff001fefe8 = v12744;

    // 0x14274ae02: mov qword ptr [r8 - 0x18], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12742;

    // 0x14274ae06: mov qword ptr [r8 - 0x20], rdi
    *(uint8_t*)0x7fff001fefdf = t913;
    *(uint8_t*)0x7fff001fefde = t914;
    *(uint8_t*)0x7fff001fefdd = t915;
    *(uint8_t*)0x7fff001fefdc = t916;
    *(uint8_t*)0x7fff001fefdb = t917;
    *(uint8_t*)0x7fff001fefda = t918;
    *(uint8_t*)0x7fff001fefd9 = t919;
    *(uint64_t*)0x7fff001fefd8 = v12746;

    // 0x14274ae0a: mov qword ptr [r8 - 0x28], r11
    *(uint8_t*)0x7fff001fefd7 = t920;
    *(uint8_t*)0x7fff001fefd6 = t921;
    *(uint8_t*)0x7fff001fefd5 = t922;
    *(uint8_t*)0x7fff001fefd4 = t923;
    *(uint8_t*)0x7fff001fefd3 = t924;
    *(uint8_t*)0x7fff001fefd2 = t925;
    *(uint8_t*)0x7fff001fefd1 = t926;
    *(uint64_t*)0x7fff001fefd0 = v12756;

    // 0x14274ae0e: mov qword ptr [r8 - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t927;
    *(uint8_t*)0x7fff001fefce = t928;
    *(uint8_t*)0x7fff001fefcd = t929;
    *(uint8_t*)0x7fff001fefcc = t930;
    *(uint8_t*)0x7fff001fefcb = t931;
    *(uint8_t*)0x7fff001fefca = t932;
    *(uint8_t*)0x7fff001fefc9 = t933;
    *(uint64_t*)0x7fff001fefc8 = v12754;

    // 0x14274ae16: mov qword ptr [r8 - 0x68], 0xeacd96e
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0xe;
    *(uint8_t*)0x7fff001fef92 = 0xac;
    *(uint8_t*)0x7fff001fef91 = 0xd9;
    *(uint64_t*)0x7fff001fef90 = 0xeacd96e;

    // 0x14274ae1e: mov qword ptr [rax + 0x373f55], rdx
    *(uint64_t*)0x140377d18 = v12826;

    // 0x14274ae2c: mov qword ptr [r8 - 0xa0], rsi
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x21;
    *(uint64_t*)0x7fff001fef58 = v12850;

    // 0x14274ae4d: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed97 = t934;
    *(uint8_t*)0x7fff001fed96 = t935;
    *(uint8_t*)0x7fff001fed95 = t936;
    *(uint8_t*)0x7fff001fed94 = t937;
    *(uint8_t*)0x7fff001fed93 = t938;
    *(uint8_t*)0x7fff001fed92 = t939;
    *(uint8_t*)0x7fff001fed91 = t940;
    *(uint64_t*)0x7fff001fed90 = v12874;

    // 0x14274ae51: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001feddf = t941;
    *(uint8_t*)0x7fff001fedde = t942;
    *(uint8_t*)0x7fff001feddd = t943;
    *(uint8_t*)0x7fff001feddc = t944;
    *(uint8_t*)0x7fff001feddb = t945;
    *(uint8_t*)0x7fff001fedda = t946;
    *(uint8_t*)0x7fff001fedd9 = t947;
    *(uint64_t*)0x7fff001fedd8 = v12758;

    // 0x14274ae56: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v12826;

    // 0x14274ae5e: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fee8f = t948;
    *(uint8_t*)0x7fff001fee8e = t949;
    *(uint8_t*)0x7fff001fee8d = t950;
    *(uint8_t*)0x7fff001fee8c = t951;
    *(uint8_t*)0x7fff001fee8b = t952;
    *(uint8_t*)0x7fff001fee8a = t953;
    *(uint8_t*)0x7fff001fee89 = t954;
    *(uint64_t*)0x7fff001fee88 = v12740;

    // 0x14274ae6a: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001feeff = t955;
    *(uint8_t*)0x7fff001feefe = t956;
    *(uint8_t*)0x7fff001feefd = t957;
    *(uint8_t*)0x7fff001feefc = t958;
    *(uint8_t*)0x7fff001feefb = t959;
    *(uint8_t*)0x7fff001feefa = t960;
    *(uint8_t*)0x7fff001feef9 = t961;
    *(uint64_t*)0x7fff001feef8 = v12925;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t962;

    // 0x14049047e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x49;
    *(uint8_t*)0x7fff001fef49 = 0x4;
    *(uint64_t*)0x7fff001fef48 = 0x140490482;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed80 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed8f = t963;
    *(uint8_t*)0x7fff001fed8e = t964;
    *(uint8_t*)0x7fff001fed8d = t965;
    *(uint8_t*)0x7fff001fed8c = t966;
    *(uint8_t*)0x7fff001fed8b = t967;
    *(uint8_t*)0x7fff001fed8a = t968;
    *(uint8_t*)0x7fff001fed89 = t969;
    *(uint64_t*)0x7fff001fed88 = v12966;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedb7 = t970;
    *(uint8_t*)0x7fff001fedb6 = t971;
    *(uint8_t*)0x7fff001fedb5 = t972;
    *(uint8_t*)0x7fff001fedb4 = t973;
    *(uint8_t*)0x7fff001fedb3 = t974;
    *(uint8_t*)0x7fff001fedb2 = t975;
    *(uint8_t*)0x7fff001fedb1 = t976;
    *(uint64_t*)0x7fff001fedb0 = v12972;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedb8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fedc8 = v12976;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fedd7 = t977;
    *(uint8_t*)0x7fff001fedd6 = t978;
    *(uint8_t*)0x7fff001fedd5 = t979;
    *(uint8_t*)0x7fff001fedd4 = t980;
    *(uint8_t*)0x7fff001fedd3 = t981;
    *(uint8_t*)0x7fff001fedd2 = t982;
    *(uint8_t*)0x7fff001fedd1 = t983;
    *(uint64_t*)0x7fff001fedd0 = v12978;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee0f = t984;
    *(uint8_t*)0x7fff001fee0e = t985;
    *(uint8_t*)0x7fff001fee0d = t986;
    *(uint8_t*)0x7fff001fee0c = t987;
    *(uint8_t*)0x7fff001fee0b = t988;
    *(uint8_t*)0x7fff001fee0a = t989;
    *(uint8_t*)0x7fff001fee09 = t990;
    *(uint64_t*)0x7fff001fee08 = v12986;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed78 = v12998;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee10 = v13253;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed78 = v13267;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee28 = v13301;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed70 = v13314;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fed6f = t991;
    *(uint8_t*)0x7fff001fed6e = t992;
    *(uint8_t*)0x7fff001fed6d = t993;
    *(uint8_t*)0x7fff001fed6c = t994;
    *(uint8_t*)0x7fff001fed6b = t995;
    *(uint8_t*)0x7fff001fed6a = t996;
    *(uint8_t*)0x7fff001fed69 = t997;
    *(uint64_t*)0x7fff001fed68 = v13016;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee40 = v13376;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fee6f = t998;
    *(uint8_t*)0x7fff001fee6e = t999;
    *(uint8_t*)0x7fff001fee6d = t1000;
    *(uint8_t*)0x7fff001fee6c = t1001;
    *(uint8_t*)0x7fff001fee6b = t1002;
    *(uint8_t*)0x7fff001fee6a = t1003;
    *(uint8_t*)0x7fff001fee69 = t1004;
    *(uint64_t*)0x7fff001fee68 = v12996;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee70 = v13392;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee7f = t1005;
    *(uint8_t*)0x7fff001fee7e = t1006;
    *(uint8_t*)0x7fff001fee7d = t1007;
    *(uint8_t*)0x7fff001fee7c = t1008;
    *(uint8_t*)0x7fff001fee7b = t1009;
    *(uint8_t*)0x7fff001fee7a = t1010;
    *(uint8_t*)0x7fff001fee79 = t1011;
    *(uint64_t*)0x7fff001fee78 = v13000;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee87 = t1012;
    *(uint8_t*)0x7fff001fee86 = t1013;
    *(uint8_t*)0x7fff001fee85 = t1014;
    *(uint8_t*)0x7fff001fee84 = t1015;
    *(uint8_t*)0x7fff001fee83 = t1016;
    *(uint8_t*)0x7fff001fee82 = t1017;
    *(uint8_t*)0x7fff001fee81 = t1018;
    *(uint64_t*)0x7fff001fee80 = v13002;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee88 = v13004;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feea7 = t1019;
    *(uint8_t*)0x7fff001feea6 = t1020;
    *(uint8_t*)0x7fff001feea5 = t1021;
    *(uint8_t*)0x7fff001feea4 = t1022;
    *(uint8_t*)0x7fff001feea3 = t1023;
    *(uint8_t*)0x7fff001feea2 = t1024;
    *(uint8_t*)0x7fff001feea1 = t1025;
    *(uint64_t*)0x7fff001feea0 = v13008;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001feea8 = v13010;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001feed7 = t1026;
    *(uint8_t*)0x7fff001feed6 = t1027;
    *(uint8_t*)0x7fff001feed5 = t1028;
    *(uint8_t*)0x7fff001feed4 = t1029;
    *(uint8_t*)0x7fff001feed3 = t1030;
    *(uint8_t*)0x7fff001feed2 = t1031;
    *(uint8_t*)0x7fff001feed1 = t1032;
    *(uint64_t*)0x7fff001feed0 = v13389;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001feedf = t1033;
    *(uint8_t*)0x7fff001feede = t1034;
    *(uint8_t*)0x7fff001feedd = t1035;
    *(uint8_t*)0x7fff001feedc = t1036;
    *(uint8_t*)0x7fff001feedb = t1037;
    *(uint8_t*)0x7fff001feeda = t1038;
    *(uint8_t*)0x7fff001feed9 = t1039;
    *(uint64_t*)0x7fff001feed8 = v13018;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001feeef = v12618;
    *(uint8_t*)0x7fff001feeee = v12619;
    *(uint8_t*)0x7fff001feeed = v12620;
    *(uint8_t*)0x7fff001feeec = v12621;
    *(uint8_t*)0x7fff001feeeb = v12622;
    *(uint8_t*)0x7fff001feeea = v12623;
    *(uint8_t*)0x7fff001feee9 = v12624;
    *(uint8_t*)0x7fff001feee7 = v12571;
    *(uint8_t*)0x7fff001feee6 = v12572;
    *(uint8_t*)0x7fff001feee5 = v12573;
    *(uint8_t*)0x7fff001feee4 = v12574;
    *(uint8_t*)0x7fff001feee3 = v12575;
    *(uint8_t*)0x7fff001feee2 = v12576;
    *(uint8_t*)0x7fff001feee1 = v12577;
    *(uint128_t*)0x7fff001feee0 = v13020;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001feef7 = t1040;
    *(uint8_t*)0x7fff001feef6 = t1041;
    *(uint8_t*)0x7fff001feef5 = t1042;
    *(uint8_t*)0x7fff001feef4 = t1043;
    *(uint8_t*)0x7fff001feef3 = t1044;
    *(uint8_t*)0x7fff001feef2 = t1045;
    *(uint8_t*)0x7fff001feef1 = t1046;
    *(uint64_t*)0x7fff001feef0 = v13023;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fef1f = 0xff;
    *(uint8_t*)0x7fff001fef1e = 0xff;
    *(uint8_t*)0x7fff001fef1d = 0xff;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0xff;
    *(uint8_t*)0x7fff001fef1a = 0xff;
    *(uint8_t*)0x7fff001fef19 = 0xff;
    *(uint64_t*)0x7fff001fef18 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0x89;
    *(uint64_t*)0x7fff001fef20 = v13692;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v13714;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1047;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = v13080;
    *(uint8_t*)0x7fff001fed2e = v13081;
    *(uint8_t*)0x7fff001fed2d = v13082;
    *(uint8_t*)0x7fff001fed2c = v13083;
    *(uint8_t*)0x7fff001fed2b = v13084;
    *(uint8_t*)0x7fff001fed2a = v13085;
    *(uint8_t*)0x7fff001fed29 = v13086;
    *(uint8_t*)0x7fff001fed27 = v13061;
    *(uint8_t*)0x7fff001fed26 = v13062;
    *(uint8_t*)0x7fff001fed25 = v13063;
    *(uint8_t*)0x7fff001fed24 = v13064;
    *(uint8_t*)0x7fff001fed23 = v13065;
    *(uint8_t*)0x7fff001fed22 = v13066;
    *(uint8_t*)0x7fff001fed21 = v13067;
    *(uint128_t*)0x7fff001fed20 = v13747;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1048;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = v13110;
    *(uint8_t*)0x7fff001fed4e = v13111;
    *(uint8_t*)0x7fff001fed4d = v13112;
    *(uint8_t*)0x7fff001fed4c = v13113;
    *(uint8_t*)0x7fff001fed4b = v13114;
    *(uint8_t*)0x7fff001fed4a = v13115;
    *(uint8_t*)0x7fff001fed49 = v13116;
    *(uint8_t*)0x7fff001fed47 = v13091;
    *(uint8_t*)0x7fff001fed46 = v13092;
    *(uint8_t*)0x7fff001fed45 = v13093;
    *(uint8_t*)0x7fff001fed44 = v13094;
    *(uint8_t*)0x7fff001fed43 = v13095;
    *(uint8_t*)0x7fff001fed42 = v13096;
    *(uint8_t*)0x7fff001fed41 = v13097;
    *(uint128_t*)0x7fff001fed40 = v13824;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1049;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = v13151;
    *(uint8_t*)0x7fff001fed6e = v13152;
    *(uint8_t*)0x7fff001fed6d = v13153;
    *(uint8_t*)0x7fff001fed6c = v13154;
    *(uint8_t*)0x7fff001fed6b = v13155;
    *(uint8_t*)0x7fff001fed6a = v13156;
    *(uint8_t*)0x7fff001fed69 = v13157;
    *(uint8_t*)0x7fff001fed67 = v13140;
    *(uint8_t*)0x7fff001fed66 = v13141;
    *(uint8_t*)0x7fff001fed65 = v13142;
    *(uint8_t*)0x7fff001fed64 = v13143;
    *(uint8_t*)0x7fff001fed63 = v13144;
    *(uint8_t*)0x7fff001fed62 = v13145;
    *(uint8_t*)0x7fff001fed61 = v13146;
    *(uint128_t*)0x7fff001fed60 = v13901;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1050;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v13257;
    *(uint8_t*)0x7fff001fedae = v13258;
    *(uint8_t*)0x7fff001fedad = v13259;
    *(uint8_t*)0x7fff001fedac = v13260;
    *(uint8_t*)0x7fff001fedab = v13261;
    *(uint8_t*)0x7fff001fedaa = v13262;
    *(uint8_t*)0x7fff001feda9 = v13263;
    *(uint8_t*)0x7fff001feda7 = v13219;
    *(uint8_t*)0x7fff001feda6 = v13220;
    *(uint8_t*)0x7fff001feda5 = v13221;
    *(uint8_t*)0x7fff001feda4 = v13222;
    *(uint8_t*)0x7fff001feda3 = v13223;
    *(uint8_t*)0x7fff001feda2 = v13224;
    *(uint8_t*)0x7fff001feda1 = v13225;
    *(uint128_t*)0x7fff001feda0 = v14054;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1051;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v13447;
    *(uint8_t*)0x7fff001fee0e = v13448;
    *(uint8_t*)0x7fff001fee0d = v13449;
    *(uint8_t*)0x7fff001fee0c = v13450;
    *(uint8_t*)0x7fff001fee0b = v13451;
    *(uint8_t*)0x7fff001fee0a = v13452;
    *(uint8_t*)0x7fff001fee09 = v13453;
    *(uint8_t*)0x7fff001fee07 = v13436;
    *(uint8_t*)0x7fff001fee06 = v13437;
    *(uint8_t*)0x7fff001fee05 = v13438;
    *(uint8_t*)0x7fff001fee04 = v13439;
    *(uint8_t*)0x7fff001fee03 = v13440;
    *(uint8_t*)0x7fff001fee02 = v13441;
    *(uint8_t*)0x7fff001fee01 = v13442;
    *(uint128_t*)0x7fff001fee00 = v14283;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1052;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v13469;
    *(uint8_t*)0x7fff001fee1e = v13470;
    *(uint8_t*)0x7fff001fee1d = v13471;
    *(uint8_t*)0x7fff001fee1c = v13472;
    *(uint8_t*)0x7fff001fee1b = v13473;
    *(uint8_t*)0x7fff001fee1a = v13474;
    *(uint8_t*)0x7fff001fee19 = v13475;
    *(uint8_t*)0x7fff001fee17 = v13458;
    *(uint8_t*)0x7fff001fee16 = v13459;
    *(uint8_t*)0x7fff001fee15 = v13460;
    *(uint8_t*)0x7fff001fee14 = v13461;
    *(uint8_t*)0x7fff001fee13 = v13462;
    *(uint8_t*)0x7fff001fee12 = v13463;
    *(uint8_t*)0x7fff001fee11 = v13464;
    *(uint128_t*)0x7fff001fee10 = v14322;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1053;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = v13510;
    *(uint8_t*)0x7fff001fee3e = v13511;
    *(uint8_t*)0x7fff001fee3d = v13512;
    *(uint8_t*)0x7fff001fee3c = v13513;
    *(uint8_t*)0x7fff001fee3b = v13514;
    *(uint8_t*)0x7fff001fee3a = v13515;
    *(uint8_t*)0x7fff001fee39 = v13516;
    *(uint8_t*)0x7fff001fee37 = v13491;
    *(uint8_t*)0x7fff001fee36 = v13492;
    *(uint8_t*)0x7fff001fee35 = v13493;
    *(uint8_t*)0x7fff001fee34 = v13494;
    *(uint8_t*)0x7fff001fee33 = v13495;
    *(uint8_t*)0x7fff001fee32 = v13496;
    *(uint8_t*)0x7fff001fee31 = v13497;
    *(uint128_t*)0x7fff001fee30 = v14399;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1054;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v13570;
    *(uint8_t*)0x7fff001fee6e = v13571;
    *(uint8_t*)0x7fff001fee6d = v13572;
    *(uint8_t*)0x7fff001fee6c = v13573;
    *(uint8_t*)0x7fff001fee6b = v13574;
    *(uint8_t*)0x7fff001fee6a = v13575;
    *(uint8_t*)0x7fff001fee69 = v13576;
    *(uint8_t*)0x7fff001fee67 = v13551;
    *(uint8_t*)0x7fff001fee66 = v13552;
    *(uint8_t*)0x7fff001fee65 = v13553;
    *(uint8_t*)0x7fff001fee64 = v13554;
    *(uint8_t*)0x7fff001fee63 = v13555;
    *(uint8_t*)0x7fff001fee62 = v13556;
    *(uint8_t*)0x7fff001fee61 = v13557;
    *(uint128_t*)0x7fff001fee60 = v14514;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1055;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v13600;
    *(uint8_t*)0x7fff001fee7e = v13601;
    *(uint8_t*)0x7fff001fee7d = v13602;
    *(uint8_t*)0x7fff001fee7c = v13603;
    *(uint8_t*)0x7fff001fee7b = v13604;
    *(uint8_t*)0x7fff001fee7a = v13605;
    *(uint8_t*)0x7fff001fee79 = v13606;
    *(uint8_t*)0x7fff001fee77 = v13581;
    *(uint8_t*)0x7fff001fee76 = v13582;
    *(uint8_t*)0x7fff001fee75 = v13583;
    *(uint8_t*)0x7fff001fee74 = v13584;
    *(uint8_t*)0x7fff001fee73 = v13585;
    *(uint8_t*)0x7fff001fee72 = v13586;
    *(uint8_t*)0x7fff001fee71 = v13587;
    *(uint128_t*)0x7fff001fee70 = v14553;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1056;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v13611;
    *(uint8_t*)0x7fff001fee8e = v13612;
    *(uint8_t*)0x7fff001fee8d = v13613;
    *(uint8_t*)0x7fff001fee8c = v13614;
    *(uint8_t*)0x7fff001fee8b = v13615;
    *(uint8_t*)0x7fff001fee8a = v13616;
    *(uint8_t*)0x7fff001fee89 = v13617;
    *(uint8_t*)0x7fff001fee87 = v13592;
    *(uint8_t*)0x7fff001fee86 = v13593;
    *(uint8_t*)0x7fff001fee85 = v13594;
    *(uint8_t*)0x7fff001fee84 = v13595;
    *(uint8_t*)0x7fff001fee83 = v13596;
    *(uint8_t*)0x7fff001fee82 = v13597;
    *(uint8_t*)0x7fff001fee81 = v13598;
    *(uint128_t*)0x7fff001fee80 = v14592;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001fef47 = t1057;
    *(uint8_t*)0x7fff001fef46 = t1058;
    *(uint8_t*)0x7fff001fef45 = t1059;
    *(uint8_t*)0x7fff001fef44 = t1060;
    *(uint8_t*)0x7fff001fef43 = t1061;
    *(uint8_t*)0x7fff001fef42 = t1062;
    *(uint8_t*)0x7fff001fef41 = t1063;
    *(uint64_t*)0x7fff001fef40 = v14726;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fef3f = t1064;
    *(uint8_t*)0x7fff001fef3e = t1065;
    *(uint8_t*)0x7fff001fef3d = t1066;
    *(uint8_t*)0x7fff001fef3c = t1067;
    *(uint8_t*)0x7fff001fef3b = t1068;
    *(uint8_t*)0x7fff001fef3a = t1069;
    *(uint8_t*)0x7fff001fef39 = t1070;
    *(uint64_t*)0x7fff001fef38 = v14732;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0xe;
    *(uint8_t*)0x7fff001fef32 = 0xac;
    *(uint8_t*)0x7fff001fef31 = 0xd8;
    *(uint64_t*)0x7fff001fef30 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v14772;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v14798;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0xd;
    *(uint8_t*)0x7fff001feee9 = 0x1f;
    *(uint64_t*)0x7fff001feee8 = v14816;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fed20 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fed4f = t1071;
    *(uint8_t*)0x7fff001fed4e = t1072;
    *(uint8_t*)0x7fff001fed4d = t1073;
    *(uint8_t*)0x7fff001fed4c = t1074;
    *(uint8_t*)0x7fff001fed4b = t1075;
    *(uint8_t*)0x7fff001fed4a = t1076;
    *(uint8_t*)0x7fff001fed49 = t1077;
    *(uint64_t*)0x7fff001fed48 = v14842;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001feda0 = v14796;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001fee00 = v14798;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee08 = v14882;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fee70 = v14772;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fee88 = v14796;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t1078;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x39;
    *(uint8_t*)0x7fff001feed9 = 0x4d;
    *(uint64_t*)0x7fff001feed8 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fed10 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed18 = v14946;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed47 = t1079;
    *(uint8_t*)0x7fff001fed46 = t1080;
    *(uint8_t*)0x7fff001fed45 = t1081;
    *(uint8_t*)0x7fff001fed44 = t1082;
    *(uint8_t*)0x7fff001fed43 = t1083;
    *(uint8_t*)0x7fff001fed42 = t1084;
    *(uint8_t*)0x7fff001fed41 = t1085;
    *(uint64_t*)0x7fff001fed40 = v14952;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fed48 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fed58 = v14956;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fed67 = t1086;
    *(uint8_t*)0x7fff001fed66 = t1087;
    *(uint8_t*)0x7fff001fed65 = t1088;
    *(uint8_t*)0x7fff001fed64 = t1089;
    *(uint8_t*)0x7fff001fed63 = t1090;
    *(uint8_t*)0x7fff001fed62 = t1091;
    *(uint8_t*)0x7fff001fed61 = t1092;
    *(uint64_t*)0x7fff001fed60 = v14958;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fed68 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fed78 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fed88 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fed98 = v14966;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fed08 = v14978;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feda0 = v15233;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feda8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fed08 = v15247;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fedb8 = v15281;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fed08 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fed00 = v15294;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fecff = t1093;
    *(uint8_t*)0x7fff001fecfe = t1094;
    *(uint8_t*)0x7fff001fecfd = t1095;
    *(uint8_t*)0x7fff001fecfc = t1096;
    *(uint8_t*)0x7fff001fecfb = t1097;
    *(uint8_t*)0x7fff001fecfa = t1098;
    *(uint8_t*)0x7fff001fecf9 = t1099;
    *(uint64_t*)0x7fff001fecf8 = v14996;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fedd0 = v15356;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fedd8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fede8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14976;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fee00 = v15372;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fee0f = t1100;
    *(uint8_t*)0x7fff001fee0e = t1101;
    *(uint8_t*)0x7fff001fee0d = t1102;
    *(uint8_t*)0x7fff001fee0c = t1103;
    *(uint8_t*)0x7fff001fee0b = t1104;
    *(uint8_t*)0x7fff001fee0a = t1105;
    *(uint8_t*)0x7fff001fee09 = t1106;
    *(uint64_t*)0x7fff001fee08 = v14980;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fee17 = t1107;
    *(uint8_t*)0x7fff001fee16 = t1108;
    *(uint8_t*)0x7fff001fee15 = t1109;
    *(uint8_t*)0x7fff001fee14 = t1110;
    *(uint8_t*)0x7fff001fee13 = t1111;
    *(uint8_t*)0x7fff001fee12 = t1112;
    *(uint8_t*)0x7fff001fee11 = t1113;
    *(uint64_t*)0x7fff001fee10 = v14982;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fee18 = v14984;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fee37 = t1114;
    *(uint8_t*)0x7fff001fee36 = t1115;
    *(uint8_t*)0x7fff001fee35 = t1116;
    *(uint8_t*)0x7fff001fee34 = t1117;
    *(uint8_t*)0x7fff001fee33 = t1118;
    *(uint8_t*)0x7fff001fee32 = t1119;
    *(uint8_t*)0x7fff001fee31 = t1120;
    *(uint64_t*)0x7fff001fee30 = v14988;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v14990;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fee67 = t1121;
    *(uint8_t*)0x7fff001fee66 = t1122;
    *(uint8_t*)0x7fff001fee65 = t1123;
    *(uint8_t*)0x7fff001fee64 = t1124;
    *(uint8_t*)0x7fff001fee63 = t1125;
    *(uint8_t*)0x7fff001fee62 = t1126;
    *(uint8_t*)0x7fff001fee61 = t1127;
    *(uint64_t*)0x7fff001fee60 = v15369;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fee68 = v14998;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fee7f = v14604;
    *(uint8_t*)0x7fff001fee7e = v14605;
    *(uint8_t*)0x7fff001fee7d = v14606;
    *(uint8_t*)0x7fff001fee7c = v14607;
    *(uint8_t*)0x7fff001fee7b = v14608;
    *(uint8_t*)0x7fff001fee7a = v14609;
    *(uint8_t*)0x7fff001fee79 = v14610;
    *(uint8_t*)0x7fff001fee77 = v14557;
    *(uint8_t*)0x7fff001fee76 = v14558;
    *(uint8_t*)0x7fff001fee75 = v14559;
    *(uint8_t*)0x7fff001fee74 = v14560;
    *(uint8_t*)0x7fff001fee73 = v14561;
    *(uint8_t*)0x7fff001fee72 = v14562;
    *(uint8_t*)0x7fff001fee71 = v14563;
    *(uint128_t*)0x7fff001fee70 = v15000;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x7f;
    *(uint8_t*)0x7fff001fee84 = 0xff;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x1f;
    *(uint8_t*)0x7fff001fee81 = 0xef;
    *(uint64_t*)0x7fff001fee80 = v15003;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001feeb0 = v15672;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v15694;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1128;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = v15090;
    *(uint8_t*)0x7fff001fec8e = v15091;
    *(uint8_t*)0x7fff001fec8d = v15092;
    *(uint8_t*)0x7fff001fec8c = v15093;
    *(uint8_t*)0x7fff001fec8b = v15094;
    *(uint8_t*)0x7fff001fec8a = v15095;
    *(uint8_t*)0x7fff001fec89 = v15096;
    *(uint8_t*)0x7fff001fec87 = v15071;
    *(uint8_t*)0x7fff001fec86 = v15072;
    *(uint8_t*)0x7fff001fec85 = v15073;
    *(uint8_t*)0x7fff001fec84 = v15074;
    *(uint8_t*)0x7fff001fec83 = v15075;
    *(uint8_t*)0x7fff001fec82 = v15076;
    *(uint8_t*)0x7fff001fec81 = v15077;
    *(uint128_t*)0x7fff001fec80 = v15803;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1129;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecaf = v15131;
    *(uint8_t*)0x7fff001fecae = v15132;
    *(uint8_t*)0x7fff001fecad = v15133;
    *(uint8_t*)0x7fff001fecac = v15134;
    *(uint8_t*)0x7fff001fecab = v15135;
    *(uint8_t*)0x7fff001fecaa = v15136;
    *(uint8_t*)0x7fff001feca9 = v15137;
    *(uint8_t*)0x7fff001feca7 = v15120;
    *(uint8_t*)0x7fff001feca6 = v15121;
    *(uint8_t*)0x7fff001feca5 = v15122;
    *(uint8_t*)0x7fff001feca4 = v15123;
    *(uint8_t*)0x7fff001feca3 = v15124;
    *(uint8_t*)0x7fff001feca2 = v15125;
    *(uint8_t*)0x7fff001feca1 = v15126;
    *(uint128_t*)0x7fff001feca0 = v15880;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x200007fff001fef08;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint128_t*)0x7fff001fed00 = 0x7fff001feed8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x7fff001fef100000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1130;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v15449;
    *(uint8_t*)0x7fff001fed5e = v15450;
    *(uint8_t*)0x7fff001fed5d = v15451;
    *(uint8_t*)0x7fff001fed5c = v15452;
    *(uint8_t*)0x7fff001fed5b = v15453;
    *(uint8_t*)0x7fff001fed5a = v15454;
    *(uint8_t*)0x7fff001fed59 = v15455;
    *(uint8_t*)0x7fff001fed57 = v15438;
    *(uint8_t*)0x7fff001fed56 = v15439;
    *(uint8_t*)0x7fff001fed55 = v15440;
    *(uint8_t*)0x7fff001fed54 = v15441;
    *(uint8_t*)0x7fff001fed53 = v15442;
    *(uint8_t*)0x7fff001fed52 = v15443;
    *(uint8_t*)0x7fff001fed51 = v15444;
    *(uint128_t*)0x7fff001fed50 = v16299;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1131;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v15490;
    *(uint8_t*)0x7fff001fed7e = v15491;
    *(uint8_t*)0x7fff001fed7d = v15492;
    *(uint8_t*)0x7fff001fed7c = v15493;
    *(uint8_t*)0x7fff001fed7b = v15494;
    *(uint8_t*)0x7fff001fed7a = v15495;
    *(uint8_t*)0x7fff001fed79 = v15496;
    *(uint8_t*)0x7fff001fed77 = v15471;
    *(uint8_t*)0x7fff001fed76 = v15472;
    *(uint8_t*)0x7fff001fed75 = v15473;
    *(uint8_t*)0x7fff001fed74 = v15474;
    *(uint8_t*)0x7fff001fed73 = v15475;
    *(uint8_t*)0x7fff001fed72 = v15476;
    *(uint8_t*)0x7fff001fed71 = v15477;
    *(uint128_t*)0x7fff001fed70 = v16376;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1132;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v15550;
    *(uint8_t*)0x7fff001fedae = v15551;
    *(uint8_t*)0x7fff001fedad = v15552;
    *(uint8_t*)0x7fff001fedac = v15553;
    *(uint8_t*)0x7fff001fedab = v15554;
    *(uint8_t*)0x7fff001fedaa = v15555;
    *(uint8_t*)0x7fff001feda9 = v15556;
    *(uint8_t*)0x7fff001feda7 = v15531;
    *(uint8_t*)0x7fff001feda6 = v15532;
    *(uint8_t*)0x7fff001feda5 = v15533;
    *(uint8_t*)0x7fff001feda4 = v15534;
    *(uint8_t*)0x7fff001feda3 = v15535;
    *(uint8_t*)0x7fff001feda2 = v15536;
    *(uint8_t*)0x7fff001feda1 = v15537;
    *(uint128_t*)0x7fff001feda0 = v16491;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1133;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v15580;
    *(uint8_t*)0x7fff001fedbe = v15581;
    *(uint8_t*)0x7fff001fedbd = v15582;
    *(uint8_t*)0x7fff001fedbc = v15583;
    *(uint8_t*)0x7fff001fedbb = v15584;
    *(uint8_t*)0x7fff001fedba = v15585;
    *(uint8_t*)0x7fff001fedb9 = v15586;
    *(uint8_t*)0x7fff001fedb7 = v15561;
    *(uint8_t*)0x7fff001fedb6 = v15562;
    *(uint8_t*)0x7fff001fedb5 = v15563;
    *(uint8_t*)0x7fff001fedb4 = v15564;
    *(uint8_t*)0x7fff001fedb3 = v15565;
    *(uint8_t*)0x7fff001fedb2 = v15566;
    *(uint8_t*)0x7fff001fedb1 = v15567;
    *(uint128_t*)0x7fff001fedb0 = v16530;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1134;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v15591;
    *(uint8_t*)0x7fff001fedce = v15592;
    *(uint8_t*)0x7fff001fedcd = v15593;
    *(uint8_t*)0x7fff001fedcc = v15594;
    *(uint8_t*)0x7fff001fedcb = v15595;
    *(uint8_t*)0x7fff001fedca = v15596;
    *(uint8_t*)0x7fff001fedc9 = v15597;
    *(uint8_t*)0x7fff001fedc7 = v15572;
    *(uint8_t*)0x7fff001fedc6 = v15573;
    *(uint8_t*)0x7fff001fedc5 = v15574;
    *(uint8_t*)0x7fff001fedc4 = v15575;
    *(uint8_t*)0x7fff001fedc3 = v15576;
    *(uint8_t*)0x7fff001fedc2 = v15577;
    *(uint8_t*)0x7fff001fedc1 = v15578;
    *(uint128_t*)0x7fff001fedc0 = v16569;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fec57 = t1114;
    *(uint8_t*)0x7fff001fec56 = t1115;
    *(uint8_t*)0x7fff001fec55 = t1116;
    *(uint8_t*)0x7fff001fec54 = t1117;
    *(uint8_t*)0x7fff001fec53 = t1118;
    *(uint8_t*)0x7fff001fec52 = t1119;
    *(uint8_t*)0x7fff001fec51 = t1120;
    *(uint64_t*)0x7fff001fec50 = v14988;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001feed7 = t1135;
    *(uint8_t*)0x7fff001feed6 = t1136;
    *(uint8_t*)0x7fff001feed5 = t1137;
    *(uint8_t*)0x7fff001feed4 = t1138;
    *(uint8_t*)0x7fff001feed3 = t1139;
    *(uint8_t*)0x7fff001feed2 = t1140;
    *(uint8_t*)0x7fff001feed1 = t1141;
    *(uint64_t*)0x7fff001feed0 = v16733;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001feecf = t1142;
    *(uint8_t*)0x7fff001feece = t1143;
    *(uint8_t*)0x7fff001feecd = t1144;
    *(uint8_t*)0x7fff001feecc = t1145;
    *(uint8_t*)0x7fff001feecb = t1146;
    *(uint8_t*)0x7fff001feeca = t1147;
    *(uint8_t*)0x7fff001feec9 = t1148;
    *(uint64_t*)0x7fff001feec8 = v16721;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001feec7 = t1149;
    *(uint8_t*)0x7fff001feec6 = t1150;
    *(uint8_t*)0x7fff001feec5 = t1151;
    *(uint8_t*)0x7fff001feec4 = t1152;
    *(uint8_t*)0x7fff001feec3 = t1153;
    *(uint8_t*)0x7fff001feec2 = t1154;
    *(uint8_t*)0x7fff001feec1 = t1155;
    *(uint64_t*)0x7fff001feec0 = v16731;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v16719;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xef;
    *(uint64_t*)0x7fff001feeb0 = v16723;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xef;
    *(uint64_t*)0x7fff001feea8 = v16739;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001feea7 = t1156;
    *(uint8_t*)0x7fff001feea6 = t1157;
    *(uint8_t*)0x7fff001feea5 = t1158;
    *(uint8_t*)0x7fff001feea4 = t1159;
    *(uint8_t*)0x7fff001feea3 = t1160;
    *(uint8_t*)0x7fff001feea2 = t1161;
    *(uint8_t*)0x7fff001feea1 = t1162;
    *(uint64_t*)0x7fff001feea0 = v16735;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fee9f = t1163;
    *(uint8_t*)0x7fff001fee9e = t1164;
    *(uint8_t*)0x7fff001fee9d = t1165;
    *(uint8_t*)0x7fff001fee9c = t1166;
    *(uint8_t*)0x7fff001fee9b = t1167;
    *(uint8_t*)0x7fff001fee9a = t1168;
    *(uint8_t*)0x7fff001fee99 = t1169;
    *(uint64_t*)0x7fff001fee98 = v16737;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fee57 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xef;
    *(uint64_t*)0x7fff001fee68 = v16741;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0xe;
    *(uint8_t*)0x7fff001fee92 = 0xac;
    *(uint8_t*)0x7fff001fee91 = 0xc8;
    *(uint64_t*)0x7fff001fee90 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xee;
    *(uint64_t*)0x140377d18 = v16846;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x1b;
    *(uint8_t*)0x7fff001fee29 = 0x8;
    *(uint64_t*)0x7fff001fee28 = v16870;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fec67 = t1170;
    *(uint8_t*)0x7fff001fec66 = t1171;
    *(uint8_t*)0x7fff001fec65 = t1172;
    *(uint8_t*)0x7fff001fec64 = t1173;
    *(uint8_t*)0x7fff001fec63 = t1174;
    *(uint8_t*)0x7fff001fec62 = t1175;
    *(uint8_t*)0x7fff001fec61 = t1176;
    *(uint64_t*)0x7fff001fec60 = v16885;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fece7 = t1177;
    *(uint8_t*)0x7fff001fece6 = t1178;
    *(uint8_t*)0x7fff001fece5 = t1179;
    *(uint8_t*)0x7fff001fece4 = t1180;
    *(uint8_t*)0x7fff001fece3 = t1181;
    *(uint8_t*)0x7fff001fece2 = t1182;
    *(uint8_t*)0x7fff001fece1 = t1183;
    *(uint64_t*)0x7fff001fece0 = v16717;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v16846;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16715;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x38;
    *(uint64_t*)0x7fff001fedc8 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint8_t*)0x7fff001fec5b = 0x40;
    *(uint8_t*)0x7fff001fec5a = 0x44;
    *(uint8_t*)0x7fff001fec59 = 0xbb;
    *(uint64_t*)0x7fff001fec58 = 0x14044bb01;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    *(bytes<0>*)<sym> = t1184;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x44;
    *(uint8_t*)0x7fff001fee19 = 0xbb;
    *(uint64_t*)0x7fff001fee18 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fee17 = t1185;
    *(uint8_t*)0x7fff001fee16 = t1186;
    *(uint8_t*)0x7fff001fee15 = t1187;
    *(uint8_t*)0x7fff001fee14 = t1188;
    *(uint8_t*)0x7fff001fee13 = t1189;
    *(uint8_t*)0x7fff001fee12 = t1190;
    *(uint8_t*)0x7fff001fee11 = t1191;
    *(uint64_t*)0x7fff001fee10 = v16993;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xef;
    *(uint64_t*)0x7fff001fee08 = v17025;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fee07 = t1192;
    *(uint8_t*)0x7fff001fee06 = t1193;
    *(uint8_t*)0x7fff001fee05 = t1194;
    *(uint8_t*)0x7fff001fee04 = t1195;
    *(uint8_t*)0x7fff001fee03 = t1196;
    *(uint8_t*)0x7fff001fee02 = t1197;
    *(uint8_t*)0x7fff001fee01 = t1198;
    *(uint64_t*)0x7fff001fee00 = v17023;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x9;
    *(uint64_t*)0x7fff001fedd8 = 0x1401b090d;

    // 0x92e408184cad9c52: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1199;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1199;

    // 0x92e408184cad9c54: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1200;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1200;

    // 0x92e408184cad9c56: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1201;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1201;

    // 0x92e408184cad9c58: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1202;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1202;

    // 0x92e408184cad9c5a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1203;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1203;

    // 0x92e408184cad9c5c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1204;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1204;

    // 0x92e408184cad9c5e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1205;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1205;

    // 0x92e408184cad9c60: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1206;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1206;

    // 0x92e408184cad9c62: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1207;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1207;

    // 0x92e408184cad9c64: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1208;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1208;

    // 0x92e408184cad9c66: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1209;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1209;

    // 0x92e408184cad9c68: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1210;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1210;

    // 0x92e408184cad9c6a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1211;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1211;

    // 0x92e408184cad9c6c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1212;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1212;

    // 0x92e408184cad9c6e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1213;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1213;

    // 0x92e408184cad9c70: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1214;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1214;

    // 0x92e408184cad9c72: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1215;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1215;

    // 0x92e408184cad9c74: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1216;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1216;

    // 0x92e408184cad9c76: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1217;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1217;

    // 0x92e408184cad9c78: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1218;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1218;

    // 0x92e408184cad9c7a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1219;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1219;

    // 0x92e408184cad9c7c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1220;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1220;

    // 0x92e408184cad9c7e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1221;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1221;

    // 0x92e408184cad9c80: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1222;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1222;

    // 0x92e408184cad9c82: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1223;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1223;

    // 0x92e408184cad9c84: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1224;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1224;

    // 0x92e408184cad9c86: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1225;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1225;

    // 0x92e408184cad9c88: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1226;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1226;

    // 0x92e408184cad9c8a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1227;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1227;

    // 0x92e408184cad9c8c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1228;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1228;

    // 0x92e408184cad9c8e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1229;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1229;

    // 0x92e408184cad9c90: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1230;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1230;

    // 0x92e408184cad9c92: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1231;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1231;

    // 0x92e408184cad9c94: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1232;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1232;

    // 0x92e408184cad9c96: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1233;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1233;

    // 0x92e408184cad9c98: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1234;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1234;

    // 0x92e408184cad9c9a: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1235;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1235;

    // 0x92e408184cad9c9c: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1236;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1236;

    // 0x92e408184cad9c9e: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1237;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1237;

    // 0x92e408184cad9ca0: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1238;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1238;

    // 0x92e408184cad9ca2: add byte ptr [rax], al
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1239;
    *(uint8_t*)0xfc8c3c40595f3ee0 = t1239;
```
