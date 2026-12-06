# Devirtualized pseudocode — chain driver_1404345b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404345b8` |
| seed | `0xe6874e8b0020c80d` |
| insns_emulated | `3999` |
| expected_insns | `1456` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd2398a20ef73b493` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1366 |
| raw mem_writes | 6424 |
| stmts after lifting | 2908 |
| constant-only writes before fold | 1545 |
| constant-only writes after fold  | 1545 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 972 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0xd2398a20ef73a131
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd2398a20ef73b495
```

## CSE common sub-expressions

```
    t1 = (v6365 ^ v6361)
    t2 = (v6367 * v6361)
    t3 = (v6378 >> 0x3c)
    t4 = (v6387 >> 0x20)
    t5 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
    t6 = (v6396 ^ v6374)
    t7 = (v6412 ^ v6410)
    t8 = (v6414 * v6410)
    t9 = (v6425 >> 0x3c)
   t10 = (v6434 >> 0x20)
   t11 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
   t12 = (v6403 * v6361)
   t13 = (v6443 ^ v6421)
   t14 = (v6454 * v6410)
   t15 = (v6461 ^ v6450)
   t16 = (v6474 ^ v6472)
   t17 = (v6476 * v6472)
   t18 = (v6487 >> 0x3c)
   t19 = (v6496 >> 0x20)
   t20 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
   t21 = (v6512 ^ v6465)
   t22 = (v6505 ^ v6483)
   t23 = (v6521 * v6472)
   t24 = (v6528 ^ v6450)
   t25 = (v6539 ^ v6532)
   t26 = (v6541 | v6514)
   t27 = concat(0x0, ((v6597 == 1) ? 0x1 : 0x0))
   t28 = (v6603 ^ v6601)
   t29 = (v6605 * v6601)
   t30 = (v6616 >> 0x3c)
   t31 = (v6625 >> 0x20)
   t32 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
   t33 = concat(0x0, (((v6597 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v6634 ^ v6612)
   t35 = (v6648 * v6601)
   t36 = (v6655 ^ v6450)
   t37 = concat(0x0, ((v6681 == 1) ? 0x1 : 0x0))
   t38 = (v6689 ^ v6687)
   t39 = (v6691 * v6687)
   t40 = (v6702 >> 0x3c)
   t41 = (v6711 >> 0x20)
   t42 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
   t43 = zext<?>(v6728)
   t44 = zext<?>(v6731)
   t45 = (v6720 ^ v6698)
   t46 = (v6750 * v6687)
   t47 = (v6757 ^ v6450)
   t48 = (v6787 - v6779)
   t49 = (v6797 + v6789)
   t50 = (v6799 * v6732)
   t51 = (v6807 + v6779)
   t52 = (v6825 ^ v6821)
   t53 = (v6827 * v6821)
   t54 = (v6838 >> 0x3c)
   t55 = (v6847 >> 0x20)
   t56 = (v6849 >> (zext<64>(extract<7:0>(v6840)) & 0x3f))
   t57 = (v6865 ^ v6863)
   t58 = (v6869 * v6863)
   t59 = (v6880 >> 0x3c)
   t60 = (v6889 >> 0x20)
   t61 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
   t62 = (v6856 ^ v6834)
   t63 = (v6905 * v6821)
   t64 = (v6898 ^ v6876)
   t65 = (v6916 * v6863)
   t66 = (v6923 ^ v6912)
   t67 = (v6934 ^ v6927)
   t68 = (v6958 ^ v6956)
   t69 = (v6960 * v6956)
   t70 = (v6971 >> 0x3c)
   t71 = (v6980 >> 0x20)
   t72 = (v6982 >> (zext<64>(extract<7:0>(v6973)) & 0x3f))
   t73 = (v6989 ^ v6967)
   t74 = (v6996 * v6956)
   t75 = (v7003 ^ v6912)
   t76 = (v7014 ^ v7007)
   t77 = (v7038 ^ v7036)
   t78 = (v7042 * v7036)
   t79 = (v7053 >> 0x3c)
   t80 = (v7062 >> 0x20)
   t81 = (v7064 >> (zext<64>(extract<7:0>(v7055)) & 0x3f))
   t82 = (v7071 ^ v7049)
   t83 = (v7078 * v7036)
   t84 = (v7085 ^ v6912)
   t85 = (v7096 ^ v7089)
   t86 = (v7142 - v6819)
   t87 = (v7173 | v6943)
   t88 = (v7175 | v7105)
   t89 = concat(0x0, ((v7187 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v7193)
   t91 = (v7216 ^ v7214)
   t92 = (v7218 * v7214)
   t93 = (v7229 >> 0x3c)
   t94 = (v7238 >> 0x20)
   t95 = (v7240 >> (zext<64>(extract<7:0>(v7231)) & 0x3f))
   t96 = (v7247 ^ v7225)
   t97 = (v7254 * v7214)
   t98 = (v7261 ^ v6912)
   t99 = (v7265 - v6819)
  t100 = (v7272 - v7171)
  t101 = (v7316 ^ v7312)
  t102 = (v7318 * v7312)
  t103 = (v7329 >> 0x3c)
  t104 = (v7338 >> 0x20)
  t105 = (v7340 >> (zext<64>(extract<7:0>(v7331)) & 0x3f))
  t106 = (v7354 + v7291)
  t107 = (v7347 ^ v7325)
  t108 = (v7364 * v7312)
  t109 = (v7377 ^ v7375)
  t110 = (v7379 * v7375)
  t111 = (v7390 >> 0x3c)
  t112 = (v7399 >> 0x20)
  t113 = (v7401 >> (zext<64>(extract<7:0>(v7392)) & 0x3f))
  t114 = (v7408 ^ v7386)
  t115 = (v7415 * v7375)
  t116 = (v7371 ^ v7422)
  t117 = (v7435 ^ v7433)
  t118 = (v7437 * v7433)
  t119 = (v7448 >> 0x3c)
  t120 = (v7457 >> 0x20)
  t121 = (v7459 >> (zext<64>(extract<7:0>(v7450)) & 0x3f))
  t122 = (v7473 ^ v7426)
  t123 = (v7466 ^ v7444)
  t124 = (v7482 * v7433)
  t125 = (v7489 ^ v7422)
  t126 = (v7500 ^ v7493)
  t127 = (v7502 | v7475)
  t128 = (v7518 ^ v7516)
  t129 = (v7520 * v7516)
  t130 = (v7531 >> 0x3c)
  t131 = (v7540 >> 0x20)
  t132 = (v7542 >> (zext<64>(extract<7:0>(v7533)) & 0x3f))
  t133 = (v7549 ^ v7527)
  t134 = (v7556 * v7516)
  t135 = (v7563 ^ v7422)
  t136 = (v7574 ^ v7567)
  t137 = (v7356 * v7201)
  t138 = (v7299 + v7583)
  t139 = (v7598 + v7144)
  t140 = (v7608 - v7600)
  t141 = (v7576 | v7509)
  t142 = concat(0x0, ((v7647 == 1) ? 0x1 : 0x0))
  t143 = (v7314 ^ v7680)
  t144 = (v7682 * v7680)
  t145 = (v7693 >> 0x3c)
  t146 = (v7702 >> 0x20)
  t147 = (v7704 >> (zext<64>(extract<7:0>(v7695)) & 0x3f))
  t148 = zext<?>(v7741)
  t149 = (v7711 ^ v7689)
  t150 = (v7749 * v7680)
  t151 = (v7756 ^ v7422)
  t152 = (v7778 - v6819)
  t153 = (v7780 - v7171)
  t154 = (v7788 - v7583)
  t155 = (v7796 - v7631)
  t156 = (v7812 + v7804)
  t157 = (v7600 + v2984)
  t158 = (v7822 + v7631)
  t159 = (v7838 + v7830)
  t160 = (v7814 * v7742)
  t161 = (v7848 + v7876)
  t162 = (v7910 - v7869)
  t163 = (v7922 + v7869)
  t164 = (v7934 * v7936)
  t165 = (v7938 - v7926)
  t166 = (v7942 * v7950)
  t167 = (v7960 - v7926)
  t168 = (v7956 - v7926)
  t169 = -(v7926)
  t170 = (v7992 * v7936)
  t171 = (v7994 - v7926)
  t172 = (v7926 + v7952)
  t173 = (v7964 - v7952)
  t174 = (v7972 - v7952)
  t175 = (v7984 - v7952)
  t176 = (v7998 - v7952)
  t177 = (v8006 + v8040)
  t178 = (v8016 - v8040)
  t179 = (v8024 - v8040)
  t180 = (v8032 - v8040)
  t181 = (v8052 * v7194)
  t182 = (v8044 + v8076)
  t183 = (v8060 - v8076)
  t184 = (v8068 - v8076)
  t185 = (v8080 + v8104)
  t186 = (v8096 - v8104)
  t187 = (v8116 * v7742)
  t188 = (v8124 + v8108)
  t189 = (v8167 * v8169)
  t190 = (v8171 - v8159)
  t191 = (v8175 * v7950)
  t192 = (v8183 + v8159)
  t193 = zext<?>(v8199)
  t194 = zext<?>(v8202)
  t195 = zext<?>(v8210)
  t196 = zext<?>(v8213)
  t197 = zext<?>(v8221)
  t198 = zext<?>(v8230)
  t199 = zext<?>(v8233)
  t200 = zext<?>(v8241)
  t201 = zext<?>(v8250)
  t202 = zext<?>(v8259)
  t203 = zext<?>(v8268)
  t204 = (v8276 >> 0x1d)
  t205 = zext<?>(v8285)
  t206 = zext<?>(v8288)
  t207 = (v8296 >> 0x1c)
  t208 = zext<?>(v8307)
  t209 = concat(0x0, (((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v8340)
  t211 = zext<?>(v8351)
  t212 = zext<?>(v8360)
  t213 = (v8361 << 0x1d)
  t214 = (v8269 | v8371)
  t215 = zext<?>(v8385)
  t216 = zext<?>(v8393)
  t217 = (v8401 >> 0x3a)
  t218 = (v8410 >> 0x39)
  t219 = concat(extract<63:8>(v8414), (extract<7:0>(v8414) & 0x14))
  t220 = zext<?>(v8428)
  t221 = concat(extract<63:8>(v8429), ((v8435 == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, ((((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0) & ((v8435 == 1) ? 0x1 : 0x0)))
  t223 = concat(extract<63:8>(v8429), (((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0))
  t224 = concat(extract<63:8>(v8429), ((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | ((((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0) & ((v8435 == 1) ? 0x1 : 0x0))))
  t225 = concat(extract<63:8>(v8429), (((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | ((((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0) & ((v8435 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8414) & 0x14)))
  t226 = concat(extract<63:8>(v8403), (extract<7:0>(v8403) + zext<?>(v8472)))
  t227 = (v8509 & v8378)
  t228 = concat(extract<63:8>(v8403), ((extract<7:0>(v8403) + zext<?>(v8472)) - (((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | ((((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0) & ((v8435 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8414) & 0x14))))
  t229 = concat(extract<63:8>(v8403), (((extract<7:0>(v8403) + zext<?>(v8472)) - (((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | ((((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0) & ((v8435 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8414) & 0x14))) + 0xa))
  t230 = zext<?>(v8535)
  t231 = (v8536 << 0x3a)
  t232 = (v8511 | v8538)
  t233 = (v8552 * v8545)
  t234 = (v8554 - v8187)
  t235 = (v8545 - v8187)
  t236 = (v8169 - v8187)
  t237 = (v8187 + v8568)
  t238 = (v8572 - v8568)
  t239 = (v8580 - v8568)
  t240 = (v8596 * v8612)
  t241 = (v8588 + v8614)
  t242 = (v8604 - v8614)
  t243 = (v8634 | v7618)
  t244 = (v8626 * v8636)
  t245 = (v8643 + v8618)
  t246 = (v8661 - v8665)
  t247 = (v8675 + v8667)
  t248 = (v8694 - v8665)
  t249 = (v8698 + v8687)
  t250 = (v8706 - v8714)
  t251 = (v8726 + v8718)
  t252 = (v8728 * v8612)
  t253 = (v8736 + v8714)
  t254 = (v8665 + v8740)
  t255 = -(v8740)
  t256 = (v8756 * v8647)
  t257 = (v8764 + v8748)
  t258 = (v8776 | v6936)
  t259 = (v8787 - v8412)
  t260 = (v8778 | v7016)
  t261 = concat(extract<63:8>(v8718), ((v8822 == 0) ? 0x1 : 0x0))
  t262 = concat(extract<63:8>(v8718), (((v8822 == 0) ? 0x1 : 0x0) & 0x92))
  t263 = (v8869 | v8647)
  t264 = (v8887 * v8854)
  t265 = (v8900 + v8894)
  t266 = zext<?>(v8917)
  t267 = (v8918 | v8647)
  t268 = (v8789 * v8920)
  t269 = (v8938 + v8785)
  t270 = concat(extract<63:8>(v9207), 0x0)
  t271 = (v9406 * v9408)
  t272 = (v9410 - v9365)
  t273 = (v9414 * v9422)
  t274 = (v9474 * v9408)
  t275 = (v9408 - v9365)
  t276 = (v9476 - v9365)
  t277 = (v9365 + v9424)
  t278 = (v9458 - v9424)
  t279 = (v9466 - v9424)
  t280 = (v9480 - v9424)
  t281 = (v9488 - v9424)
  t282 = (v9496 + v9538)
  t283 = (v9512 - v9538)
  t284 = (v9520 - v9538)
  t285 = (v9528 - v9538)
  t286 = (v9550 * v9574)
  t287 = (v9542 + v9576)
  t288 = (v9558 - v9576)
  t289 = (v9566 - v9576)
  t290 = (v9580 + v9604)
  t291 = (v9596 - v9604)
  t292 = (v9616 * v9624)
  t293 = (v9626 + v9608)
  t294 = (v9708 * v9422)
  t295 = (v9722 | v9574)
  t296 = (v9770 * v9422)
  t297 = (v9760 - v9778)
  t298 = (v9790 + v9782)
  t299 = (v9782 - v9800)
  t300 = (v9812 + v9804)
  t301 = (v9814 * v9738)
  t302 = (v9738 | v9729)
  t303 = (v9700 - v9716)
  t304 = (v9841 + v9833)
  t305 = (v9843 * v9826)
  t306 = (v9833 - v9851)
  t307 = (v9863 + v9855)
  t308 = (v9883 + v9716)
  t309 = (v9891 + v9851)
  t310 = (v9873 - v9909)
  t311 = (v9899 + v9909)
  t312 = (v9931 + v9929)
  t313 = (v9913 * v9624)
  t314 = (v9933 + v9941)
  t315 = (v9731 | v8647)
  t316 = (v9966 | v9985)
  t317 = (v9987 * v9977)
  t318 = (v10019 - v10017)
  t319 = (v10021 * v8920)
  t320 = (v10029 + v10017)
  t321 = (v10074 * v10076)
  t322 = (v10082 * v9985)
  t323 = (v10094 - v10090)
  t324 = (v10102 - v10090)
  t325 = (v9826 * v10112)
  t326 = (v10120 - v10128)
  t327 = (v10140 + v10132)
  t328 = (v10110 + v10128)
  t329 = (v10112 - v10128)
  t330 = (v10150 + v10166)
  t331 = (v10158 - v10166)
  t332 = (v10178 * v9624)
  t333 = (v10188 + v10170)
  t334 = (v10213 - v10215)
  t335 = (v10229 - v10215)
  t336 = (v10231 - v10225)
  t337 = (v10249 + v10247)
  t338 = (v10215 + v2984)
  t339 = (v10259 + v10225)
  t340 = (v10275 + v10267)
  t341 = (v10251 * v10186)
  t342 = (v10277 + v10285)
  t343 = (v9804 - v9822)
  t344 = (v10322 + v10314)
  t345 = (v10314 - v10332)
  t346 = (v10344 + v10336)
  t347 = (v10346 * v10186)
  t348 = (v10366 + v9778)
  t349 = (v10374 + v9800)
  t350 = (v10382 + v9822)
  t351 = (v10390 + v10332)
  t352 = (v10398 + v10354)
  t353 = (v10414 + v10406)
  t354 = (v10416 + v7891)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2050)
  t363 = extract<55:48>(v2050)
  t364 = extract<47:40>(v2050)
  t365 = extract<39:32>(v2050)
  t366 = extract<31:24>(v2050)
  t367 = extract<23:16>(v2050)
  t368 = extract<15:8>(v2050)
  t369 = extract<63:56>(v2054)
  t370 = extract<55:48>(v2054)
  t371 = extract<47:40>(v2054)
  t372 = extract<39:32>(v2054)
  t373 = extract<31:24>(v2054)
  t374 = extract<23:16>(v2054)
  t375 = extract<15:8>(v2054)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2056)
  t384 = extract<55:48>(v2056)
  t385 = extract<47:40>(v2056)
  t386 = extract<39:32>(v2056)
  t387 = extract<31:24>(v2056)
  t388 = extract<23:16>(v2056)
  t389 = extract<15:8>(v2056)
  t390 = extract<63:56>(v2051)
  t391 = extract<55:48>(v2051)
  t392 = extract<47:40>(v2051)
  t393 = extract<39:32>(v2051)
  t394 = extract<31:24>(v2051)
  t395 = extract<23:16>(v2051)
  t396 = extract<15:8>(v2051)
  t397 = extract<63:56>(v2053)
  t398 = extract<55:48>(v2053)
  t399 = extract<47:40>(v2053)
  t400 = extract<39:32>(v2053)
  t401 = extract<31:24>(v2053)
  t402 = extract<23:16>(v2053)
  t403 = extract<15:8>(v2053)
  t404 = extract<63:56>(v2055)
  t405 = extract<55:48>(v2055)
  t406 = extract<47:40>(v2055)
  t407 = extract<39:32>(v2055)
  t408 = extract<31:24>(v2055)
  t409 = extract<23:16>(v2055)
  t410 = extract<15:8>(v2055)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v2403)
  t419 = extract<55:48>(v2403)
  t420 = extract<47:40>(v2403)
  t421 = extract<39:32>(v2403)
  t422 = extract<31:24>(v2403)
  t423 = extract<23:16>(v2403)
  t424 = extract<15:8>(v2403)
  t425 = extract<63:56>(v2059)
  t426 = extract<55:48>(v2059)
  t427 = extract<47:40>(v2059)
  t428 = extract<39:32>(v2059)
  t429 = extract<31:24>(v2059)
  t430 = extract<23:16>(v2059)
  t431 = extract<15:8>(v2059)
  t432 = extract<63:56>(v2049)
  t433 = extract<55:48>(v2049)
  t434 = extract<47:40>(v2049)
  t435 = extract<39:32>(v2049)
  t436 = extract<31:24>(v2049)
  t437 = extract<23:16>(v2049)
  t438 = extract<15:8>(v2049)
  t439 = extract<63:56>(v3017)
  t440 = extract<55:48>(v3017)
  t441 = extract<47:40>(v3017)
  t442 = extract<39:32>(v3017)
  t443 = extract<31:24>(v3017)
  t444 = extract<23:16>(v3017)
  t445 = extract<15:8>(v3017)
  t446 = extract<63:56>(v3034)
  t447 = extract<55:48>(v3034)
  t448 = extract<47:40>(v3034)
  t449 = extract<39:32>(v3034)
  t450 = extract<31:24>(v3034)
  t451 = extract<23:16>(v3034)
  t452 = extract<15:8>(v3034)
  t453 = extract<63:56>(v3060)
  t454 = extract<55:48>(v3060)
  t455 = extract<47:40>(v3060)
  t456 = extract<39:32>(v3060)
  t457 = extract<31:24>(v3060)
  t458 = extract<23:16>(v3060)
  t459 = extract<15:8>(v3060)
  t460 = extract<63:56>(v3073)
  t461 = extract<55:48>(v3073)
  t462 = extract<47:40>(v3073)
  t463 = extract<39:32>(v3073)
  t464 = extract<31:24>(v3073)
  t465 = extract<23:16>(v3073)
  t466 = extract<15:8>(v3073)
  t467 = extract<63:56>(v3099)
  t468 = extract<55:48>(v3099)
  t469 = extract<47:40>(v3099)
  t470 = extract<39:32>(v3099)
  t471 = extract<31:24>(v3099)
  t472 = extract<23:16>(v3099)
  t473 = extract<15:8>(v3099)
  t474 = extract<63:56>(v3125)
  t475 = extract<55:48>(v3125)
  t476 = extract<47:40>(v3125)
  t477 = extract<39:32>(v3125)
  t478 = extract<31:24>(v3125)
  t479 = extract<23:16>(v3125)
  t480 = extract<15:8>(v3125)
  t481 = extract<63:56>(v3140)
  t482 = extract<55:48>(v3140)
  t483 = extract<47:40>(v3140)
  t484 = extract<39:32>(v3140)
  t485 = extract<31:24>(v3140)
  t486 = extract<23:16>(v3140)
  t487 = extract<15:8>(v3140)
  t488 = extract<63:56>(v3153)
  t489 = extract<55:48>(v3153)
  t490 = extract<47:40>(v3153)
  t491 = extract<39:32>(v3153)
  t492 = extract<31:24>(v3153)
  t493 = extract<23:16>(v3153)
  t494 = extract<15:8>(v3153)
  t495 = extract<63:56>(v3166)
  t496 = extract<55:48>(v3166)
  t497 = extract<47:40>(v3166)
  t498 = extract<39:32>(v3166)
  t499 = extract<31:24>(v3166)
  t500 = extract<23:16>(v3166)
  t501 = extract<15:8>(v3166)
  t502 = extract<63:56>(v3179)
  t503 = extract<55:48>(v3179)
  t504 = extract<47:40>(v3179)
  t505 = extract<39:32>(v3179)
  t506 = extract<31:24>(v3179)
  t507 = extract<23:16>(v3179)
  t508 = extract<15:8>(v3179)
  t509 = extract<63:56>(v3138)
  t510 = extract<55:48>(v3138)
  t511 = extract<47:40>(v3138)
  t512 = extract<39:32>(v3138)
  t513 = extract<31:24>(v3138)
  t514 = extract<23:16>(v3138)
  t515 = extract<15:8>(v3138)
  t516 = extract<63:56>(v3630)
  t517 = extract<55:48>(v3630)
  t518 = extract<47:40>(v3630)
  t519 = extract<39:32>(v3630)
  t520 = extract<31:24>(v3630)
  t521 = extract<23:16>(v3630)
  t522 = extract<15:8>(v3630)
  t523 = extract<63:56>(v3694)
  t524 = extract<55:48>(v3694)
  t525 = extract<47:40>(v3694)
  t526 = extract<39:32>(v3694)
  t527 = extract<31:24>(v3694)
  t528 = extract<23:16>(v3694)
  t529 = extract<15:8>(v3694)
  t530 = (v6659 - v6666)
  t531 = (((v6597 == 1) ? 0x1 : 0x0) & 0x1)
  t532 = zext<?>(v6727)
  t533 = (extract<31:0>(v6685) & v6728)
  t534 = extract<63:56>(v6732)
  t535 = extract<55:48>(v6732)
  t536 = extract<47:40>(v6732)
  t537 = extract<39:32>(v6732)
  t538 = extract<31:24>(v6731)
  t539 = extract<23:16>(v6731)
  t540 = extract<15:8>(v6731)
  t541 = extract<63:56>(v6761)
  t542 = extract<55:48>(v6761)
  t543 = extract<47:40>(v6761)
  t544 = extract<39:32>(v6761)
  t545 = extract<31:24>(v6761)
  t546 = extract<23:16>(v6761)
  t547 = extract<15:8>(v6761)
  t548 = extract<63:56>(v6936)
  t549 = extract<55:48>(v6936)
  t550 = extract<47:40>(v6936)
  t551 = extract<39:32>(v6936)
  t552 = extract<31:24>(v6936)
  t553 = extract<23:16>(v6936)
  t554 = extract<15:8>(v6936)
  t555 = extract<63:56>(v7016)
  t556 = extract<55:48>(v7016)
  t557 = extract<47:40>(v7016)
  t558 = extract<39:32>(v7016)
  t559 = extract<31:24>(v7016)
  t560 = extract<23:16>(v7016)
  t561 = extract<15:8>(v7016)
  t562 = extract<63:56>(v7098)
  t563 = extract<55:48>(v7098)
  t564 = extract<47:40>(v7098)
  t565 = extract<39:32>(v7098)
  t566 = extract<31:24>(v7098)
  t567 = extract<23:16>(v7098)
  t568 = extract<15:8>(v7098)
  t569 = (extract<31:0>(v7191) & 0x1)
  t570 = extract<63:56>(v7194)
  t571 = extract<55:48>(v7194)
  t572 = extract<47:40>(v7194)
  t573 = extract<39:32>(v7194)
  t574 = extract<31:24>(v7193)
  t575 = extract<23:16>(v7193)
  t576 = extract<15:8>(v7193)
  t577 = extract<63:56>(v6819)
  t578 = extract<55:48>(v6819)
  t579 = extract<47:40>(v6819)
  t580 = extract<39:32>(v6819)
  t581 = extract<31:24>(v6819)
  t582 = extract<23:16>(v6819)
  t583 = extract<15:8>(v6819)
  t584 = extract<63:56>(v7171)
  t585 = extract<55:48>(v7171)
  t586 = extract<47:40>(v7171)
  t587 = extract<39:32>(v7171)
  t588 = extract<31:24>(v7171)
  t589 = extract<23:16>(v7171)
  t590 = extract<15:8>(v7171)
  t591 = (extract<31:0>(v7678) & 0x1)
  t592 = extract<63:56>(v7760)
  t593 = extract<55:48>(v7760)
  t594 = extract<47:40>(v7760)
  t595 = extract<39:32>(v7760)
  t596 = extract<31:24>(v7760)
  t597 = extract<23:16>(v7760)
  t598 = extract<15:8>(v7760)
  t599 = extract<63:56>(v7742)
  t600 = extract<55:48>(v7742)
  t601 = extract<47:40>(v7742)
  t602 = extract<39:32>(v7742)
  t603 = extract<31:24>(v7741)
  t604 = extract<23:16>(v7741)
  t605 = extract<15:8>(v7741)
  t606 = extract<63:56>(v7891)
  t607 = extract<55:48>(v7891)
  t608 = extract<47:40>(v7891)
  t609 = extract<39:32>(v7891)
  t610 = extract<31:24>(v7891)
  t611 = extract<23:16>(v7891)
  t612 = extract<15:8>(v7891)
  t613 = extract<63:56>(v8128)
  t614 = extract<55:48>(v8128)
  t615 = extract<47:40>(v8128)
  t616 = extract<39:32>(v8128)
  t617 = extract<31:24>(v8128)
  t618 = extract<23:16>(v8128)
  t619 = extract<15:8>(v8128)
  t620 = extract<31:0>(v8197)
  t621 = (v8199 & 0x1fffffff)
  t622 = (v8210 & 0x2844475)
  t623 = (v8213 + v8213)
  t624 = extract<31:0>((0x12844475 + v8197))
  t625 = (v8230 & 0x1fffffff)
  t626 = -(v8221)
  t627 = (v8241 + extract<31:0>(v8197))
  t628 = (v8250 + 0x12844475)
  t629 = (v8259 & 0x1fffffff)
  t630 = extract<31:0>(v8278)
  t631 = (v8285 & 0x1fffffff)
  t632 = (extract<31:0>(v8300) & 0x49002f9)
  t633 = (v8268 - v8233)
  t634 = (v8233 - v8202)
  t635 = ((extract<31:0>(v8278) + 0x248017c) + zext<?>(v8334))
  t636 = (v8340 - v8307)
  t637 = (v8351 - extract<31:0>(v8330))
  t638 = (v8360 & 0x1fffffff)
  t639 = (v8340 & 0x1fffffff)
  t640 = (v8307 + extract<31:0>(v8330))
  t641 = (v8385 - v8393)
  t642 = (v8393 - v8288)
  t643 = (((extract<7:0>(v8403) + zext<?>(v8472)) - (((((~(v8448) & ~(v8452)) == 1) ? 0x1 : 0x0) | ((((~(v8324) & ~(v8328)) == 1) ? 0x1 : 0x0) & ((v8435 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8414) & 0x14))) + 0xa)
  t644 = zext<?>(v8534)
  t645 = extract<63:56>(v8647)
  t646 = extract<55:48>(v8647)
  t647 = extract<47:40>(v8647)
  t648 = extract<39:32>(v8647)
  t649 = extract<31:24>(v8647)
  t650 = extract<23:16>(v8647)
  t651 = extract<15:8>(v8647)
  t652 = (((v8822 == 0) ? 0x1 : 0x0) & 0x92)
  t653 = zext<?>(v8916)
  t654 = extract<63:56>(v8920)
  t655 = extract<55:48>(v8920)
  t656 = extract<47:40>(v8920)
  t657 = extract<39:32>(v8920)
  t658 = extract<31:24>(v8920)
  t659 = extract<23:16>(v8920)
  t660 = extract<15:8>(v8920)
  t661 = extract<63:56>(v9194)
  t662 = extract<55:48>(v9194)
  t663 = extract<47:40>(v9194)
  t664 = extract<39:32>(v9194)
  t665 = extract<31:24>(v9194)
  t666 = extract<23:16>(v9194)
  t667 = extract<15:8>(v9194)
  t668 = extract<63:56>(v9207)
  t669 = extract<55:48>(v9207)
  t670 = extract<47:40>(v9207)
  t671 = extract<39:32>(v9207)
  t672 = extract<31:24>(v9207)
  t673 = extract<23:16>(v9207)
  t674 = extract<15:8>(v9207)
  t675 = extract<63:56>(v8649)
  t676 = extract<55:48>(v8649)
  t677 = extract<47:40>(v8649)
  t678 = extract<39:32>(v8649)
  t679 = extract<31:24>(v8649)
  t680 = extract<23:16>(v8649)
  t681 = extract<15:8>(v8649)
  t682 = extract<63:56>(v8768)
  t683 = extract<55:48>(v8768)
  t684 = extract<47:40>(v8768)
  t685 = extract<39:32>(v8768)
  t686 = extract<31:24>(v8768)
  t687 = extract<23:16>(v8768)
  t688 = extract<15:8>(v8768)
  t689 = extract<63:56>(v8942)
  t690 = extract<55:48>(v8942)
  t691 = extract<47:40>(v8942)
  t692 = extract<39:32>(v8942)
  t693 = extract<31:24>(v8942)
  t694 = extract<23:16>(v8942)
  t695 = extract<15:8>(v8942)
  t696 = extract<63:56>(v8908)
  t697 = extract<55:48>(v8908)
  t698 = extract<47:40>(v8908)
  t699 = extract<39:32>(v8908)
  t700 = extract<31:24>(v8908)
  t701 = extract<23:16>(v8908)
  t702 = extract<15:8>(v8908)
  t703 = extract<63:56>(v9630)
  t704 = extract<55:48>(v9630)
  t705 = extract<47:40>(v9630)
  t706 = extract<39:32>(v9630)
  t707 = extract<31:24>(v9630)
  t708 = extract<23:16>(v9630)
  t709 = extract<15:8>(v9630)
  t710 = extract<63:56>(v9945)
  t711 = extract<55:48>(v9945)
  t712 = extract<47:40>(v9945)
  t713 = extract<39:32>(v9945)
  t714 = extract<31:24>(v9945)
  t715 = extract<23:16>(v9945)
  t716 = extract<15:8>(v9945)
  t717 = extract<63:56>(v9998)
  t718 = extract<55:48>(v9998)
  t719 = extract<47:40>(v9998)
  t720 = extract<39:32>(v9998)
  t721 = extract<31:24>(v9998)
  t722 = extract<23:16>(v9998)
  t723 = extract<15:8>(v9998)
  t724 = extract<63:56>(v10033)
  t725 = extract<55:48>(v10033)
  t726 = extract<47:40>(v10033)
  t727 = extract<39:32>(v10033)
  t728 = extract<31:24>(v10033)
  t729 = extract<23:16>(v10033)
  t730 = extract<15:8>(v10033)
  t731 = extract<63:56>(v10192)
  t732 = extract<55:48>(v10192)
  t733 = extract<47:40>(v10192)
  t734 = extract<39:32>(v10192)
  t735 = extract<31:24>(v10192)
  t736 = extract<23:16>(v10192)
  t737 = extract<15:8>(v10192)
  t738 = extract<63:56>(v10289)
  t739 = extract<55:48>(v10289)
  t740 = extract<47:40>(v10289)
  t741 = extract<39:32>(v10289)
  t742 = extract<31:24>(v10289)
  t743 = extract<23:16>(v10289)
  t744 = extract<15:8>(v10289)
  t745 = extract<7:0>(v10492)
  t746 = (0x2 * extract<7:0>(v10492))
  t747 = (0x3 * extract<7:0>(v10492))
  t748 = (0x4 * extract<7:0>(v10492))
  t749 = (0x5 * extract<7:0>(v10492))
  t750 = (0x6 * extract<7:0>(v10492))
  t751 = (0x7 * extract<7:0>(v10492))
  t752 = (0x8 * extract<7:0>(v10492))
  t753 = (0x9 * extract<7:0>(v10492))
  t754 = (0xa * extract<7:0>(v10492))
  t755 = (0xb * extract<7:0>(v10492))
  t756 = (0xc * extract<7:0>(v10492))
  t757 = (0xd * extract<7:0>(v10492))
  t758 = (0xe * extract<7:0>(v10492))
  t759 = (0xf * extract<7:0>(v10492))
  t760 = (0x10 * extract<7:0>(v10492))
  t761 = (0x11 * extract<7:0>(v10492))
  t762 = (0x12 * extract<7:0>(v10492))
  t763 = (0x13 * extract<7:0>(v10492))
  t764 = (0x14 * extract<7:0>(v10492))
  t765 = (0x15 * extract<7:0>(v10492))
  t766 = (0x16 * extract<7:0>(v10492))
  t767 = (0x17 * extract<7:0>(v10492))
  t768 = (0x18 * extract<7:0>(v10492))
  t769 = (0x19 * extract<7:0>(v10492))
  t770 = (0x1a * extract<7:0>(v10492))
  t771 = (0x1b * extract<7:0>(v10492))
  t772 = (0x1c * extract<7:0>(v10492))
  t773 = (0x1d * extract<7:0>(v10492))
  t774 = (0x1e * extract<7:0>(v10492))
  t775 = (0x1f * extract<7:0>(v10492))
  t776 = (0x20 * extract<7:0>(v10492))
  t777 = (0x21 * extract<7:0>(v10492))
  t778 = (0x22 * extract<7:0>(v10492))
  t779 = (0x23 * extract<7:0>(v10492))
  t780 = (0x24 * extract<7:0>(v10492))
  t781 = (0x25 * extract<7:0>(v10492))
  t782 = (0x26 * extract<7:0>(v10492))
  t783 = (0x27 * extract<7:0>(v10492))
  t784 = (0x28 * extract<7:0>(v10492))
  t785 = (0x29 * extract<7:0>(v10492))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14184eec9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404e3f05: mov rbp, rsp
    rbp = v2770;

    // 0x1404e3f0f: mov r11, r12
    r11 = v2673;

    // 0x1404e3f16: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1404e3f8a: mov rdx, rcx
    rdx = v2928;

    // 0x1404e3f91: mov rax, qword ptr [r11 + 0xa8]
    rax = v2315;

    // 0x1404e3faf: mov rdi, r13
    rdi = v2956;

    // 0x1404e3fc2: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x1404e3fcc: imul r8, rdx
    r8 = v2976;

    // 0x1404e3fd6: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x1404e3ff1: mov rdx, qword ptr [r11 + 0x30]
    rdx = v2050;

    // 0x1404e4004: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x1404e400f: mov r8, qword ptr [r11 + 0x88]
    r8 = v2058;

    // 0x1404e401d: mov rsi, qword ptr [r11 + 0xc0]
    rsi = v2390;

    // 0x1404e402b: mov rdi, qword ptr [r11 + 0xe8]
    rdi = v2051;

    // 0x1404e4039: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x1404e4044: mov rsi, qword ptr [r11 + 0xf8]
    rsi = v2053;

    // 0x1404e4052: mov r10, qword ptr [r11 + 0x100]
    r10 = v2055;

    // 0x1404e4059: mov rdi, qword ptr [r11 + 0x120]
    rdi = v2057;

    // 0x1404e4064: mov rdi, qword ptr [r11 + 0x150]
    rdi = v2403;

    // 0x1404e406f: mov r15, qword ptr [r11 + 0x158]
    r15 = v2059;

    // 0x1404e407d: mov rdi, qword ptr [r11 + 0x170]
    rdi = v2049;

    // 0x1404e40a6: mov rcx, r13
    rcx = v2956;

    // 0x1404e40b9: or r9, r14
    r9 = v2898;

    // 0x1404e40bc: imul rbx, r9
    rbx = v3217;

    // 0x1404e40c0: mov rcx, r9
    rcx = v3225;

    // 0x1404e40e4: mov r11, r13
    r11 = v2956;

    // 0x1404e40f7: imul rbx, r9
    rbx = v3288;

    // 0x1404e411c: mov r11, r13
    r11 = v2956;

    // 0x1404e412f: imul rbx, r9
    rbx = v3350;

    // 0x1404e4154: mov r11, r13
    r11 = v2956;

    // 0x1404e4167: imul rbx, r9
    rbx = v3412;

    // 0x1404e417b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3047;

    // 0x1404e4190: mov r10, r13
    r10 = v2956;

    // 0x1404e41a3: imul r11, rcx
    r11 = v3476;

    // 0x1404e41c8: mov r10, r13
    r10 = v2956;

    // 0x1404e41db: imul r11, rcx
    r11 = v3538;

    // 0x1404e4200: mov r10, r13
    r10 = v2956;

    // 0x1404e4213: imul r11, rcx
    r11 = v3600;

    // 0x1404e4227: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3140;

    // 0x1404e423c: mov r10, r13
    r10 = v2956;

    // 0x1404e424f: imul r11, rcx
    r11 = v3664;

    // 0x1404e4263: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3153;

    // 0x1404e4278: mov r9, r13
    r9 = v2956;

    // 0x1404e428b: imul r10, rcx
    r10 = v3728;

    // 0x1404e42b1: mov r9, r13
    r9 = v2956;

    // 0x1404e42c4: imul r10, rcx
    r10 = v3798;

    // 0x1404e42ee: mov r9, r13
    r9 = v2956;

    // 0x1404e432b: imul r10, rcx
    r10 = v3879;

    // 0x1404e4340: mov r9, r13
    r9 = v2956;

    // 0x1404e4360: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3086;

    // 0x1404e4367: mov r10, r15
    r10 = v3977;

    // 0x1404e4377: mov r9, r8
    r9 = v3960;

    // 0x1404e437a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2928;

    // 0x1404e437e: imul r9, rsi
    r9 = v4008;

    // 0x1404e439e: mov rax, qword ptr [rbp - 0x18]
    rax = v2838;

    // 0x1404e43a2: imul r14, rax
    r14 = v4034;

    // 0x1404e43ac: mov r10, qword ptr [rbp - 0x38]
    r10 = v2898;

    // 0x1404e43b0: imul r8, r10
    r8 = v4072;

    // 0x1404e43b7: sub r11, rdi
    r11 = v3897;

    // 0x1404e43ba: imul r11, rax
    r11 = v4102;

    // 0x1404e43be: add r11, rdi
    r11 = v4110;

    // 0x1404e43d8: mov rdi, rcx
    rdi = v4133;

    // 0x1404e43eb: mov rdi, rsi
    rdi = v4010;

    // 0x1404e43ee: imul r8, rsi
    r8 = v4153;

    // 0x1404e4419: imul r8, rsi
    r8 = v4213;

    // 0x1404e4430: mov rsi, r13
    rsi = v2956;

    // 0x1404e4443: mov rcx, rax
    rcx = v4066;

    // 0x1404e444f: imul r8, r15
    r8 = v4262;

    // 0x1404e4453: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2943;

    // 0x1404e448e: imul rax, rdi
    rax = v4344;

    // 0x1404e4495: mov rsi, r13
    rsi = v2956;

    // 0x1404e44a8: imul r8, rcx
    r8 = v4376;

    // 0x1404e44ac: mov rdi, rcx
    rdi = v4270;

    // 0x1404e44d5: imul r9, r10
    r9 = v4417;

    // 0x1404e44ed: mov rsi, r13
    rsi = v2956;

    // 0x1404e4500: imul r8, r15
    r8 = v4485;

    // 0x1404e4504: mov rax, rdx
    rax = v4287;

    // 0x1404e4521: mov rdx, r13
    rdx = v2956;

    // 0x1404e4534: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3236;

    // 0x1404e4538: imul rsi, rcx
    rsi = v4547;

    // 0x1404e453f: mov r8, rax
    r8 = v4497;

    // 0x1404e4594: mov rdx, r13
    rdx = v2956;

    // 0x1404e45a7: imul rsi, rcx
    rsi = v4691;

    // 0x1404e45d5: imul rax, rcx
    rax = v4749;

    // 0x1404e45ea: mov rsi, r8
    rsi = v4569;

    // 0x1404e4621: mov r13, qword ptr [rbp - 0x10]
    r13 = v2928;

    // 0x1404e4625: imul rdx, r13
    rdx = v4831;

    // 0x1404e4649: imul rcx, rdi
    rcx = v4872;

    // 0x1404e4673: mov r9, rdx
    r9 = v4927;

    // 0x1404e4676: imul r8, r10
    r8 = v4911;

    // 0x1404e467a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3112;

    // 0x1404e467e: mov rcx, rdi
    rcx = v4941;

    // 0x1404e468f: mov rax, rcx
    rax = v4945;

    // 0x1404e4695: mov rsi, rax
    rsi = v4956;

    // 0x1404e46d8: add rax, rsi
    rax = v4961;

    // 0x1404e46e7: lea rcx, [rax + rsi]
    rcx = v5046;

    // 0x1404e46ee: add rsi, rsi
    rsi = v5050;

    // 0x1404e46f1: mov r10, rcx
    r10 = v5048;

    // 0x1404e46f4: sub rcx, rsi
    rcx = v5048;

    // 0x1404e46f7: mov rsi, rax
    rsi = v5030;

    // 0x1404e470d: mov r8, rax
    r8 = v5030;

    // 0x1404e4748: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4175;

    // 0x1404e474c: mov rax, qword ptr [rax + rdi]
    rax = v4114;

    // 0x1404e4761: mov rax, qword ptr [rax + r14]
    rax = v4114;

    // 0x1404e477f: mov rcx, r15
    rcx = v5012;

    // 0x1404e479e: imul r15, r13
    r15 = v5294;

    // 0x1404e47c2: mov rdi, rcx
    rdi = v5327;

    // 0x1404e47ca: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3112;

    // 0x1404e47ce: mov rsi, rcx
    rsi = v5339;

    // 0x1404e47e2: mov rax, r13
    rax = v5364;

    // 0x1404e47f0: mov r11, rdx
    r11 = v5377;

    // 0x1404e47fe: add r11, r12
    r11 = v5390;

    // 0x1404e4801: mov r8, r11
    r8 = v5394;

    // 0x1404e4804: add r11, rax
    r11 = v5370;

    // 0x1404e4807: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5335;

    // 0x1404e486e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3112;

    // 0x1404e4881: mov rdx, rax
    rdx = v5436;

    // 0x1404e48a2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4297;

    // 0x1404e48ec: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2805;

    // 0x1404e494f: mov rax, qword ptr [rbp - 0x60]
    rax = v5412;

    // 0x1404e4969: imul r9, qword ptr [rbp - 0x38]
    r9 = v5965;

    // 0x1404e4982: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5209;

    // 0x1404e4989: mov rsi, r9
    rsi = v5998;

    // 0x1404e4993: mov rcx, rsi
    rcx = v6009;

    // 0x1404e499a: mov rdx, rsi
    rdx = v6009;

    // 0x1404e49b1: mov r8, r9
    r8 = v5998;

    // 0x1404e49bb: mov rcx, r8
    rcx = v6056;

    // 0x1404e49c2: mov rsi, r8
    rsi = v6056;

    // 0x1404e49e4: mov r8, r9
    r8 = v5998;

    // 0x1404e49e7: mov r10, r9
    r10 = v5998;

    // 0x1404e49f1: mov rcx, r8
    rcx = v6120;

    // 0x1404e49f8: mov r9, r8
    r9 = v6120;

    // 0x1404e4a30: mov r8, r10
    r8 = v6111;

    // 0x1404e4a3a: mov rcx, r8
    rcx = v6197;

    // 0x1404e4a41: mov r9, r8
    r9 = v6197;

    // 0x1404e4a75: mov r8, r10
    r8 = v6111;

    // 0x1404e4a7f: mov rcx, r8
    rcx = v6280;

    // 0x1404e4a86: mov r9, r8
    r9 = v6280;

    // 0x1404e4ab1: mov r11, rcx
    r11 = v6341;

    // 0x1404e4ac2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3166;

    // 0x1404e4ac9: mov rdi, r10
    rdi = v6363;

    // 0x1404e4acc: xor rdi, rsi
    rdi = t1;

    // 0x1404e4acf: imul rdi, rsi
    rdi = t2;

    // 0x1404e4ad3: mov rcx, rdi
    rcx = v6374;

    // 0x1404e4ad6: shr rcx, 0x3c
    rcx = t3;

    // 0x1404e4ada: mov rdx, rdi
    rdx = v6374;

    // 0x1404e4add: shr rdx, 0x20
    rdx = t4;

    // 0x1404e4ae1: shr rdx, cl
    rdx = t5;

    // 0x1404e4ae4: xor rdx, rdi
    rdx = t6;

    // 0x1404e4af1: mov r9, r10
    r9 = v6363;

    // 0x1404e4af4: xor r9, r8
    r9 = t7;

    // 0x1404e4af7: imul r9, r8
    r9 = t8;

    // 0x1404e4afb: mov rcx, r9
    rcx = v6421;

    // 0x1404e4afe: shr rcx, 0x3c
    rcx = t9;

    // 0x1404e4b02: mov rdi, r9
    rdi = v6421;

    // 0x1404e4b05: shr rdi, 0x20
    rdi = t10;

    // 0x1404e4b09: shr rdi, cl
    rdi = t11;

    // 0x1404e4b0c: imul rdx, rsi
    rdx = t12;

    // 0x1404e4b10: xor rdi, r9
    rdi = t13;

    // 0x1404e4b13: imul rdi, r8
    rdi = t14;

    // 0x1404e4b17: xor rdi, rdx
    rdi = t15;

    // 0x1404e4b24: mov r8, r10
    r8 = v6363;

    // 0x1404e4b27: xor r8, rsi
    r8 = t16;

    // 0x1404e4b2a: imul r8, rsi
    r8 = t17;

    // 0x1404e4b2e: mov rcx, r8
    rcx = v6483;

    // 0x1404e4b31: shr rcx, 0x3c
    rcx = t18;

    // 0x1404e4b35: mov r9, r8
    r9 = v6483;

    // 0x1404e4b38: shr r9, 0x20
    r9 = t19;

    // 0x1404e4b3c: shr r9, cl
    r9 = t20;

    // 0x1404e4b49: xor rcx, rdi
    rcx = t21;

    // 0x1404e4b4c: xor r9, r8
    r9 = t22;

    // 0x1404e4b4f: imul r9, rsi
    r9 = t23;

    // 0x1404e4b53: xor r9, rdx
    r9 = t24;

    // 0x1404e4b60: xor rdi, r9
    rdi = t25;

    // 0x1404e4b67: mov r11, qword ptr [rbp - 0x10]
    r11 = v2928;

    // 0x1404e4b6e: mov r15, r12
    r15 = v5768;

    // 0x1404e4b7e: sub rsi, rax
    rsi = v6565;

    // 0x1404e4b89: imul rsi, r8
    rsi = v6567;

    // 0x1404e4b8d: or rdi, rcx
    rdi = t26;

    // 0x1404e4b90: sete bl
    rbx = t27;

    // 0x1404e4b9d: mov r8, r10
    r8 = v6363;

    // 0x1404e4ba0: xor r8, rdi
    r8 = t28;

    // 0x1404e4ba3: imul r8, rdi
    r8 = t29;

    // 0x1404e4ba7: mov rcx, r8
    rcx = v6612;

    // 0x1404e4baa: shr rcx, 0x3c
    rcx = t30;

    // 0x1404e4bae: mov r9, r8
    r9 = v6612;

    // 0x1404e4bb1: shr r9, 0x20
    r9 = t31;

    // 0x1404e4bb5: shr r9, cl
    r9 = t32;

    // 0x1404e4bb8: and bl, r11b
    rbx = t33;

    // 0x1404e4bbb: xor r9, r8
    r9 = t34;

    // 0x1404e4bbe: imul r9, rdi
    r9 = t35;

    // 0x1404e4bc2: xor r9, rdx
    r9 = t36;

    // 0x1404e4bd4: sete dil
    rdi = t37;

    // 0x1404e4bd8: mov r11, rdi
    r11 = v6683;

    // 0x1404e4be5: mov r8, r10
    r8 = v6363;

    // 0x1404e4be8: xor r8, rdi
    r8 = t38;

    // 0x1404e4beb: imul r8, rdi
    r8 = t39;

    // 0x1404e4bef: mov rcx, r8
    rcx = v6698;

    // 0x1404e4bf2: shr rcx, 0x3c
    rcx = t40;

    // 0x1404e4bf6: mov r9, r8
    r9 = v6698;

    // 0x1404e4bf9: shr r9, 0x20
    r9 = t41;

    // 0x1404e4bfd: shr r9, cl
    r9 = t42;

    // 0x1404e4c00: movzx ecx, bl
    rcx = t43;

    // 0x1404e4c03: and r11d, ecx
    r11 = t44;

    // 0x1404e4c0a: xor r9, r8
    r9 = t45;

    // 0x1404e4c0d: imul r9, rdi
    r9 = t46;

    // 0x1404e4c11: xor r9, rdx
    r9 = t47;

    // 0x1404e4c1b: add rsi, rax
    rsi = v6588;

    // 0x1404e4c1e: mov rax, r9
    rax = v6761;

    // 0x1404e4c21: sub rax, rsi
    rax = t48;

    // 0x1404e4c2e: add rcx, rax
    rcx = t49;

    // 0x1404e4c31: imul rcx, r11
    rcx = t50;

    // 0x1404e4c35: add rcx, rsi
    rcx = t51;

    // 0x1404e4c38: mov rbx, rcx
    rbx = v6811;

    // 0x1404e4c45: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3017;

    // 0x1404e4c4c: mov rsi, r10
    rsi = v6823;

    // 0x1404e4c4f: xor rsi, rdx
    rsi = t52;

    // 0x1404e4c52: imul rsi, rdx
    rsi = t53;

    // 0x1404e4c56: mov rcx, rsi
    rcx = v6834;

    // 0x1404e4c59: shr rcx, 0x3c
    rcx = t54;

    // 0x1404e4c5d: mov rax, rsi
    rax = v6834;

    // 0x1404e4c60: shr rax, 0x20
    rax = t55;

    // 0x1404e4c64: shr rax, cl
    rax = t56;

    // 0x1404e4c71: mov r9, r10
    r9 = v6823;

    // 0x1404e4c74: mov r11, r10
    r11 = v6823;

    // 0x1404e4c77: xor r9, rdi
    r9 = t57;

    // 0x1404e4c7a: imul r9, rdi
    r9 = t58;

    // 0x1404e4c7e: mov rcx, r9
    rcx = v6876;

    // 0x1404e4c81: shr rcx, 0x3c
    rcx = t59;

    // 0x1404e4c85: mov r10, r9
    r10 = v6876;

    // 0x1404e4c88: shr r10, 0x20
    r10 = t60;

    // 0x1404e4c8c: shr r10, cl
    r10 = t61;

    // 0x1404e4c8f: xor rax, rsi
    rax = t62;

    // 0x1404e4c92: imul rax, rdx
    rax = t63;

    // 0x1404e4c96: xor r10, r9
    r10 = t64;

    // 0x1404e4c99: imul r10, rdi
    r10 = t65;

    // 0x1404e4c9d: xor r10, rax
    r10 = t66;

    // 0x1404e4caa: xor rcx, r10
    rcx = t67;

    // 0x1404e4cad: mov r8, rcx
    r8 = v6936;

    // 0x1404e4cc1: mov rsi, r11
    rsi = v6867;

    // 0x1404e4cc4: xor rsi, rdx
    rsi = t68;

    // 0x1404e4cc7: imul rsi, rdx
    rsi = t69;

    // 0x1404e4ccb: mov rcx, rsi
    rcx = v6967;

    // 0x1404e4cce: shr rcx, 0x3c
    rcx = t70;

    // 0x1404e4cd2: mov rdi, rsi
    rdi = v6967;

    // 0x1404e4cd5: shr rdi, 0x20
    rdi = t71;

    // 0x1404e4cd9: shr rdi, cl
    rdi = t72;

    // 0x1404e4cdc: xor rdi, rsi
    rdi = t73;

    // 0x1404e4cdf: imul rdi, rdx
    rdi = t74;

    // 0x1404e4ce3: xor rdi, rax
    rdi = t75;

    // 0x1404e4cf0: xor rcx, rdi
    rcx = t76;

    // 0x1404e4cf3: mov r9, rcx
    r9 = v7016;

    // 0x1404e4d07: mov rsi, r11
    rsi = v6867;

    // 0x1404e4d0a: mov r10, r11
    r10 = v6867;

    // 0x1404e4d0d: xor rsi, rdx
    rsi = t77;

    // 0x1404e4d10: imul rsi, rdx
    rsi = t78;

    // 0x1404e4d14: mov rcx, rsi
    rcx = v7049;

    // 0x1404e4d17: shr rcx, 0x3c
    rcx = t79;

    // 0x1404e4d1b: mov rdi, rsi
    rdi = v7049;

    // 0x1404e4d1e: shr rdi, 0x20
    rdi = t80;

    // 0x1404e4d22: shr rdi, cl
    rdi = t81;

    // 0x1404e4d25: xor rdi, rsi
    rdi = t82;

    // 0x1404e4d28: imul rdi, rdx
    rdi = t83;

    // 0x1404e4d2c: xor rdi, rax
    rdi = t84;

    // 0x1404e4d39: xor rcx, rdi
    rcx = t85;

    // 0x1404e4d3c: mov rdi, rcx
    rdi = v7098;

    // 0x1404e4d52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2838;

    // 0x1404e4d63: mov rdx, rbx
    rdx = v6819;

    // 0x1404e4d66: sub r11, rbx
    r11 = t86;

    // 0x1404e4d70: imul r11, rcx
    r11 = v7146;

    // 0x1404e4d74: mov r14, r11
    r14 = v7167;

    // 0x1404e4d77: mov rcx, r9
    rcx = v7023;

    // 0x1404e4d7a: or rcx, r8
    rcx = t87;

    // 0x1404e4d7d: or rcx, rdi
    rcx = t88;

    // 0x1404e4d85: sete cl
    rcx = t89;

    // 0x1404e4d88: and ecx, esi
    rcx = t90;

    // 0x1404e4d8a: mov r11, rcx
    r11 = v7194;

    // 0x1404e4d9b: mov r9, r10
    r9 = v7040;

    // 0x1404e4d9e: xor r9, rdi
    r9 = t91;

    // 0x1404e4da1: imul r9, rdi
    r9 = t92;

    // 0x1404e4da5: mov rcx, r9
    rcx = v7225;

    // 0x1404e4da8: shr rcx, 0x3c
    rcx = t93;

    // 0x1404e4dac: mov rsi, r9
    rsi = v7225;

    // 0x1404e4daf: shr rsi, 0x20
    rsi = t94;

    // 0x1404e4db3: shr rsi, cl
    rsi = t95;

    // 0x1404e4db6: xor rsi, r9
    rsi = t96;

    // 0x1404e4db9: imul rsi, rdi
    rsi = t97;

    // 0x1404e4dbd: xor rsi, rax
    rsi = t98;

    // 0x1404e4dc0: sub rsi, rbx
    rsi = t99;

    // 0x1404e4dca: sub rsi, r14
    rsi = t100;

    // 0x1404e4dcd: mov rax, r14
    rax = v7171;

    // 0x1404e4de1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3073;

    // 0x1404e4de8: mov r10, r14
    r10 = v7314;

    // 0x1404e4deb: xor r10, r9
    r10 = t101;

    // 0x1404e4dee: imul r10, r9
    r10 = t102;

    // 0x1404e4df2: mov rcx, r10
    rcx = v7325;

    // 0x1404e4df5: shr rcx, 0x3c
    rcx = t103;

    // 0x1404e4df9: mov rdi, r10
    rdi = v7325;

    // 0x1404e4dfc: shr rdi, 0x20
    rdi = t104;

    // 0x1404e4e00: shr rdi, cl
    rdi = t105;

    // 0x1404e4e0d: add r8, rsi
    r8 = t106;

    // 0x1404e4e10: xor rdi, r10
    rdi = t107;

    // 0x1404e4e13: imul rdi, r9
    rdi = t108;

    // 0x1404e4e21: mov r9, r14
    r9 = v7314;

    // 0x1404e4e24: xor r9, rsi
    r9 = t109;

    // 0x1404e4e27: imul r9, rsi
    r9 = t110;

    // 0x1404e4e2b: mov rcx, r9
    rcx = v7386;

    // 0x1404e4e2e: shr rcx, 0x3c
    rcx = t111;

    // 0x1404e4e32: mov r13, r9
    r13 = v7386;

    // 0x1404e4e35: shr r13, 0x20
    r13 = t112;

    // 0x1404e4e39: shr r13, cl
    r13 = t113;

    // 0x1404e4e3c: xor r13, r9
    r13 = t114;

    // 0x1404e4e3f: imul r13, rsi
    r13 = t115;

    // 0x1404e4e43: xor rdi, r13
    rdi = t116;

    // 0x1404e4e50: mov r9, r14
    r9 = v7314;

    // 0x1404e4e53: xor r9, rsi
    r9 = t117;

    // 0x1404e4e56: imul r9, rsi
    r9 = t118;

    // 0x1404e4e5a: mov rcx, r9
    rcx = v7444;

    // 0x1404e4e5d: shr rcx, 0x3c
    rcx = t119;

    // 0x1404e4e61: mov r10, r9
    r10 = v7444;

    // 0x1404e4e64: shr r10, 0x20
    r10 = t120;

    // 0x1404e4e68: shr r10, cl
    r10 = t121;

    // 0x1404e4e75: xor rcx, rdi
    rcx = t122;

    // 0x1404e4e78: xor r10, r9
    r10 = t123;

    // 0x1404e4e7b: imul r10, rsi
    r10 = t124;

    // 0x1404e4e7f: xor r10, r13
    r10 = t125;

    // 0x1404e4e8c: xor r9, r10
    r9 = t126;

    // 0x1404e4e8f: or r9, rcx
    r9 = t127;

    // 0x1404e4e9c: mov rdi, r14
    rdi = v7314;

    // 0x1404e4e9f: xor rdi, rsi
    rdi = t128;

    // 0x1404e4ea2: imul rdi, rsi
    rdi = t129;

    // 0x1404e4ea6: mov rcx, rdi
    rcx = v7527;

    // 0x1404e4ea9: shr rcx, 0x3c
    rcx = t130;

    // 0x1404e4ead: mov r10, rdi
    r10 = v7527;

    // 0x1404e4eb0: shr r10, 0x20
    r10 = t131;

    // 0x1404e4eb4: shr r10, cl
    r10 = t132;

    // 0x1404e4eb7: xor r10, rdi
    r10 = t133;

    // 0x1404e4eba: imul r10, rsi
    r10 = t134;

    // 0x1404e4ebe: xor r10, r13
    r10 = t135;

    // 0x1404e4ecb: xor rcx, r10
    rcx = t136;

    // 0x1404e4ece: imul r8, r11
    r8 = t137;

    // 0x1404e4ed2: mov r12, qword ptr [rbp - 0x38]
    r12 = v2898;

    // 0x1404e4edc: lea rsi, [rax + r8]
    rsi = t138;

    // 0x1404e4ee0: add rsi, rdx
    rsi = t139;

    // 0x1404e4eed: sub rdi, rsi
    rdi = t140;

    // 0x1404e4ef7: imul rdi, rax
    rdi = v7610;

    // 0x1404e4efd: or rcx, r9
    rcx = t141;

    // 0x1404e4f0a: mov r9, qword ptr [rbp - 0x58]
    r9 = v4445;

    // 0x1404e4f20: mov r9, qword ptr [rbp - 0x90]
    r9 = v4507;

    // 0x1404e4f3e: sete dl
    rdx = t142;

    // 0x1404e4f4b: xor r14, r10
    r14 = t143;

    // 0x1404e4f4e: imul r14, r10
    r14 = t144;

    // 0x1404e4f52: mov rcx, r14
    rcx = v7689;

    // 0x1404e4f55: shr rcx, 0x3c
    rcx = t145;

    // 0x1404e4f59: mov rax, r14
    rax = v7689;

    // 0x1404e4f5c: shr rax, 0x20
    rax = t146;

    // 0x1404e4f60: shr rax, cl
    rax = t147;

    // 0x1404e4f6d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4571;

    // 0x1404e4f75: and edx, r12d
    rdx = t148;

    // 0x1404e4f78: xor rax, r14
    rax = t149;

    // 0x1404e4f7b: imul rax, r10
    rax = t150;

    // 0x1404e4f7f: xor rax, r13
    rax = t151;

    // 0x1404e4f89: mov rcx, rax
    rcx = v7760;

    // 0x1404e4f8c: sub rcx, qword ptr [rbp - 0xf0]
    rcx = t152;

    // 0x1404e4f93: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t153;

    // 0x1404e4f9a: sub rcx, r8
    rcx = t154;

    // 0x1404e4f9d: sub rcx, rdi
    rcx = t155;

    // 0x1404e4faa: add rax, rcx
    rax = t156;

    // 0x1404e4fad: add rsi, qword ptr [rbp - 0xe8]
    rsi = t157;

    // 0x1404e4fb4: add rsi, rdi
    rsi = t158;

    // 0x1404e4fc1: add rcx, rsi
    rcx = t159;

    // 0x1404e4fc4: mov rdi, rcx
    rdi = v7840;

    // 0x1404e4fd0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5186;

    // 0x1404e4fd7: imul rax, rdx
    rax = t160;

    // 0x1404e4fdf: add rdi, rax
    rdi = t161;

    // 0x1404e4fe6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3140;

    // 0x1404e4fea: sub rcx, rsi
    rcx = t162;

    // 0x1404e4fed: mov r11, qword ptr [rbp - 0x28]
    r11 = v6575;

    // 0x1404e4ff1: imul rcx, r11
    rcx = v7912;

    // 0x1404e4ff5: add rcx, rsi
    rcx = t163;

    // 0x1404e5002: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3017;

    // 0x1404e5009: imul rsi, r10
    rsi = t164;

    // 0x1404e500d: sub rsi, rcx
    rsi = t165;

    // 0x1404e5010: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6732;

    // 0x1404e5014: imul rsi, rbx
    rsi = t166;

    // 0x1404e502a: sub rdi, rcx
    rdi = t167;

    // 0x1404e502d: sub rax, rcx
    rax = t168;

    // 0x1404e5030: mov r15, qword ptr [rbp - 0x58]
    r15 = v7653;

    // 0x1404e5034: mov r8, r15
    r8 = v7980;

    // 0x1404e5037: sub r8, rcx
    r8 = t169;

    // 0x1404e5044: imul r14, r10
    r14 = t170;

    // 0x1404e5048: sub r14, rcx
    r14 = t171;

    // 0x1404e504b: lea r10, [rcx + rsi]
    r10 = t172;

    // 0x1404e504f: sub rdi, rsi
    rdi = t173;

    // 0x1404e5052: sub rax, rsi
    rax = t174;

    // 0x1404e5055: sub r8, rsi
    r8 = t175;

    // 0x1404e5058: sub r14, rsi
    r14 = t176;

    // 0x1404e505b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v8008;

    // 0x1404e5060: add r10, rdi
    r10 = t177;

    // 0x1404e5063: sub rax, rdi
    rax = t178;

    // 0x1404e5066: sub r8, rdi
    r8 = t179;

    // 0x1404e5069: sub r14, rdi
    r14 = t180;

    // 0x1404e506c: imul rax, qword ptr [rbp - 0x20]
    rax = t181;

    // 0x1404e5071: add r10, rax
    r10 = t182;

    // 0x1404e5074: sub r8, rax
    r8 = t183;

    // 0x1404e5077: sub r14, rax
    r14 = t184;

    // 0x1404e507a: imul r8, qword ptr [rbp - 0x18]
    r8 = v8088;

    // 0x1404e507f: add r10, r8
    r10 = t185;

    // 0x1404e5082: sub r14, r8
    r14 = t186;

    // 0x1404e5085: imul r14, rdx
    r14 = t187;

    // 0x1404e5089: add r14, r10
    r14 = t188;

    // 0x1404e5093: sub r9, r15
    r9 = v7670;

    // 0x1404e5096: imul r9, r11
    r9 = v8147;

    // 0x1404e509a: add r9, r15
    r9 = v8155;

    // 0x1404e50a7: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3034;

    // 0x1404e50ae: imul rax, r13
    rax = t189;

    // 0x1404e50b2: sub rax, r9
    rax = t190;

    // 0x1404e50b5: imul rax, rbx
    rax = t191;

    // 0x1404e50b9: add rax, r9
    rax = t192;

    // 0x1404e50c1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3099;

    // 0x1404e50c8: mov r15d, r10d
    r15 = t193;

    // 0x1404e50cb: and r15d, edi
    r15 = t194;

    // 0x1404e50ce: mov esi, r10d
    rsi = t195;

    // 0x1404e50d1: and esi, 0x2844475
    rsi = t196;

    // 0x1404e50d7: add esi, esi
    rsi = t197;

    // 0x1404e50d9: lea r12d, [r10 + 0x12844475]
    r12 = t198;

    // 0x1404e50e0: and r12d, edi
    r12 = t199;

    // 0x1404e50e3: neg esi
    rsi = t200;

    // 0x1404e50e5: add esi, r10d
    rsi = t201;

    // 0x1404e50e8: add esi, 0x12844475
    rsi = t202;

    // 0x1404e50ee: and esi, edi
    rsi = t203;

    // 0x1404e50f0: mov r8, r10
    r8 = v8197;

    // 0x1404e50f3: shr r8, 0x1d
    r8 = t204;

    // 0x1404e50f7: mov r9d, r8d
    r9 = t205;

    // 0x1404e50fa: and r9d, edi
    r9 = t206;

    // 0x1404e50fd: mov r11, r10
    r11 = v8197;

    // 0x1404e5100: mov rcx, r10
    rcx = v8197;

    // 0x1404e5103: shr r11, 0x1c
    r11 = t207;

    // 0x1404e5107: and r11d, 0x49002f9
    r11 = t208;

    // 0x1404e5114: seta r10b
    r10 = t209;

    // 0x1404e511b: adc r8d, 0x248017c
    r8 = t210;

    // 0x1404e5122: mov r15d, r8d
    r15 = t210;

    // 0x1404e5125: sub r15d, r11d
    r15 = t211;

    // 0x1404e5128: sub r15d, r10d
    r15 = t212;

    // 0x1404e512b: mov r12d, r15d
    r12 = t212;

    // 0x1404e512e: shl r15, 0x1d
    r15 = t213;

    // 0x1404e5132: or rsi, r15
    rsi = t214;

    // 0x1404e5135: and r12d, edi
    r12 = t215;

    // 0x1404e5138: and r8d, edi
    r8 = t216;

    // 0x1404e513b: mov r15, rcx
    r15 = v8298;

    // 0x1404e513e: shr r15, 0x3a
    r15 = t217;

    // 0x1404e5142: mov rdi, rcx
    rdi = v8298;

    // 0x1404e5145: mov rbx, rcx
    rbx = v8298;

    // 0x1404e5148: shr rdi, 0x39
    rdi = t218;

    // 0x1404e514c: and dil, 0x14
    rdi = t219;

    // 0x1404e5150: add r11d, r10d
    r11 = t220;

    // 0x1404e5153: sete r11b
    r11 = t221;

    // 0x1404e5157: and r10b, r11b
    r10 = t222;

    // 0x1404e515d: seta r11b
    r11 = t223;

    // 0x1404e5161: or r11b, r10b
    r11 = t224;

    // 0x1404e5164: or r11b, dil
    r11 = t225;

    // 0x1404e516a: adc r15b, 0
    r15 = t226;

    // 0x1404e5178: mov r8, qword ptr [rbp - 0x98]
    r8 = v4711;

    // 0x1404e518e: and rdi, rsi
    rdi = t227;

    // 0x1404e5191: sub r15b, r11b
    r15 = t228;

    // 0x1404e5194: add r15b, 0xa
    r15 = t229;

    // 0x1404e5198: movzx esi, r15b
    rsi = t230;

    // 0x1404e519c: shl rsi, 0x3a
    rsi = t231;

    // 0x1404e51a0: or rdi, rsi
    rdi = t232;

    // 0x1404e51ad: imul rsi, rdi
    rsi = t233;

    // 0x1404e51b1: sub rsi, rax
    rsi = t234;

    // 0x1404e51b4: mov r10, qword ptr [rbp - 0x10]
    r10 = v7154;

    // 0x1404e51b8: imul rsi, r10
    rsi = v8558;

    // 0x1404e51bc: sub rdi, rax
    rdi = t235;

    // 0x1404e51bf: sub r13, rax
    r13 = t236;

    // 0x1404e51c2: add rax, rsi
    rax = t237;

    // 0x1404e51c5: sub rdi, rsi
    rdi = t238;

    // 0x1404e51c8: sub r13, rsi
    r13 = t239;

    // 0x1404e51cb: mov r15, qword ptr [rbp - 0x20]
    r15 = v7194;

    // 0x1404e51cf: imul rdi, r15
    rdi = t240;

    // 0x1404e51d3: add rax, rdi
    rax = t241;

    // 0x1404e51d6: sub r13, rdi
    r13 = t242;

    // 0x1404e51d9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7742;

    // 0x1404e51dd: or rcx, qword ptr [rbp - 0x18]
    rcx = t243;

    // 0x1404e51e1: imul r13, rcx
    r13 = t244;

    // 0x1404e51e5: mov r11, rcx
    r11 = v8636;

    // 0x1404e51e8: add r13, rax
    r13 = t245;

    // 0x1404e51f5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2943;

    // 0x1404e5200: mov r8, qword ptr [rbp - 0x148]
    r8 = v3060;

    // 0x1404e5207: sub rax, r8
    rax = t246;

    // 0x1404e5214: add rsi, rax
    rsi = t247;

    // 0x1404e5228: mov rdi, rcx
    rdi = v8659;

    // 0x1404e522b: mov r9, rcx
    r9 = v8659;

    // 0x1404e522e: sub rdi, r8
    rdi = t248;

    // 0x1404e5231: add rdi, rax
    rdi = t249;

    // 0x1404e5234: imul rsi, r10
    rsi = v8677;

    // 0x1404e5238: sub rdi, rsi
    rdi = t250;

    // 0x1404e5245: add rcx, rdi
    rcx = t251;

    // 0x1404e5248: imul rcx, r15
    rcx = t252;

    // 0x1404e524c: add rcx, rsi
    rcx = t253;

    // 0x1404e524f: add r8, rcx
    r8 = t254;

    // 0x1404e5252: neg rcx
    rcx = t255;

    // 0x1404e5255: imul rcx, r11
    rcx = t256;

    // 0x1404e5259: add rcx, r8
    rcx = t257;

    // 0x1404e525c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7098;

    // 0x1404e5263: or rdx, qword ptr [rbp - 0x108]
    rdx = t258;

    // 0x1404e526a: mov r10, rbx
    r10 = v8412;

    // 0x1404e526d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3073;

    // 0x1404e5274: sub r14, rbx
    r14 = t259;

    // 0x1404e5282: mov rax, qword ptr [rbp - 0x150]
    rax = v2868;

    // 0x1404e528c: or rdx, qword ptr [rbp - 0x110]
    rdx = t260;

    // 0x1404e5293: setne dil
    rdi = t261;

    // 0x1404e5297: or dil, al
    rdi = t261;

    // 0x1404e529a: and dil, r8b
    rdi = t262;

    // 0x1404e52c6: or rsi, rax
    rsi = v8808;

    // 0x1404e52c9: or rsi, r15
    rsi = v8612;

    // 0x1404e52d3: or rsi, r11
    rsi = t263;

    // 0x1404e52d6: imul rsi, r9
    rsi = t264;

    // 0x1404e52e7: add rbx, rsi
    rbx = t265;

    // 0x1404e52ea: movzx eax, dil
    rax = t266;

    // 0x1404e52ee: or rax, r11
    rax = t267;

    // 0x1404e52f5: imul r14, rax
    r14 = t268;

    // 0x1404e52f9: add r14, r10
    r14 = t269;

    // 0x1404e5301: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5186;

    // 0x1404e530b: mov r9, rdx
    r9 = v8952;

    // 0x1404e5328: mov rax, qword ptr [rbp - 0x48]
    rax = v4784;

    // 0x1404e532c: mov r8, qword ptr [rbp - 0x138]
    r8 = v4757;

    // 0x1404e5346: mov rax, qword ptr [rbp - 0x130]
    rax = v4963;

    // 0x1404e534d: mov r11, qword ptr [rbp - 0x120]
    r11 = v5977;

    // 0x1404e53ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x1404e53b0: mov rax, qword ptr [rbp - 0x38]
    rax = v7891;

    // 0x1404e53b7: mov rax, qword ptr [rbp - 0x88]
    rax = v8128;

    // 0x1404e53d8: seta al
    rax = t270;

    // 0x1404e540d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x1404e5427: mov r14, qword ptr [rbp - 0x28]
    r14 = v6575;

    // 0x1404e542b: imul rdi, r14
    rdi = v9351;

    // 0x1404e5443: mov rax, rdx
    rax = v9332;

    // 0x1404e545f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3099;

    // 0x1404e5466: imul rax, rsi
    rax = t271;

    // 0x1404e546a: sub rax, rdi
    rax = t272;

    // 0x1404e546d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6732;

    // 0x1404e5471: imul rax, r9
    rax = t273;

    // 0x1404e547b: mov r8, qword ptr [rbp - 0x48]
    r8 = v4784;

    // 0x1404e54a0: imul rdx, rsi
    rdx = t274;

    // 0x1404e54a4: sub rsi, rdi
    rsi = t275;

    // 0x1404e54a7: sub rdx, rdi
    rdx = t276;

    // 0x1404e54aa: add rdi, rax
    rdi = t277;

    // 0x1404e54ad: sub rcx, rax
    rcx = t278;

    // 0x1404e54b0: sub r8, rax
    r8 = t279;

    // 0x1404e54b3: sub rsi, rax
    rsi = t280;

    // 0x1404e54b6: sub rdx, rax
    rdx = t281;

    // 0x1404e54b9: mov r12, qword ptr [rbp - 0x10]
    r12 = v7154;

    // 0x1404e54bd: imul rcx, r12
    rcx = v9504;

    // 0x1404e54c1: add rdi, rcx
    rdi = t282;

    // 0x1404e54c4: sub r8, rcx
    r8 = t283;

    // 0x1404e54c7: sub rsi, rcx
    rsi = t284;

    // 0x1404e54ca: sub rdx, rcx
    rdx = t285;

    // 0x1404e54cd: mov r10, qword ptr [rbp - 0x20]
    r10 = v7194;

    // 0x1404e54d1: imul r8, r10
    r8 = t286;

    // 0x1404e54d5: add rdi, r8
    rdi = t287;

    // 0x1404e54d8: sub rsi, r8
    rsi = t288;

    // 0x1404e54db: sub rdx, r8
    rdx = t289;

    // 0x1404e54de: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9588;

    // 0x1404e54e3: add rdi, rsi
    rdi = t290;

    // 0x1404e54e6: sub rdx, rsi
    rdx = t291;

    // 0x1404e54e9: mov r11, qword ptr [rbp - 0x50]
    r11 = v7742;

    // 0x1404e54ed: imul rdx, r11
    rdx = t292;

    // 0x1404e54f1: add rdx, rdi
    rdx = t293;

    // 0x1404e54f4: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1404e5509: mov rax, qword ptr [rbp - 0x80]
    rax = v3112;

    // 0x1404e552c: mov rax, qword ptr [rbp - 0x40]
    rax = v5245;

    // 0x1404e5533: imul rax, r14
    rax = v9677;

    // 0x1404e553e: add rdi, rdx
    rdi = v9700;

    // 0x1404e5541: imul rdi, r9
    rdi = t294;

    // 0x1404e5545: mov rsi, r14
    rsi = v9359;

    // 0x1404e554b: mov rax, r12
    rax = v9536;

    // 0x1404e554e: or rsi, r10
    rsi = t295;

    // 0x1404e5551: mov r8, r10
    r8 = v9574;

    // 0x1404e556d: add r12, rcx
    r12 = v9746;

    // 0x1404e5570: imul r12, r14
    r12 = v9748;

    // 0x1404e5584: imul r14, r9
    r14 = t296;

    // 0x1404e5588: sub rcx, r14
    rcx = t297;

    // 0x1404e5595: add r10, rcx
    r10 = t298;

    // 0x1404e5598: imul r10, rax
    r10 = v9792;

    // 0x1404e559c: sub rcx, r10
    rcx = t299;

    // 0x1404e55a9: add r9, rcx
    r9 = t300;

    // 0x1404e55ac: imul r9, r8
    r9 = t301;

    // 0x1404e55b0: or r8, rax
    r8 = t302;

    // 0x1404e55b3: sub rdx, rdi
    rdx = t303;

    // 0x1404e55b6: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3034;

    // 0x1404e55bd: add rbx, rdx
    rbx = t304;

    // 0x1404e55c0: imul rbx, r8
    rbx = t305;

    // 0x1404e55c4: sub rdx, rbx
    rdx = t306;

    // 0x1404e55c7: mov rax, qword ptr [rbp - 0x140]
    rax = v5903;

    // 0x1404e55ce: add rax, rdx
    rax = t307;

    // 0x1404e55d1: add r15, rdx
    r15 = v9855;

    // 0x1404e55d4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9685;

    // 0x1404e55dc: add rdx, rdi
    rdx = t308;

    // 0x1404e55df: add rdx, rbx
    rdx = t309;

    // 0x1404e55e2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7618;

    // 0x1404e55e6: imul rax, rbx
    rax = v9865;

    // 0x1404e55ea: sub r15, rax
    r15 = t310;

    // 0x1404e55ed: add rdx, rax
    rdx = t311;

    // 0x1404e55f0: mov rdi, rdx
    rdi = v9921;

    // 0x1404e55fd: add rdx, rdi
    rdx = t312;

    // 0x1404e5600: imul r15, r11
    r15 = t313;

    // 0x1404e5604: add rdx, r15
    rdx = t314;

    // 0x1404e5607: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x1404e5612: or rsi, qword ptr [rbp - 0x98]
    rsi = t315;

    // 0x1404e5619: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3125;

    // 0x1404e5620: mov r15, qword ptr [rbp - 0x58]
    r15 = v7653;

    // 0x1404e5624: sub rdx, r15
    rdx = v9973;

    // 0x1404e5627: mov rax, qword ptr [rbp - 0x30]
    rax = v6732;

    // 0x1404e562b: or rsi, rax
    rsi = t316;

    // 0x1404e562e: imul rsi, rdx
    rsi = t317;

    // 0x1404e5632: add rsi, r15
    rsi = v9994;

    // 0x1404e563c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3017;

    // 0x1404e5643: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3166;

    // 0x1404e564a: sub rsi, rdx
    rsi = t318;

    // 0x1404e564d: imul rsi, qword ptr [rbp - 0x70]
    rsi = t319;

    // 0x1404e5652: add rsi, rdx
    rsi = t320;

    // 0x1404e565c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5209;

    // 0x1404e5666: imul r15, qword ptr [rbp - 0x28]
    r15 = v10054;

    // 0x1404e5678: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3179;

    // 0x1404e567f: imul rdx, rdi
    rdx = t321;

    // 0x1404e5683: sub rdx, r15
    rdx = v10078;

    // 0x1404e5686: imul rdx, rax
    rdx = t322;

    // 0x1404e568a: sub rdi, r15
    rdi = v10076;

    // 0x1404e568d: sub r13, r15
    r13 = v9397;

    // 0x1404e5690: lea rsi, [r15 + rdx]
    rsi = v10090;

    // 0x1404e5694: sub rdi, rdx
    rdi = t323;

    // 0x1404e5697: sub r13, rdx
    r13 = t324;

    // 0x1404e569a: imul r8, rdi
    r8 = t325;

    // 0x1404e569e: sub r13, r8
    r13 = t326;

    // 0x1404e56ab: add rdx, r13
    rdx = t327;

    // 0x1404e56ae: add rsi, r8
    rsi = t328;

    // 0x1404e56b1: sub rdi, r8
    rdi = t329;

    // 0x1404e56b4: imul rdx, rbx
    rdx = v10142;

    // 0x1404e56b8: add rsi, rdx
    rsi = t330;

    // 0x1404e56bb: sub rdi, rdx
    rdi = t331;

    // 0x1404e56be: mov r8, r11
    r8 = v9624;

    // 0x1404e56c1: imul rdi, r11
    rdi = t332;

    // 0x1404e56c5: add rdi, rsi
    rdi = t333;

    // 0x1404e56c8: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x1404e56dd: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6761;

    // 0x1404e56e4: sub rax, rsi
    rax = t334;

    // 0x1404e56e7: imul rax, qword ptr [rbp - 0x10]
    rax = v10217;

    // 0x1404e56ec: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7760;

    // 0x1404e56f3: sub rdx, rsi
    rdx = t335;

    // 0x1404e56f6: sub rdx, rax
    rdx = t336;

    // 0x1404e56f9: mov rdi, rdx
    rdi = v10239;

    // 0x1404e5706: add rdx, rdi
    rdx = t337;

    // 0x1404e5709: add rsi, qword ptr [rbp - 0xe8]
    rsi = t338;

    // 0x1404e5710: add rsi, rax
    rsi = t339;

    // 0x1404e571d: add rax, rsi
    rax = t340;

    // 0x1404e5720: imul rdx, r8
    rdx = t341;

    // 0x1404e5724: add rax, rdx
    rax = t342;

    // 0x1404e573d: sub rcx, r9
    rcx = t343;

    // 0x1404e574a: add rdx, rcx
    rdx = t344;

    // 0x1404e574d: imul rdx, rbx
    rdx = v10324;

    // 0x1404e5751: sub rcx, rdx
    rcx = t345;

    // 0x1404e575e: add rsi, rcx
    rsi = t346;

    // 0x1404e5761: imul rsi, r8
    rsi = t347;

    // 0x1404e5765: add rax, qword ptr [rbp - 0xb0]
    rax = v3086;

    // 0x1404e576f: add rax, r14
    rax = t348;

    // 0x1404e5772: add rax, r10
    rax = t349;

    // 0x1404e5775: add rax, r9
    rax = t350;

    // 0x1404e5778: add rax, rdx
    rax = t351;

    // 0x1404e577b: add rax, rsi
    rax = t352;

    // 0x1404e5788: add rcx, rax
    rcx = t353;

    // 0x1404e578b: add rcx, qword ptr [rbp - 0x38]
    rcx = t354;

    // 0x1404e578f: mov r12, r11
    r12 = v10200;

    // 0x1404e5799: pop rbp
    rbp = v2057;

    // 0x1403ed18d: mov rsp, r12
    rsp = v10432;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9207;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8649;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8768;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8942;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9630;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9945;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9998;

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
    rdi = v10033;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ed19d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t355;
    *(uint8_t*)0x7fff001fee4e = t356;
    *(uint8_t*)0x7fff001fee4d = t357;
    *(uint8_t*)0x7fff001fee4c = t358;
    *(uint8_t*)0x7fff001fee4b = t359;
    *(uint8_t*)0x7fff001fee4a = t360;
    *(uint8_t*)0x7fff001fee49 = t361;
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
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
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
    *(uint8_t*)0x7fff001fee97 = t369;
    *(uint8_t*)0x7fff001fee96 = t370;
    *(uint8_t*)0x7fff001fee95 = t371;
    *(uint8_t*)0x7fff001fee94 = t372;
    *(uint8_t*)0x7fff001fee93 = t373;
    *(uint8_t*)0x7fff001fee92 = t374;
    *(uint8_t*)0x7fff001fee91 = t375;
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
    *(uint8_t*)0x7fff001feecf = t376;
    *(uint8_t*)0x7fff001feece = t377;
    *(uint8_t*)0x7fff001feecd = t378;
    *(uint8_t*)0x7fff001feecc = t379;
    *(uint8_t*)0x7fff001feecb = t380;
    *(uint8_t*)0x7fff001feeca = t381;
    *(uint8_t*)0x7fff001feec9 = t382;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t383;
    *(uint8_t*)0x7fff001fee26 = t384;
    *(uint8_t*)0x7fff001fee25 = t385;
    *(uint8_t*)0x7fff001fee24 = t386;
    *(uint8_t*)0x7fff001fee23 = t387;
    *(uint8_t*)0x7fff001fee22 = t388;
    *(uint8_t*)0x7fff001fee21 = t389;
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
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t397;
    *(uint8_t*)0x7fff001fef3e = t398;
    *(uint8_t*)0x7fff001fef3d = t399;
    *(uint8_t*)0x7fff001fef3c = t400;
    *(uint8_t*)0x7fff001fef3b = t401;
    *(uint8_t*)0x7fff001fef3a = t402;
    *(uint8_t*)0x7fff001fef39 = t403;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t404;
    *(uint8_t*)0x7fff001fef46 = t405;
    *(uint8_t*)0x7fff001fef45 = t406;
    *(uint8_t*)0x7fff001fef44 = t407;
    *(uint8_t*)0x7fff001fef43 = t408;
    *(uint8_t*)0x7fff001fef42 = t409;
    *(uint8_t*)0x7fff001fef41 = t410;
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
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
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
    *(uint8_t*)0x7fff001fef97 = t418;
    *(uint8_t*)0x7fff001fef96 = t419;
    *(uint8_t*)0x7fff001fef95 = t420;
    *(uint8_t*)0x7fff001fef94 = t421;
    *(uint8_t*)0x7fff001fef93 = t422;
    *(uint8_t*)0x7fff001fef92 = t423;
    *(uint8_t*)0x7fff001fef91 = t424;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t425;
    *(uint8_t*)0x7fff001fef9e = t426;
    *(uint8_t*)0x7fff001fef9d = t427;
    *(uint8_t*)0x7fff001fef9c = t428;
    *(uint8_t*)0x7fff001fef9b = t429;
    *(uint8_t*)0x7fff001fef9a = t430;
    *(uint8_t*)0x7fff001fef99 = t431;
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
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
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

    // 0x1404345cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14184eeda: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14184eeeb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404e3f04: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404e3f12: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1404e3f28: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9d5887e615629d29;

    // 0x1404e3f3b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a1f9cee7390854a;

    // 0x1404e3f41: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x1404e3f52: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5a1f9cee73908549;

    // 0x1404e3f59: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2868;

    // 0x1404e3f6d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1acdfeac0026c188;

    // 0x1404e3f74: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2898;

    // 0x1404e3f84: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9d5887e615629d2a;

    // 0x1404e3f8d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2928;

    // 0x1404e3fc5: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x48;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x48;
    *(uint8_t*)0x7fff001fed4c = 0x3e;
    *(uint8_t*)0x7fff001fed4b = 0x36;
    *(uint8_t*)0x7fff001fed4a = 0xb2;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v2984;

    // 0x1404e3fda: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t439;
    *(uint8_t*)0x7fff001fed8e = t440;
    *(uint8_t*)0x7fff001fed8d = t441;
    *(uint8_t*)0x7fff001fed8c = t442;
    *(uint8_t*)0x7fff001fed8b = t443;
    *(uint8_t*)0x7fff001fed8a = t444;
    *(uint8_t*)0x7fff001fed89 = t445;
    *(uint64_t*)0x7fff001fed88 = v3017;

    // 0x1404e3ff5: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v3034;

    // 0x1404e4000: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3047;

    // 0x1404e4008: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t453;
    *(uint8_t*)0x7fff001fecee = t454;
    *(uint8_t*)0x7fff001feced = t455;
    *(uint8_t*)0x7fff001fecec = t456;
    *(uint8_t*)0x7fff001feceb = t457;
    *(uint8_t*)0x7fff001fecea = t458;
    *(uint8_t*)0x7fff001fece9 = t459;
    *(uint64_t*)0x7fff001fece8 = v3060;

    // 0x1404e4016: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t460;
    *(uint8_t*)0x7fff001fed76 = t461;
    *(uint8_t*)0x7fff001fed75 = t462;
    *(uint8_t*)0x7fff001fed74 = t463;
    *(uint8_t*)0x7fff001fed73 = t464;
    *(uint8_t*)0x7fff001fed72 = t465;
    *(uint8_t*)0x7fff001fed71 = t466;
    *(uint64_t*)0x7fff001fed70 = v3073;

    // 0x1404e4024: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3086;

    // 0x1404e4032: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t467;
    *(uint8_t*)0x7fff001fed56 = t468;
    *(uint8_t*)0x7fff001fed55 = t469;
    *(uint8_t*)0x7fff001fed54 = t470;
    *(uint8_t*)0x7fff001fed53 = t471;
    *(uint8_t*)0x7fff001fed52 = t472;
    *(uint8_t*)0x7fff001fed51 = t473;
    *(uint64_t*)0x7fff001fed50 = v3099;

    // 0x1404e4040: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3112;

    // 0x1404e404b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t474;
    *(uint8_t*)0x7fff001fecde = t475;
    *(uint8_t*)0x7fff001fecdd = t476;
    *(uint8_t*)0x7fff001fecdc = t477;
    *(uint8_t*)0x7fff001fecdb = t478;
    *(uint8_t*)0x7fff001fecda = t479;
    *(uint8_t*)0x7fff001fecd9 = t480;
    *(uint64_t*)0x7fff001fecd8 = v3125;

    // 0x1404e4060: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t481;
    *(uint8_t*)0x7fff001fedc6 = t482;
    *(uint8_t*)0x7fff001fedc5 = t483;
    *(uint8_t*)0x7fff001fedc4 = t484;
    *(uint8_t*)0x7fff001fedc3 = t485;
    *(uint8_t*)0x7fff001fedc2 = t486;
    *(uint8_t*)0x7fff001fedc1 = t487;
    *(uint64_t*)0x7fff001fedc0 = v3140;

    // 0x1404e406b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t488;
    *(uint8_t*)0x7fff001fee06 = t489;
    *(uint8_t*)0x7fff001fee05 = t490;
    *(uint8_t*)0x7fff001fee04 = t491;
    *(uint8_t*)0x7fff001fee03 = t492;
    *(uint8_t*)0x7fff001fee02 = t493;
    *(uint8_t*)0x7fff001fee01 = t494;
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x1404e4076: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t495;
    *(uint8_t*)0x7fff001fed7e = t496;
    *(uint8_t*)0x7fff001fed7d = t497;
    *(uint8_t*)0x7fff001fed7c = t498;
    *(uint8_t*)0x7fff001fed7b = t499;
    *(uint8_t*)0x7fff001fed7a = t500;
    *(uint8_t*)0x7fff001fed79 = t501;
    *(uint64_t*)0x7fff001fed78 = v3166;

    // 0x1404e4084: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t502;
    *(uint8_t*)0x7fff001fecd6 = t503;
    *(uint8_t*)0x7fff001fecd5 = t504;
    *(uint8_t*)0x7fff001fecd4 = t505;
    *(uint8_t*)0x7fff001fecd3 = t506;
    *(uint8_t*)0x7fff001fecd2 = t507;
    *(uint8_t*)0x7fff001fecd1 = t508;
    *(uint64_t*)0x7fff001fecd0 = v3179;

    // 0x1404e40d3: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001fecc7 = t509;
    *(uint8_t*)0x7fff001fecc6 = t510;
    *(uint8_t*)0x7fff001fecc5 = t511;
    *(uint8_t*)0x7fff001fecc4 = t512;
    *(uint8_t*)0x7fff001fecc3 = t513;
    *(uint8_t*)0x7fff001fecc2 = t514;
    *(uint8_t*)0x7fff001fecc1 = t515;
    *(uint64_t*)0x7fff001fecc0 = v3138;

    // 0x1404e410b: mov qword ptr [r11 + r10], rdx
    *(uint8_t*)0x7fff001fecc7 = t453;
    *(uint8_t*)0x7fff001fecc6 = t454;
    *(uint8_t*)0x7fff001fecc5 = t455;
    *(uint8_t*)0x7fff001fecc4 = t456;
    *(uint8_t*)0x7fff001fecc3 = t457;
    *(uint8_t*)0x7fff001fecc2 = t458;
    *(uint8_t*)0x7fff001fecc1 = t459;
    *(uint64_t*)0x7fff001fecc0 = v3060;

    // 0x1404e4143: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x7fff001fecc7 = t474;
    *(uint8_t*)0x7fff001fecc6 = t475;
    *(uint8_t*)0x7fff001fecc5 = t476;
    *(uint8_t*)0x7fff001fecc4 = t477;
    *(uint8_t*)0x7fff001fecc3 = t478;
    *(uint8_t*)0x7fff001fecc2 = t479;
    *(uint8_t*)0x7fff001fecc1 = t480;
    *(uint64_t*)0x7fff001fecc0 = v3125;

    // 0x1404e417f: mov qword ptr [r11 + r10], rdx
    *(uint64_t*)0x7fff001fecc0 = v3442;

    // 0x1404e41b7: mov qword ptr [r10 + r9], r8
    *(uint8_t*)0x7fff001fecc7 = t460;
    *(uint8_t*)0x7fff001fecc6 = t461;
    *(uint8_t*)0x7fff001fecc5 = t462;
    *(uint8_t*)0x7fff001fecc4 = t463;
    *(uint8_t*)0x7fff001fecc3 = t464;
    *(uint8_t*)0x7fff001fecc2 = t465;
    *(uint8_t*)0x7fff001fecc1 = t466;
    *(uint64_t*)0x7fff001fecc0 = v3073;

    // 0x1404e41ef: mov qword ptr [r10 + r9], r15
    *(uint8_t*)0x7fff001fecc7 = t495;
    *(uint8_t*)0x7fff001fecc6 = t496;
    *(uint8_t*)0x7fff001fecc5 = t497;
    *(uint8_t*)0x7fff001fecc4 = t498;
    *(uint8_t*)0x7fff001fecc3 = t499;
    *(uint8_t*)0x7fff001fecc2 = t500;
    *(uint8_t*)0x7fff001fecc1 = t501;
    *(uint64_t*)0x7fff001fecc0 = v3166;

    // 0x1404e422b: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001fecc7 = t516;
    *(uint8_t*)0x7fff001fecc6 = t517;
    *(uint8_t*)0x7fff001fecc5 = t518;
    *(uint8_t*)0x7fff001fecc4 = t519;
    *(uint8_t*)0x7fff001fecc3 = t520;
    *(uint8_t*)0x7fff001fecc2 = t521;
    *(uint8_t*)0x7fff001fecc1 = t522;
    *(uint64_t*)0x7fff001fecc0 = v3630;

    // 0x1404e4267: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001fecc7 = t523;
    *(uint8_t*)0x7fff001fecc6 = t524;
    *(uint8_t*)0x7fff001fecc5 = t525;
    *(uint8_t*)0x7fff001fecc4 = t526;
    *(uint8_t*)0x7fff001fecc3 = t527;
    *(uint8_t*)0x7fff001fecc2 = t528;
    *(uint8_t*)0x7fff001fecc1 = t529;
    *(uint64_t*)0x7fff001fecc0 = v3694;

    // 0x1404e42c8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3236;

    // 0x1404e432f: mov qword ptr [r10 + r11], r9
    *(uint64_t*)0x7fff001fecc0 = v3916;

    // 0x1404e436a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2943;

    // 0x1404e43f8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4175;

    // 0x1404e4460: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4297;

    // 0x1404e44dc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4445;

    // 0x1404e450d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4507;

    // 0x1404e4545: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4571;

    // 0x1404e4556: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0xa7c6dfca;

    // 0x1404e4575: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4632;

    // 0x1404e4580: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v4651;

    // 0x1404e45b1: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4711;

    // 0x1404e45d9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2e;
    *(uint8_t*)0x7fff001fecfe = 0xd2;
    *(uint8_t*)0x7fff001fecfd = 0x9a;
    *(uint8_t*)0x7fff001fecfc = 0x44;
    *(uint8_t*)0x7fff001fecfb = 0xfa;
    *(uint8_t*)0x7fff001fecfa = 0x6e;
    *(uint8_t*)0x7fff001fecf9 = 0x23;
    *(uint64_t*)0x7fff001fecf8 = v4757;

    // 0x1404e45f3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0x2d;
    *(uint8_t*)0x7fff001feded = 0xe5;
    *(uint8_t*)0x7fff001fedec = 0xba;
    *(uint8_t*)0x7fff001fedeb = 0x5;
    *(uint8_t*)0x7fff001fedea = 0xb1;
    *(uint8_t*)0x7fff001fede9 = 0xc8;
    *(uint64_t*)0x7fff001fede8 = v4784;

    // 0x1404e469b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xa2;
    *(uint8_t*)0x7fff001fed06 = 0x48;
    *(uint8_t*)0x7fff001fed05 = 0xfe;
    *(uint8_t*)0x7fff001fed04 = 0xcf;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xfa;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
    *(uint64_t*)0x7fff001fed00 = v4963;

    // 0x1404e46d1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xe3;
    *(uint8_t*)0x7fff001fed96 = 0xe9;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x91;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0xe3;
    *(uint8_t*)0x7fff001fed91 = 0xe3;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1404e4724: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e4735: mov qword ptr [r9 + rbx], r11
    *(uint64_t*)0x7fff001fecc0 = v4114;

    // 0x1404e473b: cmp r10, r8
    *(bytes<0>*)<sym> = v5109;

    // 0x1404e4750: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5186;

    // 0x1404e4765: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe5;
    *(uint8_t*)0x7fff001fed66 = 0x55;
    *(uint8_t*)0x7fff001fed65 = 0xd5;
    *(uint8_t*)0x7fff001fed64 = 0xc4;
    *(uint8_t*)0x7fff001fed63 = 0x2;
    *(uint8_t*)0x7fff001fed62 = 0xb6;
    *(uint8_t*)0x7fff001fed61 = 0x67;
    *(uint64_t*)0x7fff001fed60 = v5209;

    // 0x1404e477b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5245;

    // 0x1404e4789: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5265;

    // 0x1404e480c: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5412;

    // 0x1404e484f: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e488b: cmp r12, r8
    *(bytes<0>*)<sym> = v5390;

    // 0x1404e4892: cmp rax, r8
    *(bytes<0>*)<sym> = v5436;

    // 0x1404e48aa: mov dword ptr [rcx + rsi], r8d
    *(uint32_t*)0x7fff001fecc0 = 0xa7c6dfca;

    // 0x1404e48cb: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xf73a131;

    // 0x1404e490b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e4916: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e4924: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x398a20e;

    // 0x1404e4941: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd2;
    *(uint8_t*)0x7fff001fecf6 = 0x39;
    *(uint8_t*)0x7fff001fecf5 = 0x8a;
    *(uint8_t*)0x7fff001fecf4 = 0x20;
    *(uint8_t*)0x7fff001fecf3 = 0xef;
    *(uint8_t*)0x7fff001fecf2 = 0x73;
    *(uint8_t*)0x7fff001fecf1 = 0xa1;
    *(uint64_t*)0x7fff001fecf0 = v5903;

    // 0x1404e4971: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xd2;
    *(uint8_t*)0x7fff001fed16 = 0x39;
    *(uint8_t*)0x7fff001fed15 = 0x8a;
    *(uint8_t*)0x7fff001fed14 = 0x20;
    *(uint8_t*)0x7fff001fed13 = 0xef;
    *(uint8_t*)0x7fff001fed12 = 0x73;
    *(uint8_t*)0x7fff001fed11 = 0xa1;
    *(uint64_t*)0x7fff001fed10 = v5977;

    // 0x1404e4aa4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfb3743ca3c835b79;

    // 0x1404e4ab4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6341;

    // 0x1404e4b85: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6575;

    // 0x1404e4bd1: cmp r9, rcx
    *(bytes<0>*)<sym> = t530;

    // 0x1404e4c00: movzx ecx, bl
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x1404e4c03: and r11d, ecx
    *(bytes<0>*)<sym> = t533;

    // 0x1404e4c06: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v6732;

    // 0x1404e4c14: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t541;
    *(uint8_t*)0x7fff001fed0e = t542;
    *(uint8_t*)0x7fff001fed0d = t543;
    *(uint8_t*)0x7fff001fed0c = t544;
    *(uint8_t*)0x7fff001fed0b = t545;
    *(uint8_t*)0x7fff001fed0a = t546;
    *(uint8_t*)0x7fff001fed09 = t547;
    *(uint64_t*)0x7fff001fed08 = v6761;

    // 0x1404e4cb0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t548;
    *(uint8_t*)0x7fff001fed2e = t549;
    *(uint8_t*)0x7fff001fed2d = t550;
    *(uint8_t*)0x7fff001fed2c = t551;
    *(uint8_t*)0x7fff001fed2b = t552;
    *(uint8_t*)0x7fff001fed2a = t553;
    *(uint8_t*)0x7fff001fed29 = t554;
    *(uint64_t*)0x7fff001fed28 = v6936;

    // 0x1404e4cf6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t555;
    *(uint8_t*)0x7fff001fed26 = t556;
    *(uint8_t*)0x7fff001fed25 = t557;
    *(uint8_t*)0x7fff001fed24 = t558;
    *(uint8_t*)0x7fff001fed23 = t559;
    *(uint8_t*)0x7fff001fed22 = t560;
    *(uint8_t*)0x7fff001fed21 = t561;
    *(uint64_t*)0x7fff001fed20 = v7016;

    // 0x1404e4d3f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t562;
    *(uint8_t*)0x7fff001fed36 = t563;
    *(uint8_t*)0x7fff001fed35 = t564;
    *(uint8_t*)0x7fff001fed34 = t565;
    *(uint8_t*)0x7fff001fed33 = t566;
    *(uint8_t*)0x7fff001fed32 = t567;
    *(uint8_t*)0x7fff001fed31 = t568;
    *(uint64_t*)0x7fff001fed30 = v7098;

    // 0x1404e4d4c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x92;

    // 0x1404e4d6c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7154;

    // 0x1404e4d88: and ecx, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1404e4d8d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t570;
    *(uint8_t*)0x7fff001fee16 = t571;
    *(uint8_t*)0x7fff001fee15 = t572;
    *(uint8_t*)0x7fff001fee14 = t573;
    *(uint8_t*)0x7fff001fee13 = t574;
    *(uint8_t*)0x7fff001fee12 = t575;
    *(uint8_t*)0x7fff001fee11 = t576;
    *(uint64_t*)0x7fff001fee10 = v7194;

    // 0x1404e4dc3: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t577;
    *(uint8_t*)0x7fff001fed46 = t578;
    *(uint8_t*)0x7fff001fed45 = t579;
    *(uint8_t*)0x7fff001fed44 = t580;
    *(uint8_t*)0x7fff001fed43 = t581;
    *(uint8_t*)0x7fff001fed42 = t582;
    *(uint8_t*)0x7fff001fed41 = t583;
    *(uint64_t*)0x7fff001fed40 = v6819;

    // 0x1404e4dd0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t584;
    *(uint8_t*)0x7fff001fed3e = t585;
    *(uint8_t*)0x7fff001fed3d = t586;
    *(uint8_t*)0x7fff001fed3c = t587;
    *(uint8_t*)0x7fff001fed3b = t588;
    *(uint8_t*)0x7fff001fed3a = t589;
    *(uint8_t*)0x7fff001fed39 = t590;
    *(uint64_t*)0x7fff001fed38 = v7171;

    // 0x1404e4ef3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7618;

    // 0x1404e4f12: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7653;

    // 0x1404e4f75: and edx, r12d
    *(bytes<0>*)<sym> = t591;

    // 0x1404e4f82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t592;
    *(uint8_t*)0x7fff001feda6 = t593;
    *(uint8_t*)0x7fff001feda5 = t594;
    *(uint8_t*)0x7fff001feda4 = t595;
    *(uint8_t*)0x7fff001feda3 = t596;
    *(uint8_t*)0x7fff001feda2 = t597;
    *(uint8_t*)0x7fff001feda1 = t598;
    *(uint64_t*)0x7fff001feda0 = v7760;

    // 0x1404e4fdb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t599;
    *(uint8_t*)0x7fff001fede6 = t600;
    *(uint8_t*)0x7fff001fede5 = t601;
    *(uint8_t*)0x7fff001fede4 = t602;
    *(uint8_t*)0x7fff001fede3 = t603;
    *(uint8_t*)0x7fff001fede2 = t604;
    *(uint8_t*)0x7fff001fede1 = t605;
    *(uint64_t*)0x7fff001fede0 = v7742;

    // 0x1404e4fe2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t606;
    *(uint8_t*)0x7fff001fedfe = t607;
    *(uint8_t*)0x7fff001fedfd = t608;
    *(uint8_t*)0x7fff001fedfc = t609;
    *(uint8_t*)0x7fff001fedfb = t610;
    *(uint8_t*)0x7fff001fedfa = t611;
    *(uint8_t*)0x7fff001fedf9 = t612;
    *(uint64_t*)0x7fff001fedf8 = v7891;

    // 0x1404e508c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t613;
    *(uint8_t*)0x7fff001fedae = t614;
    *(uint8_t*)0x7fff001fedad = t615;
    *(uint8_t*)0x7fff001fedac = t616;
    *(uint8_t*)0x7fff001fedab = t617;
    *(uint8_t*)0x7fff001fedaa = t618;
    *(uint8_t*)0x7fff001feda9 = t619;
    *(uint64_t*)0x7fff001feda8 = v8128;

    // 0x1404e50c8: mov r15d, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x1404e50cb: and r15d, edi
    *(bytes<0>*)<sym> = t621;

    // 0x1404e50ce: mov esi, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x1404e50d1: and esi, 0x2844475
    *(bytes<0>*)<sym> = t622;

    // 0x1404e50d7: add esi, esi
    *(bytes<0>*)<sym> = t623;

    // 0x1404e50d9: lea r12d, [r10 + 0x12844475]
    *(bytes<0>*)<sym> = t624;

    // 0x1404e50e0: and r12d, edi
    *(bytes<0>*)<sym> = t625;

    // 0x1404e50e3: neg esi
    *(bytes<0>*)<sym> = t626;

    // 0x1404e50e5: add esi, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x1404e50e8: add esi, 0x12844475
    *(bytes<0>*)<sym> = t628;

    // 0x1404e50ee: and esi, edi
    *(bytes<0>*)<sym> = t629;

    // 0x1404e50f7: mov r9d, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1404e50fa: and r9d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x1404e5107: and r11d, 0x49002f9
    *(bytes<0>*)<sym> = t632;

    // 0x1404e5111: cmp esi, r12d
    *(bytes<0>*)<sym> = t633;

    // 0x1404e5118: cmp r12d, r15d
    *(bytes<0>*)<sym> = t634;

    // 0x1404e511b: adc r8d, 0x248017c
    *(bytes<0>*)<sym> = t635;

    // 0x1404e5125: sub r15d, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x1404e5128: sub r15d, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x1404e5135: and r12d, edi
    *(bytes<0>*)<sym> = t638;

    // 0x1404e5138: and r8d, edi
    *(bytes<0>*)<sym> = t639;

    // 0x1404e5150: add r11d, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x1404e515a: cmp r12d, r8d
    *(bytes<0>*)<sym> = t641;

    // 0x1404e5167: cmp r8d, r9d
    *(bytes<0>*)<sym> = t642;

    // 0x1404e5198: movzx esi, r15b
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1404e52cc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t645;
    *(uint8_t*)0x7fff001fed9e = t646;
    *(uint8_t*)0x7fff001fed9d = t647;
    *(uint8_t*)0x7fff001fed9c = t648;
    *(uint8_t*)0x7fff001fed9b = t649;
    *(uint8_t*)0x7fff001fed9a = t650;
    *(uint8_t*)0x7fff001fed99 = t651;
    *(uint64_t*)0x7fff001fed98 = v8647;

    // 0x1404e52ea: movzx eax, dil
    *(bytes<0>*)<sym> = t652;
    *(bytes<0>*)<sym> = t653;

    // 0x1404e52f1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t654;
    *(uint8_t*)0x7fff001fedc6 = t655;
    *(uint8_t*)0x7fff001fedc5 = t656;
    *(uint8_t*)0x7fff001fedc4 = t657;
    *(uint8_t*)0x7fff001fedc3 = t658;
    *(uint8_t*)0x7fff001fedc2 = t659;
    *(uint8_t*)0x7fff001fedc1 = t660;
    *(uint64_t*)0x7fff001fedc0 = v8920;

    // 0x1404e531c: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xfff667f0;

    // 0x1404e5325: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1404e5333: movups xmmword ptr [r8 + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0x91;
    *(uint8_t*)0x7fff001fecc6 = 0x34;
    *(uint8_t*)0x7fff001fecc5 = 0xaa;
    *(uint8_t*)0x7fff001fecc4 = 0x42;
    *(uint8_t*)0x7fff001fecc3 = 0xfc;
    *(uint8_t*)0x7fff001fecc2 = 0xb2;
    *(uint8_t*)0x7fff001fecc1 = 0x47;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffff9134aa42fcb247a0;

    // 0x1404e5354: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0xd2;
    *(uint8_t*)0x7fff001ff00e = 0x39;
    *(uint8_t*)0x7fff001ff00d = 0x8a;
    *(uint8_t*)0x7fff001ff00c = 0x20;
    *(uint8_t*)0x7fff001ff00b = 0xef;
    *(uint8_t*)0x7fff001ff00a = 0x73;
    *(uint8_t*)0x7fff001ff009 = 0xa1;
    *(uint64_t*)0x7fff001ff008 = v9042;

    // 0x1404e5386: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x17100b;

    // 0x1404e539f: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xffd7100b;

    // 0x1404e53a9: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e53b4: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t661;
    *(uint8_t*)0x7fff001fee46 = t662;
    *(uint8_t*)0x7fff001fee45 = t663;
    *(uint8_t*)0x7fff001fee44 = t664;
    *(uint8_t*)0x7fff001fee43 = t665;
    *(uint8_t*)0x7fff001fee42 = t666;
    *(uint8_t*)0x7fff001fee41 = t667;
    *(uint64_t*)0x7fff001fee40 = v9194;

    // 0x1404e53be: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t668;
    *(uint8_t*)0x7fff001fee4e = t669;
    *(uint8_t*)0x7fff001fee4d = t670;
    *(uint8_t*)0x7fff001fee4c = t671;
    *(uint8_t*)0x7fff001fee4b = t672;
    *(uint8_t*)0x7fff001fee4a = t673;
    *(uint8_t*)0x7fff001fee49 = t674;
    *(uint64_t*)0x7fff001fee48 = v9207;

    // 0x1404e53c2: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t675;
    *(uint8_t*)0x7fff001fee76 = t676;
    *(uint8_t*)0x7fff001fee75 = t677;
    *(uint8_t*)0x7fff001fee74 = t678;
    *(uint8_t*)0x7fff001fee73 = t679;
    *(uint8_t*)0x7fff001fee72 = t680;
    *(uint8_t*)0x7fff001fee71 = t681;
    *(uint64_t*)0x7fff001fee70 = v8649;

    // 0x1404e53c6: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t682;
    *(uint8_t*)0x7fff001fee96 = t683;
    *(uint8_t*)0x7fff001fee95 = t684;
    *(uint8_t*)0x7fff001fee94 = t685;
    *(uint8_t*)0x7fff001fee93 = t686;
    *(uint8_t*)0x7fff001fee92 = t687;
    *(uint8_t*)0x7fff001fee91 = t688;
    *(uint64_t*)0x7fff001fee90 = v8768;

    // 0x1404e53ca: mov qword ptr [rsi + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t689;
    *(uint8_t*)0x7fff001feece = t690;
    *(uint8_t*)0x7fff001feecd = t691;
    *(uint8_t*)0x7fff001feecc = t692;
    *(uint8_t*)0x7fff001feecb = t693;
    *(uint8_t*)0x7fff001feeca = t694;
    *(uint8_t*)0x7fff001feec9 = t695;
    *(uint64_t*)0x7fff001feec8 = v8942;

    // 0x1404e53d1: mov qword ptr [rsi + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = t696;
    *(uint8_t*)0x7fff001feeee = t697;
    *(uint8_t*)0x7fff001feeed = t698;
    *(uint8_t*)0x7fff001feeec = t699;
    *(uint8_t*)0x7fff001feeeb = t700;
    *(uint8_t*)0x7fff001feeea = t701;
    *(uint8_t*)0x7fff001feee9 = t702;
    *(uint64_t*)0x7fff001feee8 = v8908;

    // 0x1404e543f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x8b;
    *(uint8_t*)0x7fff001fedce = 0xff;
    *(uint8_t*)0x7fff001fedcd = 0x9b;
    *(uint8_t*)0x7fff001fedcc = 0x40;
    *(uint8_t*)0x7fff001fedcb = 0x8e;
    *(uint8_t*)0x7fff001fedca = 0xfc;
    *(uint8_t*)0x7fff001fedc9 = 0x9a;
    *(uint64_t*)0x7fff001fedc8 = v9375;

    // 0x1404e54f8: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t703;
    *(uint8_t*)0x7fff001fef2e = t704;
    *(uint8_t*)0x7fff001fef2d = t705;
    *(uint8_t*)0x7fff001fef2c = t706;
    *(uint8_t*)0x7fff001fef2b = t707;
    *(uint8_t*)0x7fff001fef2a = t708;
    *(uint8_t*)0x7fff001fef29 = t709;
    *(uint64_t*)0x7fff001fef28 = v9630;

    // 0x1404e5537: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x37;
    *(uint8_t*)0x7fff001fedf6 = 0x29;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0xee;
    *(uint8_t*)0x7fff001fedf3 = 0xe4;
    *(uint8_t*)0x7fff001fedf2 = 0x73;
    *(uint8_t*)0x7fff001fedf1 = 0xe9;
    *(uint64_t*)0x7fff001fedf0 = v9685;

    // 0x1404e560b: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t710;
    *(uint8_t*)0x7fff001fef36 = t711;
    *(uint8_t*)0x7fff001fef35 = t712;
    *(uint8_t*)0x7fff001fef34 = t713;
    *(uint8_t*)0x7fff001fef33 = t714;
    *(uint8_t*)0x7fff001fef32 = t715;
    *(uint8_t*)0x7fff001fef31 = t716;
    *(uint64_t*)0x7fff001fef30 = v9945;

    // 0x1404e5635: mov qword ptr [rdi + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t717;
    *(uint8_t*)0x7fff001fef3e = t718;
    *(uint8_t*)0x7fff001fef3d = t719;
    *(uint8_t*)0x7fff001fef3c = t720;
    *(uint8_t*)0x7fff001fef3b = t721;
    *(uint8_t*)0x7fff001fef3a = t722;
    *(uint8_t*)0x7fff001fef39 = t723;
    *(uint64_t*)0x7fff001fef38 = v9998;

    // 0x1404e5655: mov qword ptr [rdi + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t724;
    *(uint8_t*)0x7fff001fef9e = t725;
    *(uint8_t*)0x7fff001fef9d = t726;
    *(uint8_t*)0x7fff001fef9c = t727;
    *(uint8_t*)0x7fff001fef9b = t728;
    *(uint8_t*)0x7fff001fef9a = t729;
    *(uint8_t*)0x7fff001fef99 = t730;
    *(uint64_t*)0x7fff001fef98 = v10033;

    // 0x1404e56cc: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t731;
    *(uint8_t*)0x7fff001fefb6 = t732;
    *(uint8_t*)0x7fff001fefb5 = t733;
    *(uint8_t*)0x7fff001fefb4 = t734;
    *(uint8_t*)0x7fff001fefb3 = t735;
    *(uint8_t*)0x7fff001fefb2 = t736;
    *(uint8_t*)0x7fff001fefb1 = t737;
    *(uint64_t*)0x7fff001fefb0 = v10192;

    // 0x1404e5727: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v10289;

    // 0x1403ed190: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x1403ed195;

    // 0x1403ed19d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x1403ed1a1;

    // 0xd2398a20ef73a131: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t745;
    *(uint8_t*)0xd2398a20ef73a131 = t745;

    // 0xd2398a20ef73a133: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t746;
    *(uint8_t*)0xd2398a20ef73a131 = t746;

    // 0xd2398a20ef73a135: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t747;
    *(uint8_t*)0xd2398a20ef73a131 = t747;

    // 0xd2398a20ef73a137: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t748;
    *(uint8_t*)0xd2398a20ef73a131 = t748;

    // 0xd2398a20ef73a139: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t749;
    *(uint8_t*)0xd2398a20ef73a131 = t749;

    // 0xd2398a20ef73a13b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t750;
    *(uint8_t*)0xd2398a20ef73a131 = t750;

    // 0xd2398a20ef73a13d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t751;
    *(uint8_t*)0xd2398a20ef73a131 = t751;

    // 0xd2398a20ef73a13f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t752;
    *(uint8_t*)0xd2398a20ef73a131 = t752;

    // 0xd2398a20ef73a141: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t753;
    *(uint8_t*)0xd2398a20ef73a131 = t753;

    // 0xd2398a20ef73a143: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t754;
    *(uint8_t*)0xd2398a20ef73a131 = t754;

    // 0xd2398a20ef73a145: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t755;
    *(uint8_t*)0xd2398a20ef73a131 = t755;

    // 0xd2398a20ef73a147: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t756;
    *(uint8_t*)0xd2398a20ef73a131 = t756;

    // 0xd2398a20ef73a149: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t757;
    *(uint8_t*)0xd2398a20ef73a131 = t757;

    // 0xd2398a20ef73a14b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t758;
    *(uint8_t*)0xd2398a20ef73a131 = t758;

    // 0xd2398a20ef73a14d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t759;
    *(uint8_t*)0xd2398a20ef73a131 = t759;

    // 0xd2398a20ef73a14f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t760;
    *(uint8_t*)0xd2398a20ef73a131 = t760;

    // 0xd2398a20ef73a151: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t761;
    *(uint8_t*)0xd2398a20ef73a131 = t761;

    // 0xd2398a20ef73a153: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t762;
    *(uint8_t*)0xd2398a20ef73a131 = t762;

    // 0xd2398a20ef73a155: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t763;
    *(uint8_t*)0xd2398a20ef73a131 = t763;

    // 0xd2398a20ef73a157: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t764;
    *(uint8_t*)0xd2398a20ef73a131 = t764;

    // 0xd2398a20ef73a159: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t765;
    *(uint8_t*)0xd2398a20ef73a131 = t765;

    // 0xd2398a20ef73a15b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t766;
    *(uint8_t*)0xd2398a20ef73a131 = t766;

    // 0xd2398a20ef73a15d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t767;
    *(uint8_t*)0xd2398a20ef73a131 = t767;

    // 0xd2398a20ef73a15f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t768;
    *(uint8_t*)0xd2398a20ef73a131 = t768;

    // 0xd2398a20ef73a161: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t769;
    *(uint8_t*)0xd2398a20ef73a131 = t769;

    // 0xd2398a20ef73a163: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t770;
    *(uint8_t*)0xd2398a20ef73a131 = t770;

    // 0xd2398a20ef73a165: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t771;
    *(uint8_t*)0xd2398a20ef73a131 = t771;

    // 0xd2398a20ef73a167: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t772;
    *(uint8_t*)0xd2398a20ef73a131 = t772;

    // 0xd2398a20ef73a169: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t773;
    *(uint8_t*)0xd2398a20ef73a131 = t773;

    // 0xd2398a20ef73a16b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t774;
    *(uint8_t*)0xd2398a20ef73a131 = t774;

    // 0xd2398a20ef73a16d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t775;
    *(uint8_t*)0xd2398a20ef73a131 = t775;

    // 0xd2398a20ef73a16f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t776;
    *(uint8_t*)0xd2398a20ef73a131 = t776;

    // 0xd2398a20ef73a171: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t777;
    *(uint8_t*)0xd2398a20ef73a131 = t777;

    // 0xd2398a20ef73a173: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t778;
    *(uint8_t*)0xd2398a20ef73a131 = t778;

    // 0xd2398a20ef73a175: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t779;
    *(uint8_t*)0xd2398a20ef73a131 = t779;

    // 0xd2398a20ef73a177: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t780;
    *(uint8_t*)0xd2398a20ef73a131 = t780;

    // 0xd2398a20ef73a179: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t781;
    *(uint8_t*)0xd2398a20ef73a131 = t781;

    // 0xd2398a20ef73a17b: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t782;
    *(uint8_t*)0xd2398a20ef73a131 = t782;

    // 0xd2398a20ef73a17d: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t783;
    *(uint8_t*)0xd2398a20ef73a131 = t783;

    // 0xd2398a20ef73a17f: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t784;
    *(uint8_t*)0xd2398a20ef73a131 = t784;

    // 0xd2398a20ef73a181: add byte ptr [rax], al
    *(uint8_t*)0xd2398a20ef73a131 = t785;
    *(uint8_t*)0xd2398a20ef73a131 = t785;
```
