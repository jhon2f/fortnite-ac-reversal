# Devirtualized pseudocode — chain driver_140499236

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140499236` |
| seed | `0x19da43ba363f1e8c` |
| insns_emulated | `2031` |
| expected_insns | `1900` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1851 |
| raw mem_writes | 1618 |
| stmts after lifting | 3469 |
| constant-only writes before fold | 1891 |
| constant-only writes after fold  | 1891 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1352 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3282 + v3317)
    t2 = (v5622 ^ v5618)
    t3 = (v5624 * v5618)
    t4 = (v5635 >> 0x3c)
    t5 = (v5644 >> 0x20)
    t6 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
    t7 = (v5653 ^ v5631)
    t8 = (v5670 * v5618)
    t9 = (v5683 ^ v5681)
   t10 = (v5685 * v5681)
   t11 = (v5696 >> 0x3c)
   t12 = (v5705 >> 0x20)
   t13 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t14 = (v5714 ^ v5692)
   t15 = (v5721 * v5681)
   t16 = (v5728 ^ v5677)
   t17 = (v5739 ^ v5732)
   t18 = (v5750 ^ v5748)
   t19 = (v5752 * v5748)
   t20 = (v5763 >> 0x3c)
   t21 = (v5772 >> 0x20)
   t22 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t23 = (v5781 ^ v5759)
   t24 = (v5788 * v5748)
   t25 = (v5795 ^ v5677)
   t26 = (v5806 ^ v5799)
   t27 = (v5808 | v5741)
   t28 = concat(extract<63:8>(v5741), ((v5872 == 1) ? 0x1 : 0x0))
   t29 = (v5878 ^ v5876)
   t30 = (v5880 * v5876)
   t31 = (v5891 >> 0x3c)
   t32 = (v5900 >> 0x20)
   t33 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t34 = concat(extract<63:8>(v5741), 0x0)
   t35 = (v5909 ^ v5887)
   t36 = (v5923 * v5876)
   t37 = (v5930 ^ v5677)
   t38 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
   t39 = (v5620 ^ v5960)
   t40 = (v5962 * v5960)
   t41 = (v5973 >> 0x3c)
   t42 = (v5982 >> 0x20)
   t43 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
   t44 = (v5991 ^ v5969)
   t45 = (v6007 * v5960)
   t46 = (v6014 ^ v5677)
   t47 = (v6025 - v5272)
   t48 = (v6059 + v6051)
   t49 = (v6018 - v6218)
   t50 = (v6275 + v6267)
   t51 = (v6488 * v3230)
   t52 = (v6498 * v6500)
   t53 = (v6510 * v3256)
   t54 = (v6548 + v6500)
   t55 = (v6550 - v6558)
   t56 = (v6558 + v3297)
   t57 = (v6580 + v6572)
   t58 = (v7585 & v7583)
   t59 = (0x6 + v7570)
   t60 = (v7594 & v7583)
   t61 = (v7570 >> 0x23)
   t62 = zext<?>(v7618)
   t63 = (v7619 << 0x23)
   t64 = (v7627 | v7596)
   t65 = (v7654 ^ v7652)
   t66 = (v7658 * v7652)
   t67 = (v7669 >> 0x3c)
   t68 = (v7680 >> 0x20)
   t69 = (v7682 >> (zext<64>(extract<7:0>(v7671)) & 0x3f))
   t70 = (v7696 - v7634)
   t71 = (v7689 ^ v7665)
   t72 = (v7721 * v7652)
   t73 = (v7734 ^ v7732)
   t74 = (v7738 * v7732)
   t75 = (v7749 >> 0x3c)
   t76 = (v7758 >> 0x20)
   t77 = (v7760 >> (zext<64>(extract<7:0>(v7751)) & 0x3f))
   t78 = (v7767 ^ v7745)
   t79 = (v7774 * v7732)
   t80 = (v7728 ^ v7781)
   t81 = (v7794 ^ v7792)
   t82 = (v7798 * v7792)
   t83 = (v7809 >> 0x3c)
   t84 = (v7818 >> 0x20)
   t85 = (v7820 >> (zext<64>(extract<7:0>(v7811)) & 0x3f))
   t86 = (v7834 + v7785)
   t87 = (v7827 ^ v7805)
   t88 = (v7844 * v7792)
   t89 = (v7851 ^ v7781)
   t90 = (v7864 ^ v7862)
   t91 = (v7877 * v7862)
   t92 = (v7888 >> 0x3c)
   t93 = (v7897 >> 0x20)
   t94 = (v7899 >> (zext<64>(extract<7:0>(v7890)) & 0x3f))
   t95 = (v7913 ^ v7855)
   t96 = (v7906 ^ v7884)
   t97 = (v7922 * v7862)
   t98 = (v7929 ^ v7781)
   t99 = (v7940 ^ v7933)
  t100 = (v7942 | v7915)
  t101 = concat(0x0, ((v7961 == 1) ? 0x1 : 0x0))
  t102 = (v7796 ^ v8112)
  t103 = (v8114 * v8112)
  t104 = (v8125 >> 0x3c)
  t105 = (v8134 >> 0x20)
  t106 = (v8136 >> (zext<64>(extract<7:0>(v8127)) & 0x3f))
  t107 = (v8143 ^ v8121)
  t108 = (v8163 * v8112)
  t109 = (v8170 ^ v7781)
  t110 = concat(0x0, ((v8189 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v8210)
  t112 = (v7836 * v8211)
  t113 = (v8246 - v8229)
  t114 = (v8260 ^ v8256)
  t115 = (v8262 * v8256)
  t116 = (v8273 >> 0x3c)
  t117 = (v8282 >> 0x20)
  t118 = (v8284 >> (zext<64>(extract<7:0>(v8275)) & 0x3f))
  t119 = (v8291 ^ v8269)
  t120 = (v8323 * v8256)
  t121 = (v8336 ^ v8334)
  t122 = (v8340 * v8334)
  t123 = (v8351 >> 0x3c)
  t124 = (v8360 >> 0x20)
  t125 = (v8362 >> (zext<64>(extract<7:0>(v8353)) & 0x3f))
  t126 = (v8369 ^ v8347)
  t127 = (v8376 * v8334)
  t128 = (v8383 ^ v8330)
  t129 = (v8396 ^ v8394)
  t130 = (v8400 * v8394)
  t131 = (v8411 >> 0x3c)
  t132 = (v8420 >> 0x20)
  t133 = (v8422 >> (zext<64>(extract<7:0>(v8413)) & 0x3f))
  t134 = (v8436 ^ v8387)
  t135 = (v8429 ^ v8407)
  t136 = (v8458 * v8394)
  t137 = (v8465 ^ v8330)
  t138 = (v8478 ^ v8476)
  t139 = (v8480 * v8476)
  t140 = (v8491 >> 0x3c)
  t141 = (v8500 >> 0x20)
  t142 = (v8502 >> (zext<64>(extract<7:0>(v8493)) & 0x3f))
  t143 = (v8516 ^ v8469)
  t144 = (v8509 ^ v8487)
  t145 = (v8536 * v8476)
  t146 = (v8543 ^ v8330)
  t147 = (v8554 ^ v8547)
  t148 = (v8574 - v8315)
  t149 = (v8595 | v8445)
  t150 = (v8597 | v8556)
  t151 = concat(extract<63:8>(v8398), ((v8609 == 0) ? 0x1 : 0x0))
  t152 = concat(extract<63:8>(v8398), 0x0)
  t153 = (v8631 * v8000)
  t154 = (v8654 >> 0x23)
  t155 = (v8650 & v8665)
  t156 = (v8663 & v8665)
  t157 = zext<?>(v8689)
  t158 = zext<?>(v8708)
  t159 = (v8728 + v8000)
  t160 = (v8730 + v8719)
  t161 = (v8690 << 0x23)
  t162 = (v8746 | v8674)
  t163 = zext<?>(v8760)
  t164 = zext<?>(v8768)
  t165 = zext<?>(v8776)
  t166 = (v8738 >> 0x3f)
  t167 = zext<?>(v8791)
  t168 = concat(extract<63:8>(v8792), (extract<7:0>(v8784) & extract<7:0>(v8776)))
  t169 = (v8803 ^ v8801)
  t170 = (v8805 * v8801)
  t171 = (v8816 >> 0x3c)
  t172 = (v8825 >> 0x20)
  t173 = (v8827 >> (zext<64>(extract<7:0>(v8818)) & 0x3f))
  t174 = concat(extract<63:8>(v8792), ((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776)))
  t175 = (v8834 ^ v8812)
  t176 = (v8848 * v8801)
  t177 = (v8861 ^ v8859)
  t178 = (v8863 * v8859)
  t179 = (v8874 >> 0x3c)
  t180 = (v8883 >> 0x20)
  t181 = (v8885 >> (zext<64>(extract<7:0>(v8876)) & 0x3f))
  t182 = (v8892 ^ v8870)
  t183 = (v8899 * v8859)
  t184 = (v8855 ^ v8906)
  t185 = (v8917 ^ v8910)
  t186 = (v8928 ^ v8926)
  t187 = (v8930 * v8926)
  t188 = (v8941 >> 0x3c)
  t189 = (v8950 >> 0x20)
  t190 = (v8952 >> (zext<64>(extract<7:0>(v8943)) & 0x3f))
  t191 = (v8959 ^ v8937)
  t192 = (v8966 * v8926)
  t193 = (v8973 ^ v8906)
  t194 = (v8984 ^ v8977)
  t195 = (v8753 ^ v8993)
  t196 = (v8995 * v8993)
  t197 = (v9006 >> 0x3c)
  t198 = (v9015 >> 0x20)
  t199 = (v9017 >> (zext<64>(extract<7:0>(v9008)) & 0x3f))
  t200 = (v8986 | v8919)
  t201 = (v9024 ^ v9002)
  t202 = (v9038 * v8993)
  t203 = (v9045 ^ v8906)
  t204 = (v9056 ^ v9049)
  t205 = (v9058 | v9031)
  t206 = concat(extract<63:8>(v8906), ((v9070 == 0) ? 0x1 : 0x0))
  t207 = concat(extract<63:8>(v8792), ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776))))
  t208 = concat(extract<63:8>(v8906), (((v9070 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776)))))
  t209 = concat(extract<63:8>(v8784), (extract<7:0>(v8784) & (((v9070 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776))))))
  t210 = concat(extract<63:8>(v8784), ((extract<7:0>(v8784) & (((v9070 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776))))) ^ (((v9070 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776))))))
  t211 = zext<?>(v9287)
  t212 = (v9364 - v9349)
  t213 = -(v9349)
  t214 = (v9585 - v8315)
  t215 = (v9611 + v9603)
  t216 = (v9646 + v9638)
  t217 = (v10023 - v8315)
  t218 = (v10072 + v10064)
  t219 = (v8315 + v7974)
  t220 = (v10114 + v10106)
  t221 = (v10175 * v10177)
  t222 = (v10200 * v10193)
  t223 = (v10179 - v10208)
  t224 = (v10183 - v10230)
  t225 = -(v10208)
  t226 = (v10456 * v10458)
  t227 = (v10458 - v10449)
  t228 = (v10464 + v10472)
  t229 = (v10474 * v10206)
  t230 = (v10449 + v10476)
  t231 = (v10460 - v10493)
  t232 = (v10501 + v10472)
  t233 = (v10464 - v10523)
  t234 = (v10539 - v10493)
  t235 = (v10549 + v10472)
  t236 = (v10573 + v10472)
  t237 = (v10667 + v10659)
  t238 = zext<?>(v10715)
  t239 = zext<?>(v10718)
  t240 = zext<?>(v10726)
  t241 = zext<?>(v10729)
  t242 = (v10737 >> 0x1e)
  t243 = zext<?>(v10746)
  t244 = zext<?>(v10749)
  t245 = zext<?>(v10765)
  t246 = (v10766 << 0x1e)
  t247 = (v10730 | v10776)
  t248 = zext<?>(v10790)
  t249 = (v10798 >> 0x3c)
  t250 = concat(extract<63:8>(v10800), (extract<7:0>(v10800) + zext<?>(v10809)))
  t251 = zext<?>(v10824)
  t252 = (v10825 << 0x3c)
  t253 = (v10783 & v10834)
  t254 = (v10836 | v10827)
  t255 = (v10713 - v10843)
  t256 = (v10901 * v10850)
  t257 = (v10908 + v10843)
  t258 = (v11162 * v8211)
  t259 = (v11178 * v11176)
  t260 = (v11180 - v11168)
  t261 = (v11184 + v11176)
  t262 = (v11150 * v11204)
  t263 = (v11206 - v11168)
  t264 = (v11218 + v11204)
  t265 = (v11247 & v11271)
  t266 = (v11236 >> 0x29)
  t267 = zext<?>(v11307)
  t268 = zext<?>(v11323)
  t269 = zext<?>(v11347)
  t270 = (v11348 << 0x29)
  t271 = -(v11168)
  t272 = (v11363 + v11356)
  t273 = (v11154 - v11379)
  t274 = (v11714 * v11666)
  t275 = (v11725 - v11721)
  t276 = (v11741 + v11733)
  t277 = (v11666 - v11721)
  t278 = (v11721 + v11645)
  t279 = (v11787 + v11779)
  t280 = -(v11818)
  t281 = (v11985 | v8518)
  t282 = (v11987 | v8438)
  t283 = concat(extract<63:8>(v12051), ((v12008 == 1) ? 0x1 : 0x0))
  t284 = concat(extract<63:8>(v12051), (((v12008 == 1) ? 0x1 : 0x0) | 0x1))
  t285 = concat(extract<63:8>(v12119), ~(v9286))
  t286 = concat(extract<63:8>(v12119), (~(v9286) | (((v12008 == 1) ? 0x1 : 0x0) | 0x1)))
  t287 = concat(extract<63:8>(v12119), ((~(v9286) | (((v12008 == 1) ? 0x1 : 0x0) | 0x1)) & 0x81))
  t288 = zext<?>(v12138)
  t289 = zext<?>(v12141)
  t290 = (v12163 * v12156)
  t291 = (v12169 + v12165)
  t292 = (v12171 * v8054)
  t293 = (v12194 * v12196)
  t294 = (v12212 * v12204)
  t295 = (v12218 - v12214)
  t296 = (v12204 - v12238)
  t297 = -(v12238)
  t298 = (v12477 * v12479)
  t299 = (v12485 * v12479)
  t300 = (v12491 + v12487)
  t301 = (v12513 + v12505)
  t302 = (v12535 + v12527)
  t303 = (v12557 + v12549)
  t304 = (v12579 + v12571)
  t305 = (v12601 + v12593)
  t306 = (v12481 + v6946)
  t307 = (v12671 + v12663)
  t308 = (v12673 + v12012)
  t309 = (v12855 * v12853)
  t310 = (v12861 >> 0x20)
  t311 = (v12870 >> 0x3c)
  t312 = (v12863 >> (zext<64>(extract<7:0>(v12872)) & 0x3f))
  t313 = (v12879 ^ v12857)
  t314 = (v12888 * v12853)
  t315 = (v12895 ^ v12849)
  t316 = (v12851 << 0x30)
  t317 = (v12906 | v12745)
  t318 = (v12920 * v12899)
  t319 = -(v12922)
  t320 = (v12938 * v12899)
  t321 = (v12944 ^ v12849)
  t322 = (v12946 ^ v12940)
  t323 = (v12960 * v12899)
  t324 = (v12966 - v12962)
  t325 = (v13032 * v13030)
  t326 = (v13038 >> 0x20)
  t327 = (v13047 >> 0x3c)
  t328 = (v13040 >> (zext<64>(extract<7:0>(v13049)) & 0x3f))
  t329 = (v13056 ^ v13034)
  t330 = (v13063 * v13030)
  t331 = (v13070 ^ v13028)
  t332 = (v13081 * v13074)
  t333 = (v13087 ^ v13083)
  t334 = (v13096 * v13074)
  t335 = (v13102 ^ v13098)
  t336 = (v13111 * v13074)
  t337 = (v13117 ^ v13113)
  t338 = (v13136 * v13026)
  t339 = extract<127:64>((zext<?>(v13136) * zext<?>(v13026)))
  t340 = extract<63:0>(bvudiv(concat(v13139, v13138), 0x0))
  t341 = extract<63:0>(bvurem(concat(v13139, v13138), 0x0))
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2050)
  t350 = extract<55:48>(v2050)
  t351 = extract<47:40>(v2050)
  t352 = extract<39:32>(v2050)
  t353 = extract<31:24>(v2050)
  t354 = extract<23:16>(v2050)
  t355 = extract<15:8>(v2050)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2403)
  t406 = extract<55:48>(v2403)
  t407 = extract<47:40>(v2403)
  t408 = extract<39:32>(v2403)
  t409 = extract<31:24>(v2403)
  t410 = extract<23:16>(v2403)
  t411 = extract<15:8>(v2403)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v3230)
  t427 = extract<55:48>(v3230)
  t428 = extract<47:40>(v3230)
  t429 = extract<39:32>(v3230)
  t430 = extract<31:24>(v3230)
  t431 = extract<23:16>(v3230)
  t432 = extract<15:8>(v3230)
  t433 = extract<63:56>(v3243)
  t434 = extract<55:48>(v3243)
  t435 = extract<47:40>(v3243)
  t436 = extract<39:32>(v3243)
  t437 = extract<31:24>(v3243)
  t438 = extract<23:16>(v3243)
  t439 = extract<15:8>(v3243)
  t440 = extract<63:56>(v3256)
  t441 = extract<55:48>(v3256)
  t442 = extract<47:40>(v3256)
  t443 = extract<39:32>(v3256)
  t444 = extract<31:24>(v3256)
  t445 = extract<23:16>(v3256)
  t446 = extract<15:8>(v3256)
  t447 = extract<63:56>(v3269)
  t448 = extract<55:48>(v3269)
  t449 = extract<47:40>(v3269)
  t450 = extract<39:32>(v3269)
  t451 = extract<31:24>(v3269)
  t452 = extract<23:16>(v3269)
  t453 = extract<15:8>(v3269)
  t454 = extract<63:56>(v3336)
  t455 = extract<55:48>(v3336)
  t456 = extract<47:40>(v3336)
  t457 = extract<39:32>(v3336)
  t458 = extract<31:24>(v3336)
  t459 = extract<23:16>(v3336)
  t460 = extract<15:8>(v3336)
  t461 = (v5934 - v5941)
  t462 = extract<63:56>(v6147)
  t463 = extract<55:48>(v6147)
  t464 = extract<47:40>(v6147)
  t465 = extract<39:32>(v6147)
  t466 = extract<31:24>(v6147)
  t467 = extract<23:16>(v6147)
  t468 = extract<15:8>(v6147)
  t469 = extract<63:56>(v6277)
  t470 = extract<55:48>(v6277)
  t471 = extract<47:40>(v6277)
  t472 = extract<39:32>(v6277)
  t473 = extract<31:24>(v6277)
  t474 = extract<23:16>(v6277)
  t475 = extract<15:8>(v6277)
  t476 = extract<63:56>(v6590)
  t477 = extract<55:48>(v6590)
  t478 = extract<47:40>(v6590)
  t479 = extract<39:32>(v6590)
  t480 = extract<31:24>(v6590)
  t481 = extract<23:16>(v6590)
  t482 = extract<15:8>(v6590)
  t483 = extract<63:56>(v6663)
  t484 = extract<55:48>(v6663)
  t485 = extract<47:40>(v6663)
  t486 = extract<39:32>(v6663)
  t487 = extract<31:24>(v6663)
  t488 = extract<23:16>(v6663)
  t489 = extract<15:8>(v6663)
  t490 = extract<63:56>(v6682)
  t491 = extract<55:48>(v6682)
  t492 = extract<47:40>(v6682)
  t493 = extract<39:32>(v6682)
  t494 = extract<31:24>(v6682)
  t495 = extract<23:16>(v6682)
  t496 = extract<15:8>(v6682)
  t497 = extract<63:56>(v6701)
  t498 = extract<55:48>(v6701)
  t499 = extract<47:40>(v6701)
  t500 = extract<39:32>(v6701)
  t501 = extract<31:24>(v6701)
  t502 = extract<23:16>(v6701)
  t503 = extract<15:8>(v6701)
  t504 = extract<63:56>(v6841)
  t505 = extract<55:48>(v6841)
  t506 = extract<47:40>(v6841)
  t507 = extract<39:32>(v6841)
  t508 = extract<31:24>(v6841)
  t509 = extract<23:16>(v6841)
  t510 = extract<15:8>(v6841)
  t511 = extract<63:56>(v7570)
  t512 = extract<55:48>(v7570)
  t513 = extract<47:40>(v7570)
  t514 = extract<39:32>(v7570)
  t515 = extract<31:24>(v7570)
  t516 = extract<23:16>(v7570)
  t517 = extract<15:8>(v7570)
  t518 = (v7596 - v7587)
  t519 = (extract<31:0>(v7603) + zext<?>(v7612))
  t520 = extract<63:56>(v7706)
  t521 = extract<55:48>(v7706)
  t522 = extract<47:40>(v7706)
  t523 = extract<39:32>(v7706)
  t524 = extract<31:24>(v7706)
  t525 = extract<23:16>(v7706)
  t526 = extract<15:8>(v7706)
  t527 = extract<63:56>(v7796)
  t528 = extract<55:48>(v7796)
  t529 = extract<47:40>(v7796)
  t530 = extract<39:32>(v7796)
  t531 = extract<31:24>(v7796)
  t532 = extract<23:16>(v7796)
  t533 = extract<15:8>(v7796)
  t534 = extract<63:56>(v7987)
  t535 = extract<55:48>(v7987)
  t536 = extract<47:40>(v7987)
  t537 = extract<39:32>(v7987)
  t538 = extract<31:24>(v7987)
  t539 = extract<23:16>(v7987)
  t540 = extract<15:8>(v7987)
  t541 = extract<63:56>(v8015)
  t542 = extract<55:48>(v8015)
  t543 = extract<47:40>(v8015)
  t544 = extract<39:32>(v8015)
  t545 = extract<31:24>(v8015)
  t546 = extract<23:16>(v8015)
  t547 = extract<15:8>(v8015)
  t548 = extract<63:56>(v8028)
  t549 = extract<55:48>(v8028)
  t550 = extract<47:40>(v8028)
  t551 = extract<39:32>(v8028)
  t552 = extract<31:24>(v8028)
  t553 = extract<23:16>(v8028)
  t554 = extract<15:8>(v8028)
  t555 = extract<63:56>(v8054)
  t556 = extract<55:48>(v8054)
  t557 = extract<47:40>(v8054)
  t558 = extract<39:32>(v8054)
  t559 = extract<31:24>(v8054)
  t560 = extract<23:16>(v8054)
  t561 = extract<15:8>(v8054)
  t562 = extract<63:56>(v8067)
  t563 = extract<55:48>(v8067)
  t564 = extract<47:40>(v8067)
  t565 = extract<39:32>(v8067)
  t566 = extract<31:24>(v8067)
  t567 = extract<23:16>(v8067)
  t568 = extract<15:8>(v8067)
  t569 = (v8174 - v8181)
  t570 = (extract<31:0>(v8208) & extract<31:0>(v8110))
  t571 = extract<63:56>(v8211)
  t572 = extract<55:48>(v8211)
  t573 = extract<47:40>(v8211)
  t574 = extract<39:32>(v8211)
  t575 = extract<31:24>(v8210)
  t576 = extract<23:16>(v8210)
  t577 = extract<15:8>(v8210)
  t578 = extract<63:56>(v8438)
  t579 = extract<55:48>(v8438)
  t580 = extract<47:40>(v8438)
  t581 = extract<39:32>(v8438)
  t582 = extract<31:24>(v8438)
  t583 = extract<23:16>(v8438)
  t584 = extract<15:8>(v8438)
  t585 = extract<63:56>(v8518)
  t586 = extract<55:48>(v8518)
  t587 = extract<47:40>(v8518)
  t588 = extract<39:32>(v8518)
  t589 = extract<31:24>(v8518)
  t590 = extract<23:16>(v8518)
  t591 = extract<15:8>(v8518)
  t592 = extract<63:56>(v8556)
  t593 = extract<55:48>(v8556)
  t594 = extract<47:40>(v8556)
  t595 = extract<39:32>(v8556)
  t596 = extract<31:24>(v8556)
  t597 = extract<23:16>(v8556)
  t598 = extract<15:8>(v8556)
  t599 = extract<63:56>(v8576)
  t600 = extract<55:48>(v8576)
  t601 = extract<47:40>(v8576)
  t602 = extract<39:32>(v8576)
  t603 = extract<31:24>(v8576)
  t604 = extract<23:16>(v8576)
  t605 = extract<15:8>(v8576)
  t606 = extract<63:56>(v8000)
  t607 = extract<55:48>(v8000)
  t608 = extract<47:40>(v8000)
  t609 = extract<39:32>(v8000)
  t610 = extract<31:24>(v8000)
  t611 = extract<23:16>(v8000)
  t612 = extract<15:8>(v8000)
  t613 = (v8674 - v8667)
  t614 = (extract<31:0>(v8656) + zext<?>(v8683))
  t615 = (v8674 - 0x1)
  t616 = (v8689 - (0xffffffff + zext<?>(v8700)))
  t617 = (v8708 - 0x1)
  t618 = (v8760 >> 0x1c)
  t619 = (v8768 & 0x1)
  t620 = extract<31:0>(v8784)
  t621 = ((extract<7:0>(v8784) & (((v9070 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776))))) ^ (((v9070 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v8784) & extract<7:0>(v8776)) ^ extract<7:0>(v8776)))))
  t622 = zext<?>(v9286)
  t623 = extract<31:24>(v9287)
  t624 = extract<23:16>(v9287)
  t625 = extract<15:8>(v9287)
  t626 = extract<63:56>(v10156)
  t627 = extract<55:48>(v10156)
  t628 = extract<47:40>(v10156)
  t629 = extract<39:32>(v10156)
  t630 = extract<31:24>(v10156)
  t631 = extract<23:16>(v10156)
  t632 = extract<15:8>(v10156)
  t633 = extract<63:56>(v10428)
  t634 = extract<55:48>(v10428)
  t635 = extract<47:40>(v10428)
  t636 = extract<39:32>(v10428)
  t637 = extract<31:24>(v10428)
  t638 = extract<23:16>(v10428)
  t639 = extract<15:8>(v10428)
  t640 = extract<63:56>(v10206)
  t641 = extract<55:48>(v10206)
  t642 = extract<47:40>(v10206)
  t643 = extract<39:32>(v10206)
  t644 = extract<63:56>(v10692)
  t645 = extract<55:48>(v10692)
  t646 = extract<47:40>(v10692)
  t647 = extract<39:32>(v10692)
  t648 = extract<31:24>(v10692)
  t649 = extract<23:16>(v10692)
  t650 = extract<15:8>(v10692)
  t651 = extract<31:0>(v10713)
  t652 = (v10715 & 0x3fffffff)
  t653 = extract<31:0>((0x18 + v10713))
  t654 = (v10726 & 0x3fffffff)
  t655 = extract<31:0>(v10739)
  t656 = (v10746 & 0x3fffffff)
  t657 = (v10729 - v10718)
  t658 = (extract<31:0>(v10739) + zext<?>(v10759))
  t659 = (v10765 & 0x3fffffff)
  t660 = (v10790 - v10749)
  t661 = (extract<7:0>(v10800) + zext<?>(v10809))
  t662 = zext<?>(v10823)
  t663 = extract<63:56>(v10912)
  t664 = extract<55:48>(v10912)
  t665 = extract<47:40>(v10912)
  t666 = extract<39:32>(v10912)
  t667 = extract<31:24>(v10912)
  t668 = extract<23:16>(v10912)
  t669 = extract<15:8>(v10912)
  t670 = extract<31:0>(v11298)
  t671 = (extract<31:0>(v11298) + zext<?>(v11317))
  t672 = (v11323 - (v11307 + zext<?>(v11341)))
  t673 = extract<63:56>(v12012)
  t674 = extract<55:48>(v12012)
  t675 = extract<47:40>(v12012)
  t676 = extract<39:32>(v12012)
  t677 = extract<31:24>(v12012)
  t678 = extract<23:16>(v12012)
  t679 = extract<15:8>(v12012)
  t680 = extract<63:56>(v12025)
  t681 = extract<55:48>(v12025)
  t682 = extract<47:40>(v12025)
  t683 = extract<39:32>(v12025)
  t684 = extract<31:24>(v12025)
  t685 = extract<23:16>(v12025)
  t686 = extract<15:8>(v12025)
  t687 = extract<63:56>(v12038)
  t688 = extract<55:48>(v12038)
  t689 = extract<47:40>(v12038)
  t690 = extract<39:32>(v12038)
  t691 = extract<31:24>(v12038)
  t692 = extract<23:16>(v12038)
  t693 = extract<15:8>(v12038)
  t694 = extract<63:56>(v12051)
  t695 = extract<55:48>(v12051)
  t696 = extract<47:40>(v12051)
  t697 = extract<39:32>(v12051)
  t698 = extract<31:24>(v12051)
  t699 = extract<23:16>(v12051)
  t700 = extract<15:8>(v12051)
  t701 = extract<63:56>(v11633)
  t702 = extract<55:48>(v11633)
  t703 = extract<47:40>(v11633)
  t704 = extract<39:32>(v11633)
  t705 = extract<31:24>(v11633)
  t706 = extract<23:16>(v11633)
  t707 = extract<15:8>(v11633)
  t708 = extract<63:56>(v11801)
  t709 = extract<55:48>(v11801)
  t710 = extract<47:40>(v11801)
  t711 = extract<39:32>(v11801)
  t712 = extract<31:24>(v11801)
  t713 = extract<23:16>(v11801)
  t714 = extract<15:8>(v11801)
  t715 = extract<63:56>(v11936)
  t716 = extract<55:48>(v11936)
  t717 = extract<47:40>(v11936)
  t718 = extract<39:32>(v11936)
  t719 = extract<31:24>(v11936)
  t720 = extract<23:16>(v11936)
  t721 = extract<15:8>(v11936)
  t722 = ((~(v9286) | (((v12008 == 1) ? 0x1 : 0x0) | 0x1)) & 0x81)
  t723 = zext<?>(v12137)
  t724 = (v12138 & 0x1)
  t725 = extract<63:56>(v12179)
  t726 = extract<55:48>(v12179)
  t727 = extract<47:40>(v12179)
  t728 = extract<39:32>(v12179)
  t729 = extract<31:24>(v12179)
  t730 = extract<23:16>(v12179)
  t731 = extract<15:8>(v12179)
  t732 = extract<63:56>(v12358)
  t733 = extract<55:48>(v12358)
  t734 = extract<47:40>(v12358)
  t735 = extract<39:32>(v12358)
  t736 = extract<31:24>(v12358)
  t737 = extract<23:16>(v12358)
  t738 = extract<15:8>(v12358)
  t739 = extract<63:56>(v12727)
  t740 = extract<55:48>(v12727)
  t741 = extract<47:40>(v12727)
  t742 = extract<39:32>(v12727)
  t743 = extract<31:24>(v12727)
  t744 = extract<23:16>(v12727)
  t745 = extract<15:8>(v12727)
  t746 = extract<63:56>(v12735)
  t747 = extract<55:48>(v12735)
  t748 = extract<47:40>(v12735)
  t749 = extract<39:32>(v12735)
  t750 = extract<31:24>(v12735)
  t751 = extract<23:16>(v12735)
  t752 = extract<15:8>(v12735)
  t753 = extract<63:56>(v12767)
  t754 = extract<55:48>(v12767)
  t755 = extract<47:40>(v12767)
  t756 = extract<39:32>(v12767)
  t757 = extract<31:24>(v12767)
  t758 = extract<23:16>(v12767)
  t759 = extract<15:8>(v12767)
  t760 = extract<63:56>(v12765)
  t761 = extract<55:48>(v12765)
  t762 = extract<47:40>(v12765)
  t763 = extract<39:32>(v12765)
  t764 = extract<31:24>(v12765)
  t765 = extract<23:16>(v12765)
  t766 = extract<15:8>(v12765)
  t767 = extract<63:56>(v12849)
  t768 = extract<55:48>(v12849)
  t769 = extract<47:40>(v12849)
  t770 = extract<39:32>(v12849)
  t771 = extract<31:24>(v12849)
  t772 = extract<23:16>(v12849)
  t773 = extract<15:8>(v12849)
  t774 = extract<63:56>(v12886)
  t775 = extract<55:48>(v12886)
  t776 = extract<47:40>(v12886)
  t777 = extract<39:32>(v12886)
  t778 = extract<31:24>(v12886)
  t779 = extract<23:16>(v12886)
  t780 = extract<15:8>(v12886)
  t781 = extract<63:56>(v12899)
  t782 = extract<55:48>(v12899)
  t783 = extract<47:40>(v12899)
  t784 = extract<39:32>(v12899)
  t785 = extract<31:24>(v12899)
  t786 = extract<23:16>(v12899)
  t787 = extract<15:8>(v12899)
  t788 = (v13104 & v13089)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401fe099: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142980b5c: mov rbp, rsp
    rbp = v2770;

    // 0x142980b66: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142980b6e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142980b88: mov r8, rdx
    r8 = v2813;

    // 0x142980b8b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142980bc4: mov rdi, r15
    rdi = v2817;

    // 0x142980bc7: xor rdi, rsi
    rdi = v2856;

    // 0x142980bce: mov rcx, rdi
    rcx = v2867;

    // 0x142980bd5: mov r9, rdi
    r9 = v2867;

    // 0x142980be3: mov r11, r8
    r11 = v2815;

    // 0x142980bfb: mov rdi, r15
    rdi = v2817;

    // 0x142980bfe: xor rdi, rsi
    rdi = v2924;

    // 0x142980c05: mov rcx, rdi
    rcx = v2935;

    // 0x142980c0c: mov r8, rdi
    r8 = v2935;

    // 0x142980c20: mov r14, r9
    r14 = v2920;

    // 0x142980c3a: mov r8, r15
    r8 = v2817;

    // 0x142980c3d: xor r8, rsi
    r8 = v2993;

    // 0x142980c44: mov rcx, r8
    rcx = v3004;

    // 0x142980c4b: mov r9, r8
    r9 = v3004;

    // 0x142980c83: mov r8, r15
    r8 = v2817;

    // 0x142980c86: xor r8, rdi
    r8 = v3087;

    // 0x142980c8d: mov rcx, r8
    rcx = v3098;

    // 0x142980c94: mov r9, r8
    r9 = v3098;

    // 0x142980ca9: mov rcx, r9
    rcx = v3134;

    // 0x142980cbc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142980cce: mov rsi, rcx
    rsi = v3185;

    // 0x142980ce3: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142980cf2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142980cfe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142980d0a: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142980d16: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142980d22: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142980d53: add rsi, rcx
    rsi = t1;

    // 0x142980d7d: mov rsi, rdx
    rsi = v3386;

    // 0x142980dbc: add rbx, rdx
    rbx = v2828;

    // 0x142980dc3: sub rcx, rdx
    rcx = v3448;

    // 0x142980dd3: mov rcx, rax
    rcx = v3489;

    // 0x142980ddb: mov rsi, r15
    rsi = v2817;

    // 0x142980de1: mov rdx, rsi
    rdx = v3501;

    // 0x142980de4: mov r9, rsi
    r9 = v3501;

    // 0x142980e01: mov r8, r11
    r8 = v3554;

    // 0x142980e13: add r8, rax
    r8 = v3567;

    // 0x142980e24: mov rcx, r12
    rcx = v3601;

    // 0x142980e2b: add rcx, r8
    rcx = v3582;

    // 0x142980e74: mov rdi, rax
    rdi = v3631;

    // 0x142980f68: mov r13, qword ptr [rbp - 0x30]
    r13 = v3501;

    // 0x142980f6c: mov r14, r13
    r14 = v4132;

    // 0x142980f72: mov r12, r13
    r12 = v4132;

    // 0x142980f83: mov rcx, rdx
    rcx = v4159;

    // 0x142980f91: mov rax, r15
    rax = v4172;

    // 0x142980f9f: add rax, r8
    rax = v4185;

    // 0x142980fa2: mov rsi, rax
    rsi = v4189;

    // 0x142980fa5: add rax, rcx
    rax = v4165;

    // 0x142980ffe: mov r14, r13
    r14 = v4132;

    // 0x142981012: mov rdx, r9
    rdx = v4214;

    // 0x1429810a3: mov r8, rdx
    r8 = v4639;

    // 0x1429810b7: mov r11, r13
    r11 = v4132;

    // 0x1429810ba: mov rdx, r13
    rdx = v4132;

    // 0x1429810bd: xor rdx, rax
    rdx = v4659;

    // 0x1429810c4: mov rcx, rdx
    rcx = v4672;

    // 0x1429810cb: mov rsi, rdx
    rsi = v4672;

    // 0x1429810e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v4112;

    // 0x1429810f7: add r8, r13
    r8 = v4730;

    // 0x142981118: mov r12, qword ptr [rbp - 0x90]
    r12 = v2794;

    // 0x142981130: mov r9, r11
    r9 = v4661;

    // 0x142981133: xor r9, rsi
    r9 = v4798;

    // 0x14298113a: mov rcx, r9
    rcx = v4809;

    // 0x142981141: mov rdx, r9
    rdx = v4809;

    // 0x14298115c: mov r10, r11
    r10 = v4661;

    // 0x14298115f: mov r13, r11
    r13 = v4661;

    // 0x142981162: xor r10, rsi
    r10 = v4849;

    // 0x142981169: mov rcx, r10
    rcx = v4862;

    // 0x142981170: mov r9, r10
    r9 = v4862;

    // 0x14298119b: mov r10, r11
    r10 = v4661;

    // 0x14298119e: xor r10, rdx
    r10 = v4918;

    // 0x1429811a5: mov rcx, r10
    rcx = v4929;

    // 0x1429811ac: mov r11, r10
    r11 = v4929;

    // 0x1429811e3: sub rbx, rax
    rbx = v5005;

    // 0x1429811e6: imul rbx, rdx
    rbx = v5007;

    // 0x1429811fa: mov r10, r13
    r10 = v4853;

    // 0x1429811fd: xor r10, rsi
    r10 = v5028;

    // 0x142981204: mov rcx, r10
    rcx = v5039;

    // 0x14298120b: mov r11, r10
    r11 = v5039;

    // 0x142981215: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3460;

    // 0x142981219: mov r15, qword ptr [rbp - 0x38]
    r15 = v3539;

    // 0x142981249: mov r8, rdx
    r8 = v5124;

    // 0x14298125a: mov rsi, r13
    rsi = v4853;

    // 0x14298125d: xor rsi, rdx
    rsi = v5144;

    // 0x142981264: mov rcx, rsi
    rcx = v5155;

    // 0x14298126b: mov rdi, rsi
    rdi = v5155;

    // 0x14298127f: add rbx, rax
    rbx = v5015;

    // 0x1429812a0: mov rsi, r13
    rsi = v4853;

    // 0x1429812a3: xor rsi, rax
    rsi = v5232;

    // 0x1429812aa: mov rcx, rsi
    rcx = v5243;

    // 0x1429812b1: mov rdx, rsi
    rdx = v5243;

    // 0x1429812b8: shr rdx, cl
    rdx = v5258;

    // 0x1429812bb: add r11, rbx
    r11 = v5202;

    // 0x1429812cf: mov rdi, r13
    rdi = v4853;

    // 0x1429812d2: xor rdi, rsi
    rdi = v5291;

    // 0x1429812d9: mov rcx, rdi
    rcx = v5302;

    // 0x1429812e0: mov rax, rdi
    rax = v5302;

    // 0x14298130b: mov rdi, r13
    rdi = v4853;

    // 0x14298130e: xor rdi, rdx
    rdi = v5358;

    // 0x142981315: mov rcx, rdi
    rcx = v5369;

    // 0x14298131c: mov r8, rdi
    r8 = v5369;

    // 0x142981340: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3386;

    // 0x142981368: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3134;

    // 0x142981382: mov r8, rdi
    r8 = v5505;

    // 0x14298138f: mov rdi, r13
    rdi = v4853;

    // 0x142981392: xor rdi, rsi
    rdi = v5509;

    // 0x142981399: mov rcx, rdi
    rcx = v5520;

    // 0x1429813a0: mov r9, rdi
    r9 = v5520;

    // 0x1429813b0: mov r13, r8
    r13 = v5551;

    // 0x1429813c1: mov rdx, r9
    rdx = v5582;

    // 0x1429813c7: sub rdx, r14
    rdx = v5591;

    // 0x1429813db: mov r15, qword ptr [rbp - 0x20]
    r15 = v3269;

    // 0x1429813df: mov rdi, r15
    rdi = v5620;

    // 0x1429813e2: xor rdi, rsi
    rdi = t2;

    // 0x1429813e5: imul rdi, rsi
    rdi = t3;

    // 0x1429813e9: mov rcx, rdi
    rcx = v5631;

    // 0x1429813ec: shr rcx, 0x3c
    rcx = t4;

    // 0x1429813f0: mov r8, rdi
    r8 = v5631;

    // 0x1429813f3: shr r8, 0x20
    r8 = t5;

    // 0x1429813f7: shr r8, cl
    r8 = t6;

    // 0x142981407: xor r8, rdi
    r8 = t7;

    // 0x14298140a: imul r8, rsi
    r8 = t8;

    // 0x142981418: mov rsi, r15
    rsi = v5620;

    // 0x14298141b: xor rsi, rdx
    rsi = t9;

    // 0x14298141e: imul rsi, rdx
    rsi = t10;

    // 0x142981422: mov rcx, rsi
    rcx = v5692;

    // 0x142981425: shr rcx, 0x3c
    rcx = t11;

    // 0x142981429: mov rdi, rsi
    rdi = v5692;

    // 0x14298142c: shr rdi, 0x20
    rdi = t12;

    // 0x142981430: shr rdi, cl
    rdi = t13;

    // 0x142981433: xor rdi, rsi
    rdi = t14;

    // 0x142981436: imul rdi, rdx
    rdi = t15;

    // 0x14298143a: xor rdi, r8
    rdi = t16;

    // 0x142981447: xor rbx, rdi
    rbx = t17;

    // 0x142981454: mov rsi, r15
    rsi = v5620;

    // 0x142981457: xor rsi, rdx
    rsi = t18;

    // 0x14298145a: imul rsi, rdx
    rsi = t19;

    // 0x14298145e: mov rcx, rsi
    rcx = v5759;

    // 0x142981461: shr rcx, 0x3c
    rcx = t20;

    // 0x142981465: mov rdi, rsi
    rdi = v5759;

    // 0x142981468: shr rdi, 0x20
    rdi = t21;

    // 0x14298146c: shr rdi, cl
    rdi = t22;

    // 0x14298146f: xor rdi, rsi
    rdi = t23;

    // 0x142981472: imul rdi, rdx
    rdi = t24;

    // 0x142981476: xor rdi, r8
    rdi = t25;

    // 0x142981483: xor rcx, rdi
    rcx = t26;

    // 0x14298148d: mov r13, qword ptr [rbp - 8]
    r13 = v2815;

    // 0x1429814a0: add rdx, r11
    rdx = v5272;

    // 0x1429814b4: or rcx, rbx
    rcx = t27;

    // 0x1429814b7: sete bl
    rbx = t28;

    // 0x1429814c4: mov rax, r15
    rax = v5620;

    // 0x1429814c7: xor rax, r14
    rax = t29;

    // 0x1429814ca: imul rax, r14
    rax = t30;

    // 0x1429814ce: mov rcx, rax
    rcx = v5887;

    // 0x1429814d1: shr rcx, 0x3c
    rcx = t31;

    // 0x1429814d5: mov r12, rax
    r12 = v5887;

    // 0x1429814d8: shr r12, 0x20
    r12 = t32;

    // 0x1429814dc: shr r12, cl
    r12 = t33;

    // 0x1429814df: and bl, r13b
    rbx = t34;

    // 0x1429814e2: xor r12, rax
    r12 = t35;

    // 0x1429814e5: imul r12, r14
    r12 = t36;

    // 0x1429814e9: xor r12, r8
    r12 = t37;

    // 0x1429814fc: sete r13b
    r13 = t38;

    // 0x14298150a: xor r15, rax
    r15 = t39;

    // 0x14298150d: imul r15, rax
    r15 = t40;

    // 0x142981511: mov rcx, r15
    rcx = v5969;

    // 0x142981514: shr rcx, 0x3c
    rcx = t41;

    // 0x142981518: mov r14, r15
    r14 = v5969;

    // 0x14298151b: shr r14, 0x20
    r14 = t42;

    // 0x14298151f: shr r14, cl
    r14 = t43;

    // 0x142981528: xor r14, r15
    r14 = t44;

    // 0x14298152b: imul r14, rax
    r14 = t45;

    // 0x14298152f: xor r14, r8
    r14 = t46;

    // 0x142981532: mov rax, r14
    rax = v6018;

    // 0x142981535: sub rax, r11
    rax = t47;

    // 0x142981538: sub rax, qword ptr [rbp - 0x88]
    rax = v6027;

    // 0x14298153f: sub rax, r10
    rax = v6035;

    // 0x142981542: sub rax, rsi
    rax = v6043;

    // 0x14298154f: add r8, rax
    r8 = t48;

    // 0x142981556: add rdx, rsi
    rdx = v6069;

    // 0x14298156a: add rax, r8
    rax = v6087;

    // 0x14298157f: mov r15, qword ptr [rbp - 0x48]
    r15 = v5551;

    // 0x142981583: or rax, r15
    rax = v6129;

    // 0x142981586: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3336;

    // 0x14298158a: imul rcx, rax
    rcx = v6145;

    // 0x142981592: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3501;

    // 0x142981596: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4112;

    // 0x14298159d: imul rcx, rax
    rcx = v6166;

    // 0x1429815a1: mov r12, rcx
    r12 = v6174;

    // 0x1429815c7: mov rax, qword ptr [rbp - 0x60]
    rax = v3185;

    // 0x1429815d9: sub r8, rsi
    r8 = v6202;

    // 0x1429815dc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4987;

    // 0x1429815e3: imul r8, rcx
    r8 = v6204;

    // 0x1429815e7: add r8, rsi
    r8 = v6214;

    // 0x142981602: sub r14, r8
    r14 = t49;

    // 0x142981605: sub r14, rsi
    r14 = v6259;

    // 0x142981612: add rsi, r14
    rsi = t50;

    // 0x142981631: add r9, rdi
    r9 = v6302;

    // 0x142981634: imul r9, rcx
    r9 = v6304;

    // 0x14298164d: sub rdi, rsi
    rdi = v6316;

    // 0x142981662: sub rdi, r11
    rdi = v6338;

    // 0x142981676: sub rdi, rbx
    rdi = v6360;

    // 0x142981686: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5830;

    // 0x14298168e: sub rdi, r14
    rdi = v6382;

    // 0x14298169e: mov rax, qword ptr [rbp - 0x18]
    rax = v4732;

    // 0x1429816b7: sub r10, rax
    r10 = v6468;

    // 0x1429816c8: imul rdi, qword ptr [rbp - 0x78]
    rdi = t51;

    // 0x1429816db: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3243;

    // 0x1429816df: imul r12, rcx
    r12 = t52;

    // 0x1429816f1: imul rdx, qword ptr [rbp - 0x70]
    rdx = t53;

    // 0x1429816fa: mov rax, qword ptr [rbp - 8]
    rax = v6277;

    // 0x14298170a: or r13, qword ptr [rbp - 0x28]
    r13 = v5830;

    // 0x14298170e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3317;

    // 0x142981715: add rax, rcx
    rax = t54;

    // 0x142981718: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6147;

    // 0x14298171c: sub rax, rcx
    rax = t55;

    // 0x142981723: add rcx, qword ptr [rbp - 0xc0]
    rcx = t56;

    // 0x142981734: add r13, rcx
    r13 = t57;

    // 0x142981737: add r13, rax
    r13 = v6582;

    // 0x14298173a: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x142981741: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6099;

    // 0x14298174c: mov r13, qword ptr [rbp - 0x10]
    r13 = v4112;

    // 0x142981750: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6178;

    // 0x142981757: add r13, qword ptr [rbp - 0x18]
    r13 = v6445;

    // 0x14298175b: add r10, r13
    r10 = v6636;

    // 0x142981765: add rdi, qword ptr [rbp - 0x78]
    rdi = v3230;

    // 0x142981770: add r12, qword ptr [rbp - 0x68]
    r12 = v3243;

    // 0x14298177b: add rdx, qword ptr [rbp - 0x70]
    rdx = v3256;

    // 0x142981786: mov r12, rax
    r12 = v6598;

    // 0x14298178d: add r8, qword ptr [rbp - 0x50]
    r8 = v6722;

    // 0x14298179e: add rax, qword ptr [rbp - 8]
    rax = v6740;

    // 0x1429817b1: add r9, rsi
    r9 = v6767;

    // 0x1429817b4: add r9, r11
    r9 = v6775;

    // 0x1429817b7: add r9, rbx
    r9 = v6783;

    // 0x1429817ba: add r9, r14
    r9 = v6791;

    // 0x1429817bd: add r9, r15
    r9 = v6799;

    // 0x1429817d8: pop rbp
    rbp = v2057;

    // 0x141f3882a: mov rbp, rsp
    rbp = v6846;

    // 0x141f38834: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141f3883c: mov r14, qword ptr [r12 + 0x198]
    r14 = v6748;

    // 0x141f38864: mov r11, rsi
    r11 = v6898;

    // 0x141f38888: mov rax, rdi
    rax = v6932;

    // 0x141f3888b: mov r13, rdi
    r13 = v6932;

    // 0x141f38891: mov rdi, rdx
    rdi = v6868;

    // 0x141f38894: mov rdx, rax
    rdx = v6938;

    // 0x141f388ab: mov r15, rsi
    r15 = v6930;

    // 0x141f388ce: add r9, rcx
    r9 = v6874;

    // 0x141f388e5: mov rbx, rsi
    rbx = v6991;

    // 0x141f388fb: mov r8, rsi
    r8 = v7051;

    // 0x141f3890e: sub rdx, rcx
    rdx = v7064;

    // 0x141f38922: mov r10, r8
    r10 = v7053;

    // 0x141f38928: add r9, rcx
    r9 = v7096;

    // 0x141f3892b: add r9, rsi
    r9 = v7104;

    // 0x141f38960: add r8, rcx
    r8 = v7122;

    // 0x141f38973: mov rsi, rbx
    rsi = v7032;

    // 0x141f3898a: sub rax, rcx
    rax = v7212;

    // 0x141f3899a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f389b0: add r8, rcx
    r8 = v7244;

    // 0x141f389b3: add r8, rdx
    r8 = v7263;

    // 0x141f389c3: mov rdx, r13
    rdx = v6936;

    // 0x141f389dd: add rbx, rcx
    rbx = v7281;

    // 0x141f38a01: mov r15, rsi
    r15 = v7197;

    // 0x141f38a14: sub rcx, rdx
    rcx = v7370;

    // 0x141f38a2f: add rbx, rdx
    rbx = v7396;

    // 0x141f38a32: add rbx, rsi
    rbx = v7419;

    // 0x141f38a7b: sub rcx, rdx
    rcx = v7506;

    // 0x141f38a8e: add rax, rdx
    rax = v7532;

    // 0x141f38aa2: add r13, rsi
    r13 = v7550;

    // 0x141f38aa5: mov r14, qword ptr [r12 + 8]
    r14 = v6590;

    // 0x141f38ab8: mov rax, r14
    rax = v7570;

    // 0x141f38abb: and rax, rsi
    rax = t58;

    // 0x141f38abe: lea rcx, [r14 + 6]
    rcx = t59;

    // 0x141f38ac2: and rcx, rsi
    rcx = t60;

    // 0x141f38ac5: shr r14, 0x23
    r14 = t61;

    // 0x141f38acc: adc r14d, 0
    r14 = t62;

    // 0x141f38ad0: shl r14, 0x23
    r14 = t63;

    // 0x141f38ad4: or r14, rcx
    r14 = t64;

    // 0x141f38ad7: mov rax, r11
    rax = v6900;

    // 0x141f38ada: or rax, r15
    rax = v7641;

    // 0x141f38add: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141f38aec: mov rsi, rcx
    rsi = v7650;

    // 0x141f38aef: mov rdi, rcx
    rdi = v7650;

    // 0x141f38af2: xor rsi, rdx
    rsi = t65;

    // 0x141f38af5: imul rsi, rdx
    rsi = t66;

    // 0x141f38af9: mov rcx, rsi
    rcx = v7665;

    // 0x141f38afc: shr rcx, 0x3c
    rcx = t67;

    // 0x141f38b00: mov r15, r12
    r15 = v6720;

    // 0x141f38b03: mov r12, rsi
    r12 = v7665;

    // 0x141f38b06: shr r12, 0x20
    r12 = t68;

    // 0x141f38b0a: shr r12, cl
    r12 = t69;

    // 0x141f38b14: sub rcx, r14
    rcx = t70;

    // 0x141f38b17: imul rcx, rax
    rcx = v7698;

    // 0x141f38b1f: xor r12, rsi
    r12 = t71;

    // 0x141f38b22: imul r12, rdx
    r12 = t72;

    // 0x141f38b30: mov rsi, rdi
    rsi = v7656;

    // 0x141f38b33: mov rax, rdi
    rax = v7656;

    // 0x141f38b36: xor rsi, rdx
    rsi = t73;

    // 0x141f38b39: imul rsi, rdx
    rsi = t74;

    // 0x141f38b3d: mov rcx, rsi
    rcx = v7745;

    // 0x141f38b40: shr rcx, 0x3c
    rcx = t75;

    // 0x141f38b44: mov rdi, rsi
    rdi = v7745;

    // 0x141f38b47: shr rdi, 0x20
    rdi = t76;

    // 0x141f38b4b: shr rdi, cl
    rdi = t77;

    // 0x141f38b4e: xor rdi, rsi
    rdi = t78;

    // 0x141f38b51: imul rdi, rdx
    rdi = t79;

    // 0x141f38b55: xor r12, rdi
    r12 = t80;

    // 0x141f38b62: mov rdx, rax
    rdx = v7736;

    // 0x141f38b65: mov rsi, rax
    rsi = v7736;

    // 0x141f38b68: xor rdx, r11
    rdx = t81;

    // 0x141f38b6b: imul rdx, r11
    rdx = t82;

    // 0x141f38b6f: mov rcx, rdx
    rcx = v7805;

    // 0x141f38b72: shr rcx, 0x3c
    rcx = t83;

    // 0x141f38b76: mov rax, rdx
    rax = v7805;

    // 0x141f38b79: shr rax, 0x20
    rax = t84;

    // 0x141f38b7d: shr rax, cl
    rax = t85;

    // 0x141f38b8a: add r10, r12
    r10 = t86;

    // 0x141f38b8d: xor rax, rdx
    rax = t87;

    // 0x141f38b90: imul rax, r11
    rax = t88;

    // 0x141f38b94: xor rax, rdi
    rax = t89;

    // 0x141f38ba1: mov r11, rsi
    r11 = v7796;

    // 0x141f38ba8: xor r11, rdx
    r11 = t90;

    // 0x141f38bab: imul r11, rdx
    r11 = t91;

    // 0x141f38baf: mov rcx, r11
    rcx = v7884;

    // 0x141f38bb2: shr rcx, 0x3c
    rcx = t92;

    // 0x141f38bb6: mov r12, r11
    r12 = v7884;

    // 0x141f38bb9: shr r12, 0x20
    r12 = t93;

    // 0x141f38bbd: shr r12, cl
    r12 = t94;

    // 0x141f38bca: xor rcx, rax
    rcx = t95;

    // 0x141f38bcd: xor r12, r11
    r12 = t96;

    // 0x141f38bd0: imul r12, rdx
    r12 = t97;

    // 0x141f38bd4: xor r12, rdi
    r12 = t98;

    // 0x141f38be1: xor rax, r12
    rax = t99;

    // 0x141f38be7: or rax, rcx
    rax = t100;

    // 0x141f38bf1: mov rax, qword ptr [r15]
    rax = v6600;

    // 0x141f38bf8: mov rax, qword ptr [r15 + 0x30]
    rax = v2050;

    // 0x141f38c00: mov r11, qword ptr [r15 + 0xe8]
    r11 = v2051;

    // 0x141f38c07: mov rax, qword ptr [r15 + 0xf0]
    rax = v6644;

    // 0x141f38c15: mov rax, qword ptr [r15 + 0x100]
    rax = v6663;

    // 0x141f38c23: mov rax, qword ptr [r15 + 0x120]
    rax = v6682;

    // 0x141f38c3f: mov rax, qword ptr [r15 + 0x150]
    rax = v6701;

    // 0x141f38c4d: mov rax, qword ptr [r15 + 0x170]
    rax = v2049;

    // 0x141f38c85: sete r12b
    r12 = t101;

    // 0x141f38c93: xor rsi, rax
    rsi = t102;

    // 0x141f38c96: imul rsi, rax
    rsi = t103;

    // 0x141f38c9a: mov rcx, rsi
    rcx = v8121;

    // 0x141f38c9d: shr rcx, 0x3c
    rcx = t104;

    // 0x141f38ca1: mov r8, rsi
    r8 = v8121;

    // 0x141f38ca4: shr r8, 0x20
    r8 = t105;

    // 0x141f38ca8: shr r8, cl
    r8 = t106;

    // 0x141f38cb9: xor r8, rsi
    r8 = t107;

    // 0x141f38cbc: imul r8, rax
    r8 = t108;

    // 0x141f38cc0: xor r8, rdi
    r8 = t109;

    // 0x141f38cd0: mov rax, qword ptr [rbp - 0x10]
    rax = v7706;

    // 0x141f38ce5: sete al
    rax = t110;

    // 0x141f38ce8: and eax, r12d
    rax = t111;

    // 0x141f38cef: imul r10, rax
    r10 = t112;

    // 0x141f38cf3: mov r14, qword ptr [rbp - 0x28]
    r14 = v6972;

    // 0x141f38cfa: mov r12, qword ptr [rbp - 0x68]
    r12 = v6870;

    // 0x141f38d0b: sub r15, r10
    r15 = t113;

    // 0x141f38d18: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7570;

    // 0x141f38d1c: mov r9, rsi
    r9 = v8258;

    // 0x141f38d1f: xor r9, r8
    r9 = t114;

    // 0x141f38d22: imul r9, r8
    r9 = t115;

    // 0x141f38d26: mov rcx, r9
    rcx = v8269;

    // 0x141f38d29: shr rcx, 0x3c
    rcx = t116;

    // 0x141f38d2d: mov rax, r9
    rax = v8269;

    // 0x141f38d30: shr rax, 0x20
    rax = t117;

    // 0x141f38d34: shr rax, cl
    rax = t118;

    // 0x141f38d42: add r15, r10
    r15 = v8229;

    // 0x141f38d45: xor rax, r9
    rax = t119;

    // 0x141f38d48: imul rax, r8
    rax = t120;

    // 0x141f38d56: mov r8, rsi
    r8 = v8258;

    // 0x141f38d59: mov r10, rsi
    r10 = v8258;

    // 0x141f38d5c: xor r8, rdx
    r8 = t121;

    // 0x141f38d5f: imul r8, rdx
    r8 = t122;

    // 0x141f38d63: mov rcx, r8
    rcx = v8347;

    // 0x141f38d66: shr rcx, 0x3c
    rcx = t123;

    // 0x141f38d6a: mov rsi, r8
    rsi = v8347;

    // 0x141f38d6d: shr rsi, 0x20
    rsi = t124;

    // 0x141f38d71: shr rsi, cl
    rsi = t125;

    // 0x141f38d74: xor rsi, r8
    rsi = t126;

    // 0x141f38d77: imul rsi, rdx
    rsi = t127;

    // 0x141f38d7b: xor rsi, rax
    rsi = t128;

    // 0x141f38d88: mov r9, r10
    r9 = v8338;

    // 0x141f38d8b: mov rbx, r10
    rbx = v8338;

    // 0x141f38d8e: xor r9, r8
    r9 = t129;

    // 0x141f38d91: imul r9, r8
    r9 = t130;

    // 0x141f38d95: mov rcx, r9
    rcx = v8407;

    // 0x141f38d98: shr rcx, 0x3c
    rcx = t131;

    // 0x141f38d9c: mov rdx, r9
    rdx = v8407;

    // 0x141f38d9f: shr rdx, 0x20
    rdx = t132;

    // 0x141f38da3: shr rdx, cl
    rdx = t133;

    // 0x141f38db0: xor rcx, rsi
    rcx = t134;

    // 0x141f38db3: mov r10, rcx
    r10 = v8438;

    // 0x141f38dbd: xor rdx, r9
    rdx = t135;

    // 0x141f38dc0: imul rdx, r8
    rdx = t136;

    // 0x141f38dc4: xor rdx, rax
    rdx = t137;

    // 0x141f38dd1: mov r8, rbx
    r8 = v8398;

    // 0x141f38dd4: xor r8, rsi
    r8 = t138;

    // 0x141f38dd7: imul r8, rsi
    r8 = t139;

    // 0x141f38ddb: mov rcx, r8
    rcx = v8487;

    // 0x141f38dde: shr rcx, 0x3c
    rcx = t140;

    // 0x141f38de2: mov r9, r8
    r9 = v8487;

    // 0x141f38de5: shr r9, 0x20
    r9 = t141;

    // 0x141f38de9: shr r9, cl
    r9 = t142;

    // 0x141f38df6: xor rcx, rdx
    rcx = t143;

    // 0x141f38e00: xor r9, r8
    r9 = t144;

    // 0x141f38e03: imul r9, rsi
    r9 = t145;

    // 0x141f38e07: xor r9, rax
    r9 = t146;

    // 0x141f38e14: xor rdx, r9
    rdx = t147;

    // 0x141f38e28: sub rax, r15
    rax = t148;

    // 0x141f38e2f: mov rax, rcx
    rax = v8518;

    // 0x141f38e32: or rax, r10
    rax = t149;

    // 0x141f38e35: or rax, rdx
    rax = t150;

    // 0x141f38e38: setne bl
    rbx = t151;

    // 0x141f38e3b: and bl, r14b
    rbx = t152;

    // 0x141f38e5f: imul rdx, r11
    rdx = t153;

    // 0x141f38e63: mov rax, rdx
    rax = v8650;

    // 0x141f38e66: shr rax, 0x23
    rax = t154;

    // 0x141f38e6a: lea rcx, [rdi + rdx]
    rcx = v8650;

    // 0x141f38e78: and rdx, rsi
    rdx = t155;

    // 0x141f38e7b: and rcx, rsi
    rcx = t156;

    // 0x141f38e81: adc eax, 0
    rax = t157;

    // 0x141f38e88: mov edx, eax
    rdx = t157;

    // 0x141f38e8a: sbb edx, -1
    rdx = t158;

    // 0x141f38e9a: mov rdi, r12
    rdi = v8237;

    // 0x141f38ea7: add r10, r11
    r10 = t159;

    // 0x141f38eaa: add r10, r8
    r10 = t160;

    // 0x141f38ead: shl rax, 0x23
    rax = t161;

    // 0x141f38eb1: or rax, rcx
    rax = t162;

    // 0x141f38eb4: dec edx
    rdx = t163;

    // 0x141f38eb6: shr edx, 0x1c
    rdx = t164;

    // 0x141f38eb9: and edx, 1
    rdx = t165;

    // 0x141f38ebc: shr r10, 0x3f
    r10 = t166;

    // 0x141f38ec0: mov esi, r10d
    rsi = t167;

    // 0x141f38ec3: and sil, dl
    rsi = t168;

    // 0x141f38ed0: mov r9, rax
    r9 = v8753;

    // 0x141f38ed3: xor r9, r8
    r9 = t169;

    // 0x141f38ed6: imul r9, r8
    r9 = t170;

    // 0x141f38eda: mov rcx, r9
    rcx = v8812;

    // 0x141f38edd: shr rcx, 0x3c
    rcx = t171;

    // 0x141f38ee1: mov r12, r9
    r12 = v8812;

    // 0x141f38ee4: shr r12, 0x20
    r12 = t172;

    // 0x141f38ee8: shr r12, cl
    r12 = t173;

    // 0x141f38eeb: xor sil, dl
    rsi = t174;

    // 0x141f38eee: xor r12, r9
    r12 = t175;

    // 0x141f38ef1: imul r12, r8
    r12 = t176;

    // 0x141f38eff: mov r9, rax
    r9 = v8753;

    // 0x141f38f02: xor r9, r8
    r9 = t177;

    // 0x141f38f05: imul r9, r8
    r9 = t178;

    // 0x141f38f09: mov rcx, r9
    rcx = v8870;

    // 0x141f38f0c: shr rcx, 0x3c
    rcx = t179;

    // 0x141f38f10: mov rdx, r9
    rdx = v8870;

    // 0x141f38f13: shr rdx, 0x20
    rdx = t180;

    // 0x141f38f17: shr rdx, cl
    rdx = t181;

    // 0x141f38f1a: xor rdx, r9
    rdx = t182;

    // 0x141f38f1d: imul rdx, r8
    rdx = t183;

    // 0x141f38f21: xor r12, rdx
    r12 = t184;

    // 0x141f38f2e: xor r14, r12
    r14 = t185;

    // 0x141f38f3b: mov r9, rax
    r9 = v8753;

    // 0x141f38f3e: xor r9, r8
    r9 = t186;

    // 0x141f38f41: imul r9, r8
    r9 = t187;

    // 0x141f38f45: mov rcx, r9
    rcx = v8937;

    // 0x141f38f48: shr rcx, 0x3c
    rcx = t188;

    // 0x141f38f4c: mov r12, r9
    r12 = v8937;

    // 0x141f38f4f: shr r12, 0x20
    r12 = t189;

    // 0x141f38f53: shr r12, cl
    r12 = t190;

    // 0x141f38f56: xor r12, r9
    r12 = t191;

    // 0x141f38f59: imul r12, r8
    r12 = t192;

    // 0x141f38f5d: xor r12, rdx
    r12 = t193;

    // 0x141f38f6a: xor r9, r12
    r9 = t194;

    // 0x141f38f77: xor rax, r8
    rax = t195;

    // 0x141f38f7a: imul rax, r8
    rax = t196;

    // 0x141f38f7e: mov rcx, rax
    rcx = v9002;

    // 0x141f38f81: shr rcx, 0x3c
    rcx = t197;

    // 0x141f38f85: mov r12, rax
    r12 = v9002;

    // 0x141f38f88: shr r12, 0x20
    r12 = t198;

    // 0x141f38f8c: shr r12, cl
    r12 = t199;

    // 0x141f38f8f: or r9, r14
    r9 = t200;

    // 0x141f38f92: xor r12, rax
    r12 = t201;

    // 0x141f38f95: imul r12, r8
    r12 = t202;

    // 0x141f38f99: xor r12, rdx
    r12 = t203;

    // 0x141f38fa6: xor rax, r12
    rax = t204;

    // 0x141f38fa9: or rax, r9
    rax = t205;

    // 0x141f38fac: setne dl
    rdx = t206;

    // 0x141f38fb9: mov rax, qword ptr [rbp - 0x90]
    rax = v8082;

    // 0x141f38fc0: mov r14, rax
    r14 = v9076;

    // 0x141f38fc3: xor r14, r9
    r14 = v9074;

    // 0x141f38fca: mov rcx, r14
    rcx = v9087;

    // 0x141f38fd1: mov r12, r14
    r12 = v9087;

    // 0x141f38fe5: mov r13, rax
    r13 = v9076;

    // 0x141f38fe8: mov r11, rax
    r11 = v9076;

    // 0x141f38feb: xor r13, r8
    r13 = v9116;

    // 0x141f38ff2: mov rcx, r13
    rcx = v9129;

    // 0x141f38ff9: mov rax, r13
    rax = v9129;

    // 0x141f3902b: mov r9, r11
    r9 = v9120;

    // 0x141f3902e: xor r9, r8
    r9 = v9196;

    // 0x141f39035: mov rcx, r9
    rcx = v9207;

    // 0x141f3903c: mov r12, r9
    r12 = v9207;

    // 0x141f3905d: not sil
    rsi = t207;

    // 0x141f39060: and dl, sil
    rdx = t208;

    // 0x141f39063: and r10b, dl
    r10 = t209;

    // 0x141f39066: xor r10b, dl
    r10 = t210;

    // 0x141f39069: movzx esi, r10b
    rsi = t211;

    // 0x141f39079: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8576;

    // 0x141f39081: mov rdx, rdi
    rdx = v8726;

    // 0x141f3908f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7359;

    // 0x141f39096: lea rdx, [r15 + rsi]
    rdx = v8315;

    // 0x141f3909a: mov r12, rsi
    r12 = v9319;

    // 0x141f390ab: sub rbx, rdx
    rbx = t212;

    // 0x141f390ae: neg rdx
    rdx = t213;

    // 0x141f390ce: mov r9, r11
    r9 = v9120;

    // 0x141f390d1: xor r9, r8
    r9 = v9408;

    // 0x141f390d8: mov rcx, r9
    rcx = v9419;

    // 0x141f390df: mov r10, r9
    r10 = v9419;

    // 0x141f39109: mov rdi, rsi
    rdi = v9490;

    // 0x141f39116: mov r9, r11
    r9 = v9120;

    // 0x141f39119: xor r9, r8
    r9 = v9494;

    // 0x141f39120: mov rcx, r9
    rcx = v9505;

    // 0x141f39127: mov rsi, r9
    rsi = v9505;

    // 0x141f39137: mov r10, rdi
    r10 = v9536;

    // 0x141f3914f: mov rcx, rsi
    rcx = v9567;

    // 0x141f39152: sub rcx, r15
    rcx = t214;

    // 0x141f39155: sub rcx, r12
    rcx = v9587;

    // 0x141f39158: sub rcx, rbx
    rcx = v9595;

    // 0x141f39165: add rdi, rcx
    rdi = t215;

    // 0x141f39174: sub rdx, rax
    rdx = v9374;

    // 0x141f39181: add r14, rdx
    r14 = t216;

    // 0x141f3918e: mov r10, r11
    r10 = v9120;

    // 0x141f39191: mov r8, r11
    r8 = v9120;

    // 0x141f39194: xor r8, r13
    r8 = v9656;

    // 0x141f3919b: mov rcx, r8
    rcx = v9669;

    // 0x141f391a2: mov r12, r8
    r12 = v9669;

    // 0x141f391b6: mov rdx, r11
    rdx = v9120;

    // 0x141f391b9: xor rdx, rsi
    rdx = v9698;

    // 0x141f391c0: mov rcx, rdx
    rcx = v9709;

    // 0x141f391c7: mov rax, rdx
    rax = v9709;

    // 0x141f391f9: mov rsi, r11
    rsi = v9120;

    // 0x141f391fc: xor rsi, rdx
    rsi = v9776;

    // 0x141f39203: mov rcx, rsi
    rcx = v9787;

    // 0x141f3920a: mov r8, rsi
    r8 = v9787;

    // 0x141f3922b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7094;

    // 0x141f39231: mov r9, qword ptr [rbp - 0x68]
    r9 = v6870;

    // 0x141f39256: mov r8, r11
    r8 = v9120;

    // 0x141f39259: xor r8, rsi
    r8 = v9889;

    // 0x141f39260: mov rcx, r8
    rcx = v9900;

    // 0x141f39267: mov r12, r8
    r12 = v9900;

    // 0x141f39296: mov r11, rsi
    r11 = v9963;

    // 0x141f392a3: mov rsi, r10
    rsi = v9658;

    // 0x141f392a6: xor rsi, rdx
    rsi = v9972;

    // 0x141f392ad: mov rcx, rsi
    rcx = v9983;

    // 0x141f392b4: mov r8, rsi
    r8 = v9983;

    // 0x141f392c8: sub r8, r15
    r8 = t217;

    // 0x141f392cb: mov rax, qword ptr [rbp - 0x18]
    rax = v9319;

    // 0x141f392cf: sub r8, rax
    r8 = v10030;

    // 0x141f392d2: sub r8, rbx
    r8 = v10040;

    // 0x141f392d5: sub r8, rdi
    r8 = v10048;

    // 0x141f392d8: sub r8, r14
    r8 = v10056;

    // 0x141f392e5: add rdx, r8
    rdx = t218;

    // 0x141f392e8: add r15, qword ptr [rbp - 0x80]
    r15 = t219;

    // 0x141f392ec: add r15, rax
    r15 = v10082;

    // 0x141f392ef: add r15, qword ptr [rbp - 0x48]
    r15 = v10090;

    // 0x141f392f3: add r15, r14
    r15 = v10098;

    // 0x141f39300: add rax, r15
    rax = t220;

    // 0x141f39303: mov rsi, rax
    rsi = v10116;

    // 0x141f3930f: mov rax, r10
    rax = v9658;

    // 0x141f39319: add rsi, rdx
    rsi = v10124;

    // 0x141f3932a: mov r15, qword ptr [rbp - 0x38]
    r15 = v7570;

    // 0x141f3932e: imul rdx, r15
    rdx = t221;

    // 0x141f39332: sub r15, rax
    r15 = v10177;

    // 0x141f39335: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8298;

    // 0x141f39339: or rsi, qword ptr [rbp - 0x10]
    rsi = v8211;

    // 0x141f3933d: mov rcx, r15
    rcx = v10183;

    // 0x141f39340: imul rcx, rsi
    rcx = t222;

    // 0x141f39344: mov r13, rsi
    r13 = v10193;

    // 0x141f39347: add rax, rcx
    rax = v10202;

    // 0x141f3934a: sub rdx, rax
    rdx = t223;

    // 0x141f3934d: mov r8, qword ptr [rbp - 0x78]
    r8 = v9299;

    // 0x141f39355: add rcx, rdx
    rcx = v10202;

    // 0x141f39358: sub r15, rcx
    r15 = t224;

    // 0x141f39364: mov rsi, r10
    rsi = v9658;

    // 0x141f3936a: sub rsi, rax
    rsi = t225;

    // 0x141f39370: mov r12, r9
    r12 = v9847;

    // 0x141f39379: mov rdi, r10
    rdi = v9658;

    // 0x141f3937f: sub rdi, rax
    rdi = t225;

    // 0x141f39382: add rax, rdx
    rax = v10208;

    // 0x141f39385: sub rsi, rdx
    rsi = v10272;

    // 0x141f39388: sub rdi, rdx
    rdi = v10308;

    // 0x141f3938b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9382;

    // 0x141f39393: add rax, rsi
    rax = v10316;

    // 0x141f39396: sub r15, rsi
    r15 = v10238;

    // 0x141f39399: sub rdi, rsi
    rdi = v10332;

    // 0x141f3939c: mov rcx, r15
    rcx = v10354;

    // 0x141f3939f: mov r9, qword ptr [rbp - 0x20]
    r9 = v9536;

    // 0x141f393a7: add rax, rcx
    rax = v10346;

    // 0x141f393aa: sub rdi, rcx
    rdi = v10362;

    // 0x141f393ad: sub r15, rcx
    r15 = v10354;

    // 0x141f393b0: mov r14, qword ptr [rbp - 0x60]
    r14 = v9856;

    // 0x141f393b8: add rax, rdi
    rax = v10378;

    // 0x141f393bb: sub r15, rdi
    r15 = v10394;

    // 0x141f393c2: add r15, rax
    r15 = v10408;

    // 0x141f393e0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7987;

    // 0x141f393e4: imul rax, rcx
    rax = t226;

    // 0x141f393e8: sub rcx, rdx
    rcx = t227;

    // 0x141f393f5: lea rsi, [rcx + rdi]
    rsi = t228;

    // 0x141f393f9: imul rsi, r13
    rsi = t229;

    // 0x141f393fd: mov r15, r13
    r15 = v10206;

    // 0x141f39404: add rdx, rsi
    rdx = t230;

    // 0x141f39407: sub rax, rdx
    rax = t231;

    // 0x141f3940a: add rax, rdi
    rax = t232;

    // 0x141f39411: mov r12, r8
    r12 = v10224;

    // 0x141f39414: add rsi, rax
    rsi = v10476;

    // 0x141f39417: sub rcx, rsi
    rcx = t233;

    // 0x141f3941a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8054;

    // 0x141f39421: sub rsi, rdx
    rsi = t234;

    // 0x141f39424: sub rsi, rax
    rsi = v10541;

    // 0x141f39427: add rsi, rdi
    rsi = t235;

    // 0x141f3942a: mov r8, rsi
    r8 = v10557;

    // 0x141f39431: mov r13, rbx
    r13 = v10340;

    // 0x141f39434: sub rcx, r8
    rcx = v10531;

    // 0x141f39437: add rcx, rdi
    rcx = t236;

    // 0x141f3943a: add rax, rdx
    rax = v10493;

    // 0x141f3943d: sub rsi, r8
    rsi = v10557;

    // 0x141f39440: add rax, r8
    rax = v10589;

    // 0x141f39443: mov rdx, rcx
    rdx = v10581;

    // 0x141f39446: mov r8, r9
    r8 = v10372;

    // 0x141f3944d: sub rsi, rdx
    rsi = v10597;

    // 0x141f39450: sub rcx, rdx
    rcx = v10581;

    // 0x141f39453: add rax, rdx
    rax = v10605;

    // 0x141f39456: mov r9, r14
    r9 = v10402;

    // 0x141f3945d: sub rcx, rsi
    rcx = v10629;

    // 0x141f39460: add rax, rsi
    rax = v10637;

    // 0x141f3946d: add rdx, rax
    rdx = t237;

    // 0x141f39478: add rdx, rcx
    rdx = v10669;

    // 0x141f39484: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7796;

    // 0x141f39488: mov edx, ecx
    rdx = t238;

    // 0x141f3948a: and edx, ebx
    rdx = t239;

    // 0x141f3948c: lea eax, [rcx + 0x18]
    rax = t240;

    // 0x141f3948f: and eax, ebx
    rax = t241;

    // 0x141f39491: mov rsi, rcx
    rsi = v10713;

    // 0x141f39494: shr rsi, 0x1e
    rsi = t242;

    // 0x141f39498: mov edi, esi
    rdi = t243;

    // 0x141f3949a: and edi, ebx
    rdi = t244;

    // 0x141f3949e: adc esi, 0
    rsi = t245;

    // 0x141f394a1: mov edx, esi
    rdx = t245;

    // 0x141f394a3: shl rsi, 0x1e
    rsi = t246;

    // 0x141f394a7: or rax, rsi
    rax = t247;

    // 0x141f394aa: and edx, ebx
    rdx = t248;

    // 0x141f394ac: mov rsi, rcx
    rsi = v10713;

    // 0x141f394af: shr rsi, 0x3c
    rsi = t249;

    // 0x141f394b5: adc sil, 0
    rsi = t250;

    // 0x141f394b9: movzx esi, sil
    rsi = t251;

    // 0x141f394bd: shl rsi, 0x3c
    rsi = t252;

    // 0x141f394cb: and rax, r14
    rax = t253;

    // 0x141f394ce: or rax, rsi
    rax = t254;

    // 0x141f394d1: sub rcx, rax
    rcx = t255;

    // 0x141f394d4: mov rdx, r11
    rdx = v9970;

    // 0x141f394d7: or rdx, r9
    rdx = v10645;

    // 0x141f394e1: or r15, r13
    r15 = v10480;

    // 0x141f394e4: or r15, r8
    r15 = v10878;

    // 0x141f394e7: or r15, rdx
    r15 = v10885;

    // 0x141f394ea: mov rdi, r12
    rdi = v10521;

    // 0x141f394ed: or r15, r12
    r15 = v10892;

    // 0x141f394f0: imul r15, rcx
    r15 = t256;

    // 0x141f394f4: add r15, rax
    r15 = t257;

    // 0x141f394fb: mov rsi, r10
    rsi = v9658;

    // 0x141f39525: or r11, r8
    r11 = v10969;

    // 0x141f39539: mov r9, r10
    r9 = v9658;

    // 0x141f39579: or r11, rax
    r11 = v11136;

    // 0x141f3957c: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8000;

    // 0x141f39583: mov r12, r10
    r12 = v11150;

    // 0x141f39586: sub r12, r11
    r12 = v11152;

    // 0x141f39589: mov r13, r12
    r13 = v11154;

    // 0x141f3958c: imul r13, qword ptr [rbp - 0x10]
    r13 = t258;

    // 0x141f39591: add r11, r13
    r11 = v11164;

    // 0x141f3959e: mov rsi, r10
    rsi = v11150;

    // 0x141f395a1: imul rsi, rax
    rsi = t259;

    // 0x141f395a5: sub rsi, r11
    rsi = t260;

    // 0x141f395a8: add rsi, rax
    rsi = t261;

    // 0x141f395ba: imul r10, rax
    r10 = t262;

    // 0x141f395be: sub r10, r11
    r10 = t263;

    // 0x141f395c1: sub r10, rsi
    r10 = v11210;

    // 0x141f395c4: add r10, rax
    r10 = t264;

    // 0x141f395c7: mov rax, r9
    rax = v11019;

    // 0x141f395ca: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8015;

    // 0x141f395d1: or rax, rcx
    rax = v11236;

    // 0x141f395d4: lea rdx, [r9 + rcx]
    rdx = v11236;

    // 0x141f395d8: mov r8, rdx
    r8 = v11245;

    // 0x141f395e2: lea rdi, [r11 + rsi]
    rdi = v11168;

    // 0x141f395e6: add rdi, r10
    rdi = v11261;

    // 0x141f395f3: mov rbx, r9
    rbx = v11019;

    // 0x141f395f9: and r8, r14
    r8 = t265;

    // 0x141f395fc: mov r15, r9
    r15 = v11019;

    // 0x141f39603: shr rcx, 0x29
    rcx = t266;

    // 0x141f3960a: or eax, ecx
    rax = t267;

    // 0x141f3960f: adc r15d, ecx
    r15 = t268;

    // 0x141f39618: sbb r15d, eax
    r15 = t269;

    // 0x141f3961b: shl r15, 0x29
    r15 = t270;

    // 0x141f3961f: sub rdx, r11
    rdx = t271;

    // 0x141f39622: add rdx, r15
    rdx = t272;

    // 0x141f39625: add r13, rsi
    r13 = v11164;

    // 0x141f39628: sub r12, r13
    r12 = t273;

    // 0x141f3962b: sub rdx, rsi
    rdx = v11371;

    // 0x141f3962e: sub rdx, r10
    rdx = v11395;

    // 0x141f39636: add rdi, rdx
    rdi = v11263;

    // 0x141f39639: sub r12, r10
    r12 = v11387;

    // 0x141f3963c: sub r12, rdx
    r12 = v11423;

    // 0x141f3963f: mov r13, r12
    r13 = v11431;

    // 0x141f39647: add rdi, r13
    rdi = v11415;

    // 0x141f3964a: mov rax, r9
    rax = v11019;

    // 0x141f39668: and r8, r14
    r8 = v11475;

    // 0x141f39678: mov rax, r9
    rax = v11019;

    // 0x141f39687: sub rax, r11
    rax = t271;

    // 0x141f3968e: add rax, r15
    rax = v11542;

    // 0x141f39691: sub rax, rsi
    rax = v11557;

    // 0x141f39694: sub rax, r10
    rax = v11565;

    // 0x141f39697: sub rax, rdx
    rax = v11573;

    // 0x141f3969a: sub rax, r13
    rax = v11581;

    // 0x141f3969d: sub r12, r13
    r12 = v11431;

    // 0x141f396a0: mov r9, qword ptr [rbp - 0x60]
    r9 = v9856;

    // 0x141f396a8: add rdi, rax
    rdi = v11445;

    // 0x141f396ab: sub r12, rax
    r12 = v11597;

    // 0x141f396ae: mov r11, qword ptr [rbp - 0x30]
    r11 = v9970;

    // 0x141f396b6: add r12, rdi
    r12 = v11611;

    // 0x141f396c3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6870;

    // 0x141f396ca: mov r8, qword ptr [rbp - 0xd8]
    r8 = v8002;

    // 0x141f396d1: mov rdx, r8
    rdx = v11652;

    // 0x141f396f1: mov r14, qword ptr [rbp - 0x28]
    r14 = v9382;

    // 0x141f396f5: mov rdx, r14
    rdx = v11683;

    // 0x141f396f8: or rdx, qword ptr [rbp - 0x10]
    rdx = v8211;

    // 0x141f396fc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8298;

    // 0x141f39700: or rdx, rbx
    rdx = v11687;

    // 0x141f39703: mov r15, qword ptr [rbp - 0x20]
    r15 = v9536;

    // 0x141f39707: or rdx, r15
    rdx = v11696;

    // 0x141f3970a: mov r10, qword ptr [rbp - 0x78]
    r10 = v9299;

    // 0x141f3970e: or rdx, r10
    rdx = v11705;

    // 0x141f39711: imul rdx, rcx
    rdx = t274;

    // 0x141f39718: sub rsi, rdx
    rsi = t275;

    // 0x141f39725: add rdi, rsi
    rdi = t276;

    // 0x141f39728: sub rcx, rdx
    rcx = t277;

    // 0x141f3972b: add rdx, rax
    rdx = t278;

    // 0x141f39732: sub rcx, rdi
    rcx = v11751;

    // 0x141f39735: add rdx, rdi
    rdx = v11759;

    // 0x141f39742: add r9, rdx
    r9 = t279;

    // 0x141f39749: add r9, rcx
    r9 = v11789;

    // 0x141f3974c: mov rdx, r10
    rdx = v11712;

    // 0x141f3974f: or rdx, rbx
    rdx = v11694;

    // 0x141f39752: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8028;

    // 0x141f3976b: add rsi, rcx
    rsi = v11818;

    // 0x141f3976e: mov rax, r8
    rax = v11652;

    // 0x141f39771: sub rax, rcx
    rax = t280;

    // 0x141f39782: add rax, rcx
    rax = v11840;

    // 0x141f39789: add rsi, rax
    rsi = v11830;

    // 0x141f3978c: sub rcx, rax
    rcx = v11850;

    // 0x141f3979a: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6898;

    // 0x141f397a1: or r8, rbx
    r8 = v11893;

    // 0x141f397a4: or r8, r14
    r8 = v11895;

    // 0x141f397a7: or r8, r15
    r8 = v11902;

    // 0x141f397aa: mov r11, qword ptr [rbp - 0x98]
    r11 = v10860;

    // 0x141f397b1: or r8, r11
    r8 = v11909;

    // 0x141f397b4: or r11, r15
    r11 = v11703;

    // 0x141f397bb: add rcx, rsi
    rcx = v11866;

    // 0x141f397c8: mov rax, qword ptr [rbp - 0xb8]
    rax = v8193;

    // 0x141f397e1: add rdi, qword ptr [rbp - 0xe8]
    rdi = v8041;

    // 0x141f397e8: or r8, r10
    r8 = v11918;

    // 0x141f397ef: add r8, rsi
    r8 = v11948;

    // 0x141f397f2: mov rax, qword ptr [rbp - 0xc0]
    rax = v8556;

    // 0x141f397f9: or rax, qword ptr [rbp - 0xc8]
    rax = t281;

    // 0x141f39800: mov rsi, rbx
    rsi = v11893;

    // 0x141f39806: or rax, qword ptr [rbp - 0xd0]
    rax = t282;

    // 0x141f3980d: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7678;

    // 0x141f39814: mov r13, qword ptr [rbp - 0x18]
    r13 = v10156;

    // 0x141f3981b: mov rax, qword ptr [rbp - 0x38]
    rax = v10428;

    // 0x141f39823: mov rax, qword ptr [rbp - 0x50]
    rax = v10692;

    // 0x141f3982b: mov rax, qword ptr [rbp - 0x58]
    rax = v10912;

    // 0x141f3984f: mov r12, rdi
    r12 = v12010;

    // 0x141f39852: sete al
    rax = t283;

    // 0x141f39855: or al, sil
    rax = t284;

    // 0x141f39858: mov ecx, dword ptr [rbp - 0x6c]
    rcx = t211;

    // 0x141f3985b: not cl
    rcx = t285;

    // 0x141f3985d: or cl, al
    rcx = t286;

    // 0x141f3985f: and cl, dl
    rcx = t287;

    // 0x141f39861: movzx eax, cl
    rax = t288;

    // 0x141f39864: and eax, 1
    rax = t289;

    // 0x141f39867: or r11, r14
    r11 = v11683;

    // 0x141f3986a: or r11, rax
    r11 = v12142;

    // 0x141f39877: imul rax, r11
    rax = t290;

    // 0x141f39885: add rcx, rax
    rcx = t291;

    // 0x141f39888: imul rcx, qword ptr [rbp - 0x88]
    rcx = t292;

    // 0x141f398a1: mov rax, qword ptr [rbp - 0x100]
    rax = v8067;

    // 0x141f398a8: imul rcx, rax
    rcx = t293;

    // 0x141f398ac: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8097;

    // 0x141f398b3: sub rax, rsi
    rax = v12196;

    // 0x141f398b6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10206;

    // 0x141f398ba: imul rdx, rax
    rdx = t294;

    // 0x141f398be: sub rcx, rsi
    rcx = v12198;

    // 0x141f398c1: sub rcx, rdx
    rcx = t295;

    // 0x141f398c8: add rcx, rdx
    rcx = v12214;

    // 0x141f398cb: add rsi, rcx
    rsi = v12238;

    // 0x141f398ce: sub rax, rcx
    rax = t296;

    // 0x141f398d1: neg rcx
    rcx = t297;

    // 0x141f398d4: mov rdx, rcx
    rdx = v12262;

    // 0x141f398db: add rsi, rdx
    rsi = v12246;

    // 0x141f398de: sub rax, rdx
    rax = v12254;

    // 0x141f398e1: sub rcx, rdx
    rcx = v12262;

    // 0x141f398e4: mov rdx, rax
    rdx = v12284;

    // 0x141f398eb: add rsi, rdx
    rsi = v12276;

    // 0x141f398ee: sub rcx, rdx
    rcx = v12292;

    // 0x141f398f1: sub rax, rdx
    rax = v12284;

    // 0x141f398f4: mov r11, qword ptr [rbp - 0x60]
    r11 = v9856;

    // 0x141f398fc: add rsi, rcx
    rsi = v12306;

    // 0x141f398ff: sub rax, rcx
    rax = v12322;

    // 0x141f39902: mov rbx, qword ptr [rbp - 0x30]
    rbx = v9970;

    // 0x141f3990a: add rax, rsi
    rax = v12336;

    // 0x141f3991e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7974;

    // 0x141f39929: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9567;

    // 0x141f39930: sub rsi, rax
    rsi = v12393;

    // 0x141f39940: add rax, rdx
    rax = v12379;

    // 0x141f39943: mov rsi, rdx
    rsi = v12379;

    // 0x141f39957: add rdx, rcx
    rdx = v12425;

    // 0x141f3997f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8211;

    // 0x141f39983: imul rax, rcx
    rax = t298;

    // 0x141f39991: imul rdx, rcx
    rdx = t299;

    // 0x141f3999f: add rcx, rdx
    rcx = t300;

    // 0x141f399a7: sub rdx, rcx
    rdx = v12487;

    // 0x141f399b4: add rsi, rdx
    rsi = t301;

    // 0x141f399bb: sub rdx, rsi
    rdx = v12505;

    // 0x141f399c8: add rdi, rdx
    rdi = t302;

    // 0x141f399cf: sub rdx, rdi
    rdx = v12527;

    // 0x141f399dc: add r8, rdx
    r8 = t303;

    // 0x141f399e3: sub rdx, r8
    rdx = v12549;

    // 0x141f399f0: add r9, rdx
    r9 = t304;

    // 0x141f399f7: sub rdx, r9
    rdx = v12571;

    // 0x141f39a04: add r10, rdx
    r10 = t305;

    // 0x141f39a0b: add rax, qword ptr [rbp - 0x110]
    rax = t306;

    // 0x141f39a12: add rax, rcx
    rax = v12615;

    // 0x141f39a15: add rax, rsi
    rax = v12623;

    // 0x141f39a18: add rax, rdi
    rax = v12631;

    // 0x141f39a1b: add rax, r8
    rax = v12639;

    // 0x141f39a1e: add rax, r9
    rax = v12647;

    // 0x141f39a21: add rax, r10
    rax = v12655;

    // 0x141f39a2e: add rcx, rax
    rcx = t307;

    // 0x141f39a31: add rcx, r13
    rcx = t308;

    // 0x141f39a3b: pop rbp
    rbp = v6841;

    // 0x14042f8f4: mov rsp, r12
    rsp = v12108;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12038;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12051;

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
    r9 = v11633;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11801;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6663;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11936;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11977;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12179;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12358;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12721;

    // 0x14014ff7b: mov rax, rcx
    rax = v12715;

    // 0x14014ff88: mov r10, rsi
    r10 = v12849;

    // 0x14014ff8b: imul r10, r8
    r10 = t309;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12857;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t310;

    // 0x14014ff96: mov rcx, r10
    rcx = v12857;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t311;

    // 0x14014ff9d: shr rbx, cl
    rbx = t312;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12771;

    // 0x14014ffa3: xor rbx, r10
    rbx = t313;

    // 0x14014ffa6: imul rbx, r8
    rbx = t314;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t315;

    // 0x14014ffad: shl rax, 0x30
    rax = t316;

    // 0x14014ffb1: or rax, r9
    rax = t317;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t318;

    // 0x14014ffc9: neg rcx
    rcx = t319;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t320;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t321;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t322;

    // 0x14014fff8: imul rdx, rbx
    rdx = t323;

    // 0x140150003: sub r9, rdx
    r9 = t324;

    // 0x140150006: mov rdx, rax
    rdx = v12913;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v12976;

    // 0x140097d94: mov rax, rcx
    rax = v12953;

    // 0x140097da1: mov r10, rcx
    r10 = v12953;

    // 0x140097da4: imul r10, rdx
    r10 = t325;

    // 0x140097da8: mov rsi, r10
    rsi = v13034;

    // 0x140097dab: shr rsi, 0x20
    rsi = t326;

    // 0x140097daf: mov rcx, r10
    rcx = v13034;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t327;

    // 0x140097db6: shr rsi, cl
    rsi = t328;

    // 0x140097db9: xor rsi, r10
    rsi = t329;

    // 0x140097dbc: imul rsi, rdx
    rsi = t330;

    // 0x140097dc0: xor rsi, rax
    rsi = t331;

    // 0x140097dcd: imul rax, rsi
    rax = t332;

    // 0x140097ddb: xor rcx, rax
    rcx = t333;

    // 0x140097de8: imul rax, rsi
    rax = t334;

    // 0x140097df6: xor r11, rax
    r11 = t335;

    // 0x140097e03: imul rax, rsi
    rax = t336;

    // 0x140097e11: xor rsi, rax
    rsi = t337;

    // 0x140097e14: mov r10, rcx
    r10 = v13089;

    // 0x140097e1c: mov rax, r10
    rax = v13126;

    // 0x140097e1f: mul r9
    rax = t338;
    rdx = t339;

    // 0x140097e22: div r8
    rax = t340;
    rdx = t341;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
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
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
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
    *(uint8_t*)0x7fff001fee97 = t356;
    *(uint8_t*)0x7fff001fee96 = t357;
    *(uint8_t*)0x7fff001fee95 = t358;
    *(uint8_t*)0x7fff001fee94 = t359;
    *(uint8_t*)0x7fff001fee93 = t360;
    *(uint8_t*)0x7fff001fee92 = t361;
    *(uint8_t*)0x7fff001fee91 = t362;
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
    *(uint8_t*)0x7fff001feecf = t363;
    *(uint8_t*)0x7fff001feece = t364;
    *(uint8_t*)0x7fff001feecd = t365;
    *(uint8_t*)0x7fff001feecc = t366;
    *(uint8_t*)0x7fff001feecb = t367;
    *(uint8_t*)0x7fff001feeca = t368;
    *(uint8_t*)0x7fff001feec9 = t369;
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
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t384;
    *(uint8_t*)0x7fff001fef3e = t385;
    *(uint8_t*)0x7fff001fef3d = t386;
    *(uint8_t*)0x7fff001fef3c = t387;
    *(uint8_t*)0x7fff001fef3b = t388;
    *(uint8_t*)0x7fff001fef3a = t389;
    *(uint8_t*)0x7fff001fef39 = t390;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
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

    // 0x14049924d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401fe0aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401fe0bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142980b5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142980b82: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdc0fd778ab966c0a;

    // 0x142980be6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x142980c5f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x142980ca5: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3134;

    // 0x142980cb9: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x3c50cd4ae41e70bb;

    // 0x142980cc0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3168;

    // 0x142980cd1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3185;

    // 0x142980ceb: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3211;

    // 0x142980cfa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t426;
    *(uint8_t*)0x7fff001fedbe = t427;
    *(uint8_t*)0x7fff001fedbd = t428;
    *(uint8_t*)0x7fff001fedbc = t429;
    *(uint8_t*)0x7fff001fedbb = t430;
    *(uint8_t*)0x7fff001fedba = t431;
    *(uint8_t*)0x7fff001fedb9 = t432;
    *(uint64_t*)0x7fff001fedb8 = v3230;

    // 0x142980d06: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t433;
    *(uint8_t*)0x7fff001fedce = t434;
    *(uint8_t*)0x7fff001fedcd = t435;
    *(uint8_t*)0x7fff001fedcc = t436;
    *(uint8_t*)0x7fff001fedcb = t437;
    *(uint8_t*)0x7fff001fedca = t438;
    *(uint8_t*)0x7fff001fedc9 = t439;
    *(uint64_t*)0x7fff001fedc8 = v3243;

    // 0x142980d12: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t440;
    *(uint8_t*)0x7fff001fedc6 = t441;
    *(uint8_t*)0x7fff001fedc5 = t442;
    *(uint8_t*)0x7fff001fedc4 = t443;
    *(uint8_t*)0x7fff001fedc3 = t444;
    *(uint8_t*)0x7fff001fedc2 = t445;
    *(uint8_t*)0x7fff001fedc1 = t446;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x142980d1e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v3269;

    // 0x142980d27: mov qword ptr [rdx + rbx], rcx
    *(uint8_t*)0x7fff001fed67 = t433;
    *(uint8_t*)0x7fff001fed66 = t434;
    *(uint8_t*)0x7fff001fed65 = t435;
    *(uint8_t*)0x7fff001fed64 = t436;
    *(uint8_t*)0x7fff001fed63 = t437;
    *(uint8_t*)0x7fff001fed62 = t438;
    *(uint8_t*)0x7fff001fed61 = t439;
    *(uint64_t*)0x7fff001fed60 = v3243;

    // 0x142980d38: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3297;

    // 0x142980d4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3317;

    // 0x142980d56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t454;
    *(uint8_t*)0x7fff001fedde = t455;
    *(uint8_t*)0x7fff001feddd = t456;
    *(uint8_t*)0x7fff001feddc = t457;
    *(uint8_t*)0x7fff001feddb = t458;
    *(uint8_t*)0x7fff001fedda = t459;
    *(uint8_t*)0x7fff001fedd9 = t460;
    *(uint64_t*)0x7fff001fedd8 = v3336;

    // 0x142980d64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xecc809d7d609e621;

    // 0x142980d77: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xecc809d7d609e622;

    // 0x142980d80: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3386;

    // 0x142980d91: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x142980dbf: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x142980de7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3501;

    // 0x142980df6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3539;

    // 0x142980e0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3567;

    // 0x142980e16: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142980e6e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980e9e: cmp qword ptr [rbp - 0x10], r8
    *(bytes<0>*)<sym> = v3567;

    // 0x142980ec8: cmp rax, r8
    *(bytes<0>*)<sym> = v3631;

    // 0x142980ef2: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0xed0d8f1;

    // 0x142980f22: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980f2b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980f3a: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1f0516c4;

    // 0x142980f5f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4112;

    // 0x142980fdb: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14298101c: cmp r8, rsi
    *(bytes<0>*)<sym> = v4185;

    // 0x142981023: cmp r9, rsi
    *(bytes<0>*)<sym> = v4214;

    // 0x14298103e: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x32af304b;

    // 0x14298106c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142981081: cmp edx, esi
    *(bytes<0>*)<sym> = 0x250b27ae;

    // 0x1429810a6: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4639;

    // 0x1429810e0: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4712;

    // 0x1429810ee: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4732;

    // 0x14298111f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3a3d0294883b96c8;

    // 0x1429811d2: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4987;

    // 0x14298121d: mov qword ptr [r15 + rcx], r8
    *(uint64_t*)0x7fff001fed60 = v4755;

    // 0x142981238: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe97279c7554e84e8;

    // 0x14298124c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5124;

    // 0x142981357: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x14298137b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc9a5d0b0c92f8889;

    // 0x1429813b3: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5551;

    // 0x1429813ca: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5459;

    // 0x142981498: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5830;

    // 0x1429814f9: cmp r12, rax
    *(bytes<0>*)<sym> = t461;

    // 0x14298156d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6099;

    // 0x14298158e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t462;
    *(uint8_t*)0x7fff001fedde = t463;
    *(uint8_t*)0x7fff001feddd = t464;
    *(uint8_t*)0x7fff001feddc = t465;
    *(uint8_t*)0x7fff001feddb = t466;
    *(uint8_t*)0x7fff001fedda = t467;
    *(uint8_t*)0x7fff001fedd9 = t468;
    *(uint64_t*)0x7fff001fedd8 = v6147;

    // 0x1429815fe: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v6244;

    // 0x142981615: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t469;
    *(uint8_t*)0x7fff001fee2e = t470;
    *(uint8_t*)0x7fff001fee2d = t471;
    *(uint8_t*)0x7fff001fee2c = t472;
    *(uint8_t*)0x7fff001fee2b = t473;
    *(uint8_t*)0x7fff001fee2a = t474;
    *(uint8_t*)0x7fff001fee29 = t475;
    *(uint64_t*)0x7fff001fee28 = v6277;

    // 0x1429816a2: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v6178;

    // 0x1429816ad: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6445;

    // 0x142981702: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6522;

    // 0x142981745: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v6600;

    // 0x142981748: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = t476;
    *(uint8_t*)0x7fff001fee4e = t477;
    *(uint8_t*)0x7fff001fee4d = t478;
    *(uint8_t*)0x7fff001fee4c = t479;
    *(uint8_t*)0x7fff001fee4b = t480;
    *(uint8_t*)0x7fff001fee4a = t481;
    *(uint8_t*)0x7fff001fee49 = t482;
    *(uint64_t*)0x7fff001fee48 = v6590;

    // 0x14298175e: mov qword ptr [rax + 0xf0], r10
    *(uint64_t*)0x7fff001fef30 = v6644;

    // 0x142981769: mov qword ptr [rax + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t483;
    *(uint8_t*)0x7fff001fef46 = t484;
    *(uint8_t*)0x7fff001fef45 = t485;
    *(uint8_t*)0x7fff001fef44 = t486;
    *(uint8_t*)0x7fff001fef43 = t487;
    *(uint8_t*)0x7fff001fef42 = t488;
    *(uint8_t*)0x7fff001fef41 = t489;
    *(uint64_t*)0x7fff001fef40 = v6663;

    // 0x142981774: mov qword ptr [rax + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t490;
    *(uint8_t*)0x7fff001fef66 = t491;
    *(uint8_t*)0x7fff001fef65 = t492;
    *(uint8_t*)0x7fff001fef64 = t493;
    *(uint8_t*)0x7fff001fef63 = t494;
    *(uint8_t*)0x7fff001fef62 = t495;
    *(uint8_t*)0x7fff001fef61 = t496;
    *(uint64_t*)0x7fff001fef60 = v6682;

    // 0x14298177f: mov qword ptr [rax + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v6701;

    // 0x1429817a2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6748;

    // 0x141f38829: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v6841;

    // 0x141f3885d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xce296a7dfb6fb81f;

    // 0x141f38867: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6898;

    // 0x141f3887a: cmp r14, rax
    *(bytes<0>*)<sym> = 0xce296a7dfb6fb820;

    // 0x141f388ba: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x98d5133e0471828e;

    // 0x141f388f4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x302772c0c178593e;

    // 0x141f3894f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6972;

    // 0x141f389a9: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v6946;

    // 0x141f38a2b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7094;

    // 0x141f38a4f: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x25;
    *(uint8_t*)0x7fff001fedce = 0x98;
    *(uint8_t*)0x7fff001fedcd = 0xd7;
    *(uint8_t*)0x7fff001fedcc = 0xa2;
    *(uint8_t*)0x7fff001fedcb = 0x69;
    *(uint8_t*)0x7fff001fedca = 0x9e;
    *(uint8_t*)0x7fff001fedc9 = 0x30;
    *(uint64_t*)0x7fff001fedc8 = v6870;

    // 0x141f38a67: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v7359;

    // 0x141f38aaa: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v7570;

    // 0x141f38ac9: cmp rcx, rax
    *(bytes<0>*)<sym> = t518;

    // 0x141f38acc: adc r14d, 0
    *(bytes<0>*)<sym> = t519;

    // 0x141f38b1b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t520;
    *(uint8_t*)0x7fff001fee26 = t521;
    *(uint8_t*)0x7fff001fee25 = t522;
    *(uint8_t*)0x7fff001fee24 = t523;
    *(uint8_t*)0x7fff001fee23 = t524;
    *(uint8_t*)0x7fff001fee22 = t525;
    *(uint8_t*)0x7fff001fee21 = t526;
    *(uint64_t*)0x7fff001fee20 = v7706;

    // 0x141f38ba4: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t527;
    *(uint8_t*)0x7fff001fedde = t528;
    *(uint8_t*)0x7fff001feddd = t529;
    *(uint8_t*)0x7fff001feddc = t530;
    *(uint8_t*)0x7fff001feddb = t531;
    *(uint8_t*)0x7fff001fedda = t532;
    *(uint8_t*)0x7fff001fedd9 = t533;
    *(uint64_t*)0x7fff001fedd8 = v7796;

    // 0x141f38bea: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7678;

    // 0x141f38bf4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x92;
    *(uint8_t*)0x7fff001fedb6 = 0xe5;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x4d;
    *(uint8_t*)0x7fff001fedb2 = 0x49;
    *(uint8_t*)0x7fff001fedb1 = 0x4c;
    *(uint64_t*)0x7fff001fedb0 = v7974;

    // 0x141f38bfc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t534;
    *(uint8_t*)0x7fff001fede6 = t535;
    *(uint8_t*)0x7fff001fede5 = t536;
    *(uint8_t*)0x7fff001fede4 = t537;
    *(uint8_t*)0x7fff001fede3 = t538;
    *(uint8_t*)0x7fff001fede2 = t539;
    *(uint8_t*)0x7fff001fede1 = t540;
    *(uint64_t*)0x7fff001fede0 = v7987;

    // 0x141f38c0e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8002;

    // 0x141f38c1c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t541;
    *(uint8_t*)0x7fff001fed86 = t542;
    *(uint8_t*)0x7fff001fed85 = t543;
    *(uint8_t*)0x7fff001fed84 = t544;
    *(uint8_t*)0x7fff001fed83 = t545;
    *(uint8_t*)0x7fff001fed82 = t546;
    *(uint8_t*)0x7fff001fed81 = t547;
    *(uint64_t*)0x7fff001fed80 = v8015;

    // 0x141f38c2a: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t548;
    *(uint8_t*)0x7fff001fed56 = t549;
    *(uint8_t*)0x7fff001fed55 = t550;
    *(uint8_t*)0x7fff001fed54 = t551;
    *(uint8_t*)0x7fff001fed53 = t552;
    *(uint8_t*)0x7fff001fed52 = t553;
    *(uint8_t*)0x7fff001fed51 = t554;
    *(uint64_t*)0x7fff001fed50 = v8028;

    // 0x141f38c38: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8041;

    // 0x141f38c46: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t555;
    *(uint8_t*)0x7fff001fedae = t556;
    *(uint8_t*)0x7fff001fedad = t557;
    *(uint8_t*)0x7fff001fedac = t558;
    *(uint8_t*)0x7fff001fedab = t559;
    *(uint8_t*)0x7fff001fedaa = t560;
    *(uint8_t*)0x7fff001feda9 = t561;
    *(uint64_t*)0x7fff001feda8 = v8054;

    // 0x141f38c54: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t562;
    *(uint8_t*)0x7fff001fed36 = t563;
    *(uint8_t*)0x7fff001fed35 = t564;
    *(uint8_t*)0x7fff001fed34 = t565;
    *(uint8_t*)0x7fff001fed33 = t566;
    *(uint8_t*)0x7fff001fed32 = t567;
    *(uint8_t*)0x7fff001fed31 = t568;
    *(uint64_t*)0x7fff001fed30 = v8067;

    // 0x141f38c69: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8082;

    // 0x141f38c7e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8097;

    // 0x141f38cb5: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7562;

    // 0x141f38ccd: cmp r8, rax
    *(bytes<0>*)<sym> = t569;

    // 0x141f38cd9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8193;

    // 0x141f38ce8: and eax, r12d
    *(bytes<0>*)<sym> = t570;

    // 0x141f38ceb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t571;
    *(uint8_t*)0x7fff001fee26 = t572;
    *(uint8_t*)0x7fff001fee25 = t573;
    *(uint8_t*)0x7fff001fee24 = t574;
    *(uint8_t*)0x7fff001fee23 = t575;
    *(uint8_t*)0x7fff001fee22 = t576;
    *(uint8_t*)0x7fff001fee21 = t577;
    *(uint64_t*)0x7fff001fee20 = v8211;

    // 0x141f38d3a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8298;

    // 0x141f38db6: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t578;
    *(uint8_t*)0x7fff001fed66 = t579;
    *(uint8_t*)0x7fff001fed65 = t580;
    *(uint8_t*)0x7fff001fed64 = t581;
    *(uint8_t*)0x7fff001fed63 = t582;
    *(uint8_t*)0x7fff001fed62 = t583;
    *(uint8_t*)0x7fff001fed61 = t584;
    *(uint64_t*)0x7fff001fed60 = v8438;

    // 0x141f38df9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t585;
    *(uint8_t*)0x7fff001fed6e = t586;
    *(uint8_t*)0x7fff001fed6d = t587;
    *(uint8_t*)0x7fff001fed6c = t588;
    *(uint8_t*)0x7fff001fed6b = t589;
    *(uint8_t*)0x7fff001fed6a = t590;
    *(uint8_t*)0x7fff001fed69 = t591;
    *(uint64_t*)0x7fff001fed68 = v8518;

    // 0x141f38e17: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t592;
    *(uint8_t*)0x7fff001fed76 = t593;
    *(uint8_t*)0x7fff001fed75 = t594;
    *(uint8_t*)0x7fff001fed74 = t595;
    *(uint8_t*)0x7fff001fed73 = t596;
    *(uint8_t*)0x7fff001fed72 = t597;
    *(uint8_t*)0x7fff001fed71 = t598;
    *(uint64_t*)0x7fff001fed70 = v8556;

    // 0x141f38e2b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t599;
    *(uint8_t*)0x7fff001fee1e = t600;
    *(uint8_t*)0x7fff001fee1d = t601;
    *(uint8_t*)0x7fff001fee1c = t602;
    *(uint8_t*)0x7fff001fee1b = t603;
    *(uint8_t*)0x7fff001fee1a = t604;
    *(uint8_t*)0x7fff001fee19 = t605;
    *(uint64_t*)0x7fff001fee18 = v8576;

    // 0x141f38e58: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t606;
    *(uint8_t*)0x7fff001fed96 = t607;
    *(uint8_t*)0x7fff001fed95 = t608;
    *(uint8_t*)0x7fff001fed94 = t609;
    *(uint8_t*)0x7fff001fed93 = t610;
    *(uint8_t*)0x7fff001fed92 = t611;
    *(uint8_t*)0x7fff001fed91 = t612;
    *(uint64_t*)0x7fff001fed90 = v8000;

    // 0x141f38e7e: cmp rcx, rdx
    *(bytes<0>*)<sym> = t613;

    // 0x141f38e81: adc eax, 0
    *(bytes<0>*)<sym> = t614;

    // 0x141f38e84: cmp rcx, 1
    *(bytes<0>*)<sym> = t615;

    // 0x141f38e8a: sbb edx, -1
    *(bytes<0>*)<sym> = t616;

    // 0x141f38eb4: dec edx
    *(bytes<0>*)<sym> = t617;

    // 0x141f38eb6: shr edx, 0x1c
    *(bytes<0>*)<sym> = t618;

    // 0x141f38eb9: and edx, 1
    *(bytes<0>*)<sym> = t619;

    // 0x141f38ec0: mov esi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x141f39069: movzx esi, r10b
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x141f3906d: mov dword ptr [rbp - 0x6c], esi
    *(uint8_t*)0x7fff001fedc7 = t623;
    *(uint8_t*)0x7fff001fedc6 = t624;
    *(uint8_t*)0x7fff001fedc5 = t625;
    *(uint8_t*)0x7fff001fedc4 = v9286;
    *(uint32_t*)0x7fff001fedc4 = v9287;

    // 0x141f39075: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9299;

    // 0x141f39089: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x80;

    // 0x141f3909d: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9319;

    // 0x141f390b5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9382;

    // 0x141f39102: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6fb5e414364869f4;

    // 0x141f3913a: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9536;

    // 0x141f39148: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x4c;
    *(uint8_t*)0x7fff001fed8e = 0x20;
    *(uint8_t*)0x7fff001fed8d = 0x4a;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0xc0;
    *(uint8_t*)0x7fff001fed8a = 0xe8;
    *(uint8_t*)0x7fff001fed89 = 0xf2;
    *(uint64_t*)0x7fff001fed88 = v9567;

    // 0x141f39170: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9625;

    // 0x141f3923b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9856;

    // 0x141f39285: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x94d06943bbd5b7af;

    // 0x141f3931c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t626;
    *(uint8_t*)0x7fff001fee1e = t627;
    *(uint8_t*)0x7fff001fee1d = t628;
    *(uint8_t*)0x7fff001fee1c = t629;
    *(uint8_t*)0x7fff001fee1b = t630;
    *(uint8_t*)0x7fff001fee1a = t631;
    *(uint8_t*)0x7fff001fee19 = t632;
    *(uint64_t*)0x7fff001fee18 = v10156;

    // 0x141f393c5: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t633;
    *(uint8_t*)0x7fff001fedfe = t634;
    *(uint8_t*)0x7fff001fedfd = t635;
    *(uint8_t*)0x7fff001fedfc = t636;
    *(uint8_t*)0x7fff001fedfb = t637;
    *(uint8_t*)0x7fff001fedfa = t638;
    *(uint8_t*)0x7fff001fedf9 = t639;
    *(uint64_t*)0x7fff001fedf8 = v10428;

    // 0x141f39400: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t640;
    *(uint8_t*)0x7fff001fedee = t641;
    *(uint8_t*)0x7fff001feded = t642;
    *(uint8_t*)0x7fff001fedec = t643;
    *(uint8_t*)0x7fff001fedeb = t575;
    *(uint8_t*)0x7fff001fedea = t576;
    *(uint8_t*)0x7fff001fede9 = t577;
    *(uint64_t*)0x7fff001fede8 = v10206;

    // 0x141f39470: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9970;

    // 0x141f3947b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t644;
    *(uint8_t*)0x7fff001fede6 = t645;
    *(uint8_t*)0x7fff001fede5 = t646;
    *(uint8_t*)0x7fff001fede4 = t647;
    *(uint8_t*)0x7fff001fede3 = t648;
    *(uint8_t*)0x7fff001fede2 = t649;
    *(uint8_t*)0x7fff001fede1 = t650;
    *(uint64_t*)0x7fff001fede0 = v10692;

    // 0x141f39488: mov edx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x141f3948a: and edx, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x141f3948c: lea eax, [rcx + 0x18]
    *(bytes<0>*)<sym> = t653;

    // 0x141f3948f: and eax, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x141f39498: mov edi, esi
    *(bytes<0>*)<sym> = t655;

    // 0x141f3949a: and edi, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x141f3949c: cmp eax, edx
    *(bytes<0>*)<sym> = t657;

    // 0x141f3949e: adc esi, 0
    *(bytes<0>*)<sym> = t658;

    // 0x141f394aa: and edx, ebx
    *(bytes<0>*)<sym> = t659;

    // 0x141f394b3: cmp edx, edi
    *(bytes<0>*)<sym> = t660;

    // 0x141f394b9: movzx esi, sil
    *(bytes<0>*)<sym> = t661;
    *(bytes<0>*)<sym> = t662;

    // 0x141f394da: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10860;

    // 0x141f394f7: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t663;
    *(uint8_t*)0x7fff001fedde = t664;
    *(uint8_t*)0x7fff001feddd = t665;
    *(uint8_t*)0x7fff001feddc = t666;
    *(uint8_t*)0x7fff001feddb = t667;
    *(uint8_t*)0x7fff001fedda = t668;
    *(uint8_t*)0x7fff001fedd9 = t669;
    *(uint64_t*)0x7fff001fedd8 = v10912;

    // 0x141f39540: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141f39554: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141f39560: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141f39568: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141f3960a: or eax, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x141f3960c: cmp r8, rbx
    *(bytes<0>*)<sym> = v11282;

    // 0x141f3960f: adc r15d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x141f39615: cmp r8, rdx
    *(bytes<0>*)<sym> = v11282;

    // 0x141f39618: sbb r15d, eax
    *(bytes<0>*)<sym> = t672;

    // 0x141f3966e: cmp r8, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f3967e: cmp r8, rax
    *(bytes<0>*)<sym> = v11477;

    // 0x141f39818: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t673;
    *(uint8_t*)0x7fff001fee46 = t674;
    *(uint8_t*)0x7fff001fee45 = t675;
    *(uint8_t*)0x7fff001fee44 = t676;
    *(uint8_t*)0x7fff001fee43 = t677;
    *(uint8_t*)0x7fff001fee42 = t678;
    *(uint8_t*)0x7fff001fee41 = t679;
    *(uint64_t*)0x7fff001fee40 = v12012;

    // 0x141f3981f: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t680;
    *(uint8_t*)0x7fff001fee4e = t681;
    *(uint8_t*)0x7fff001fee4d = t682;
    *(uint8_t*)0x7fff001fee4c = t683;
    *(uint8_t*)0x7fff001fee4b = t684;
    *(uint8_t*)0x7fff001fee4a = t685;
    *(uint8_t*)0x7fff001fee49 = t686;
    *(uint64_t*)0x7fff001fee48 = v12025;

    // 0x141f39827: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t687;
    *(uint8_t*)0x7fff001fee76 = t688;
    *(uint8_t*)0x7fff001fee75 = t689;
    *(uint8_t*)0x7fff001fee74 = t690;
    *(uint8_t*)0x7fff001fee73 = t691;
    *(uint8_t*)0x7fff001fee72 = t692;
    *(uint8_t*)0x7fff001fee71 = t693;
    *(uint64_t*)0x7fff001fee70 = v12038;

    // 0x141f3982f: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t694;
    *(uint8_t*)0x7fff001fee96 = t695;
    *(uint8_t*)0x7fff001fee95 = t696;
    *(uint8_t*)0x7fff001fee94 = t697;
    *(uint8_t*)0x7fff001fee93 = t698;
    *(uint8_t*)0x7fff001fee92 = t699;
    *(uint8_t*)0x7fff001fee91 = t700;
    *(uint64_t*)0x7fff001fee90 = v12051;

    // 0x141f39833: mov qword ptr [rdi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t701;
    *(uint8_t*)0x7fff001fef2e = t702;
    *(uint8_t*)0x7fff001fef2d = t703;
    *(uint8_t*)0x7fff001fef2c = t704;
    *(uint8_t*)0x7fff001fef2b = t705;
    *(uint8_t*)0x7fff001fef2a = t706;
    *(uint8_t*)0x7fff001fef29 = t707;
    *(uint64_t*)0x7fff001fef28 = v11633;

    // 0x141f3983a: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t708;
    *(uint8_t*)0x7fff001fef36 = t709;
    *(uint8_t*)0x7fff001fef35 = t710;
    *(uint8_t*)0x7fff001fef34 = t711;
    *(uint8_t*)0x7fff001fef33 = t712;
    *(uint8_t*)0x7fff001fef32 = t713;
    *(uint8_t*)0x7fff001fef31 = t714;
    *(uint64_t*)0x7fff001fef30 = v11801;

    // 0x141f39841: mov qword ptr [rdi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t715;
    *(uint8_t*)0x7fff001fef66 = t716;
    *(uint8_t*)0x7fff001fef65 = t717;
    *(uint8_t*)0x7fff001fef64 = t718;
    *(uint8_t*)0x7fff001fef63 = t719;
    *(uint8_t*)0x7fff001fef62 = t720;
    *(uint8_t*)0x7fff001fef61 = t721;
    *(uint64_t*)0x7fff001fef60 = v11936;

    // 0x141f39848: mov qword ptr [rdi + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11977;

    // 0x141f39861: movzx eax, cl
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x141f39864: and eax, 1
    *(bytes<0>*)<sym> = t724;

    // 0x141f39890: mov qword ptr [rdi + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t725;
    *(uint8_t*)0x7fff001fef96 = t726;
    *(uint8_t*)0x7fff001fef95 = t727;
    *(uint8_t*)0x7fff001fef94 = t728;
    *(uint8_t*)0x7fff001fef93 = t729;
    *(uint8_t*)0x7fff001fef92 = t730;
    *(uint8_t*)0x7fff001fef91 = t731;
    *(uint64_t*)0x7fff001fef90 = v12179;

    // 0x141f3990d: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v12358;

    // 0x141f3995a: mov qword ptr [rdi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12437;

    // 0x141f3996e: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12458;

    // 0x14042f8f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x14042f8fc;

    // 0x14042f904: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14042f908;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t739;
    *(uint8_t*)0x7fff001feff6 = t740;
    *(uint8_t*)0x7fff001feff5 = t741;
    *(uint8_t*)0x7fff001feff4 = t742;
    *(uint8_t*)0x7fff001feff3 = t743;
    *(uint8_t*)0x7fff001feff2 = t744;
    *(uint8_t*)0x7fff001feff1 = t745;
    *(uint64_t*)0x7fff001feff0 = v12727;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t746;
    *(uint8_t*)0x7fff001fefee = t747;
    *(uint8_t*)0x7fff001fefed = t748;
    *(uint8_t*)0x7fff001fefec = t749;
    *(uint8_t*)0x7fff001fefeb = t750;
    *(uint8_t*)0x7fff001fefea = t751;
    *(uint8_t*)0x7fff001fefe9 = t752;
    *(uint64_t*)0x7fff001fefe8 = v12735;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t753;
    *(uint8_t*)0x7fff001fefe6 = t754;
    *(uint8_t*)0x7fff001fefe5 = t755;
    *(uint8_t*)0x7fff001fefe4 = t756;
    *(uint8_t*)0x7fff001fefe3 = t757;
    *(uint8_t*)0x7fff001fefe2 = t758;
    *(uint8_t*)0x7fff001fefe1 = t759;
    *(uint64_t*)0x7fff001fefe0 = v12767;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t760;
    *(uint8_t*)0x7fff001fefde = t761;
    *(uint8_t*)0x7fff001fefdd = t762;
    *(uint8_t*)0x7fff001fefdc = t763;
    *(uint8_t*)0x7fff001fefdb = t764;
    *(uint8_t*)0x7fff001fefda = t765;
    *(uint8_t*)0x7fff001fefd9 = t766;
    *(uint64_t*)0x7fff001fefd8 = v12765;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t767;
    *(uint8_t*)0x7fff001fefa6 = t768;
    *(uint8_t*)0x7fff001fefa5 = t769;
    *(uint8_t*)0x7fff001fefa4 = t770;
    *(uint8_t*)0x7fff001fefa3 = t771;
    *(uint8_t*)0x7fff001fefa2 = t772;
    *(uint8_t*)0x7fff001fefa1 = t773;
    *(uint64_t*)0x7fff001fefa0 = v12849;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t774;
    *(uint8_t*)0x7fff001fef9e = t775;
    *(uint8_t*)0x7fff001fef9d = t776;
    *(uint8_t*)0x7fff001fef9c = t777;
    *(uint8_t*)0x7fff001fef9b = t778;
    *(uint8_t*)0x7fff001fef9a = t779;
    *(uint8_t*)0x7fff001fef99 = t780;
    *(uint64_t*)0x7fff001fef98 = v12886;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t781;
    *(uint8_t*)0x7fff001fef96 = t782;
    *(uint8_t*)0x7fff001fef95 = t783;
    *(uint8_t*)0x7fff001fef94 = t784;
    *(uint8_t*)0x7fff001fef93 = t785;
    *(uint8_t*)0x7fff001fef92 = t786;
    *(uint8_t*)0x7fff001fef91 = t787;
    *(uint64_t*)0x7fff001fef90 = v12899;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t788;
```
