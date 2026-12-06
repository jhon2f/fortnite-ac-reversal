# Devirtualized pseudocode — chain driver_14048e981

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048e981` |
| seed | `0x233367f2d07c4ceb` |
| insns_emulated | `4000` |
| expected_insns | `1642` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdc9e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1517 |
| raw mem_writes | 6128 |
| stmts after lifting | 3133 |
| constant-only writes before fold | 1586 |
| constant-only writes after fold  | 1586 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 959 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.82 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x0
   rdx = 0x80000000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdc9e9
```

## CSE common sub-expressions

```
    t1 = (v2991 + v2049)
    t2 = (v3683 * v3014)
    t3 = zext<?>(v3689)
    t4 = zext<?>(v3692)
    t5 = zext<?>(v3707)
    t6 = zext<?>(v3710)
    t7 = zext<?>(v3718)
    t8 = zext<?>(v3721)
    t9 = zext<?>(v3732)
   t10 = (v3776 >> 0x1a)
   t11 = zext<?>(v3796)
   t12 = zext<?>(v3799)
   t13 = concat(0x0, (((~(v3827) & ~(v3831)) == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3835)
   t15 = zext<?>(v3838)
   t16 = zext<?>(v3841)
   t17 = zext<?>(v3859)
   t18 = (v3860 << 0x1a)
   t19 = (v3733 | v3870)
   t20 = zext<?>(v3884)
   t21 = (v3901 >> 0x34)
   t22 = concat(0x0, ((0x70d + extract<15:0>(v3903)) + zext<?>(v3912)))
   t23 = concat(0x0, (((~(v3937) & ~(v3941)) == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, ((v3957 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v3961)
   t26 = zext<?>(v3969)
   t27 = zext<?>(v3977)
   t28 = (v3978 << 0x34)
   t29 = (v3877 & v3993)
   t30 = (v3995 | v3986)
   t31 = concat(extract<63:8>(v3986), 0x0)
   t32 = concat(extract<63:8>(v3986), 0x1)
   t33 = (v4020 - v4002)
   t34 = zext<?>(v4450)
   t35 = zext<?>(v4455)
   t36 = zext<?>(v4463)
   t37 = zext<?>(v4466)
   t38 = zext<?>(v4475)
   t39 = concat(0x0, (((~(v4527) & ~(v4531)) == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4535)
   t41 = zext<?>(v4544)
   t42 = zext<?>(v4547)
   t43 = zext<?>(v4563)
   t44 = (v4564 << 0x1a)
   t45 = (v4476 | v4574)
   t46 = zext<?>(v4588)
   t47 = concat(0x0, ((0x70d + extract<15:0>(v3903)) + zext<?>(v4618)))
   t48 = concat(0x0, (((~(v4643) & ~(v4647)) == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v4663 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4667)
   t51 = zext<?>(v4675)
   t52 = zext<?>(v4683)
   t53 = (v4684 << 0x34)
   t54 = (v4581 & v4273)
   t55 = (v4699 | v4692)
   t56 = (v4724 - v4706)
   t57 = (v5119 ^ v5117)
   t58 = (v5121 * v5117)
   t59 = (v5132 >> 0x3c)
   t60 = (v5141 >> 0x20)
   t61 = (v5143 >> (zext<64>(extract<7:0>(v5134)) & 0x3f))
   t62 = (v5150 ^ v5128)
   t63 = (v5167 * v5117)
   t64 = (v5180 ^ v5178)
   t65 = (v5182 * v5178)
   t66 = (v5193 >> 0x3c)
   t67 = (v5202 >> 0x20)
   t68 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t69 = (v5211 ^ v5189)
   t70 = (v5218 * v5178)
   t71 = (v5174 ^ v5225)
   t72 = (v5238 ^ v5236)
   t73 = (v5240 * v5236)
   t74 = (v5251 >> 0x3c)
   t75 = (v5260 >> 0x20)
   t76 = (v5262 >> (zext<64>(extract<7:0>(v5253)) & 0x3f))
   t77 = (v5276 ^ v5229)
   t78 = (v5269 ^ v5247)
   t79 = (v5285 * v5236)
   t80 = (v5292 ^ v5225)
   t81 = (v5314 ^ v5296)
   t82 = (v5316 | v5278)
   t83 = concat(0x0, ((v5422 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5426)
   t85 = (v5438 ^ v5436)
   t86 = (v5440 * v5436)
   t87 = (v5451 >> 0x3c)
   t88 = (v5460 >> 0x20)
   t89 = (v5462 >> (zext<64>(extract<7:0>(v5453)) & 0x3f))
   t90 = (v5469 ^ v5447)
   t91 = (v5476 * v5436)
   t92 = (v5483 ^ v5225)
   t93 = concat(0x0, ((v5502 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5517)
   t95 = (v5518 * v5159)
   t96 = (v5562 + v5536)
   t97 = (v5578 - v5588)
   t98 = (v5588 + v5403)
   t99 = (v5614 - v5600)
  t100 = (v5621 - v5608)
  t101 = (v5637 + v5629)
  t102 = (v5600 + v5560)
  t103 = (v5647 + v5608)
  t104 = (v5655 + v5663)
  t105 = (v5686 - v5688)
  t106 = (v5698 + v5688)
  t107 = (v6421 - v5702)
  t108 = (v6447 + v5702)
  t109 = zext<?>(v6665)
  t110 = zext<?>(v6672)
  t111 = zext<?>(v6682)
  t112 = zext<?>(v6692)
  t113 = zext<?>(v6702)
  t114 = zext<?>(v6712)
  t115 = zext<?>(v6720)
  t116 = zext<?>(v6728)
  t117 = zext<?>(v6736)
  t118 = zext<?>(v6744)
  t119 = zext<?>(v6752)
  t120 = zext<?>(v6760)
  t121 = zext<?>(v6768)
  t122 = zext<?>(v6776)
  t123 = zext<?>(v6784)
  t124 = zext<?>(v6792)
  t125 = zext<?>(v6800)
  t126 = zext<?>(v6808)
  t127 = zext<?>(v6816)
  t128 = zext<?>(v6821)
  t129 = zext<?>(v6829)
  t130 = zext<?>(v6838)
  t131 = zext<?>(v6843)
  t132 = zext<?>(v6863)
  t133 = zext<?>(v6871)
  t134 = zext<?>(v6879)
  t135 = zext<?>(v6889)
  t136 = zext<?>(v6899)
  t137 = zext<?>(v6907)
  t138 = zext<?>(v6915)
  t139 = zext<?>(v6925)
  t140 = zext<?>(v6935)
  t141 = zext<?>(v6943)
  t142 = zext<?>(v6953)
  t143 = zext<?>(v6963)
  t144 = zext<?>(v6971)
  t145 = zext<?>(v6979)
  t146 = zext<?>(v6996)
  t147 = zext<?>(v6999)
  t148 = zext<?>(v7007)
  t149 = zext<?>(v7015)
  t150 = zext<?>(v7023)
  t151 = concat(extract<63:16>(v7000), (extract<15:0>(v6999) + zext<?>(v7042)))
  t152 = zext<?>(v7064)
  t153 = concat(extract<63:16>(v7065), ((extract<15:0>(v7064) + 0x435) + zext<?>(v7058)))
  t154 = zext<?>(v7085)
  t155 = zext<?>(v7094)
  t156 = zext<?>(v7102)
  t157 = (v7114 ^ v7110)
  t158 = (v7116 * v7110)
  t159 = (v7127 >> 0x3c)
  t160 = (v7136 >> 0x20)
  t161 = (v7138 >> (zext<64>(extract<7:0>(v7129)) & 0x3f))
  t162 = (v7154 ^ v7152)
  t163 = (v7158 * v7152)
  t164 = (v7169 >> 0x3c)
  t165 = (v7178 >> 0x20)
  t166 = (v7180 >> (zext<64>(extract<7:0>(v7171)) & 0x3f))
  t167 = (v7145 ^ v7123)
  t168 = (v7194 * v7110)
  t169 = (v7187 ^ v7165)
  t170 = (v7205 * v7152)
  t171 = (v7218 ^ v7216)
  t172 = (v7220 * v7216)
  t173 = (v7231 >> 0x3c)
  t174 = (v7240 >> 0x20)
  t175 = (v7242 >> (zext<64>(extract<7:0>(v7233)) & 0x3f))
  t176 = (v7249 ^ v7227)
  t177 = (v7256 * v7216)
  t178 = (v7263 ^ v7212)
  t179 = (v7276 ^ v7274)
  t180 = (v7278 * v7274)
  t181 = (v7289 >> 0x3c)
  t182 = (v7298 >> 0x20)
  t183 = (v7300 >> (zext<64>(extract<7:0>(v7291)) & 0x3f))
  t184 = (v7314 ^ v7267)
  t185 = (v7307 ^ v7285)
  t186 = (v7323 * v7274)
  t187 = (v7330 ^ v7212)
  t188 = (v7341 ^ v7334)
  t189 = (v7201 ^ v7212)
  t190 = (v7368 + v7350)
  t191 = (v7343 | v7316)
  t192 = concat(0x0, ((v7390 == 1) ? 0x1 : 0x0))
  t193 = (v7407 ^ v7405)
  t194 = (v7409 * v7405)
  t195 = (v7420 >> 0x3c)
  t196 = (v7429 >> 0x20)
  t197 = (v7431 >> (zext<64>(extract<7:0>(v7422)) & 0x3f))
  t198 = (v7438 ^ v7416)
  t199 = (v7445 * v7405)
  t200 = (v7452 ^ v7212)
  t201 = (v7463 ^ v7456)
  t202 = concat(0x0, ((v7470 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7487)
  t204 = (v7370 * v7495)
  t205 = (v7640 - v7612)
  t206 = zext<?>(v7841)
  t207 = zext<?>(v7851)
  t208 = (v7874 ^ v7872)
  t209 = (v7876 * v7872)
  t210 = (v7887 >> 0x3c)
  t211 = (v7896 >> 0x20)
  t212 = (v7898 >> (zext<64>(extract<7:0>(v7889)) & 0x3f))
  t213 = (v7905 ^ v7883)
  t214 = (v7912 * v7872)
  t215 = (v7919 ^ v5225)
  t216 = (v7650 + v7612)
  t217 = (v7949 - v7941)
  t218 = (v7959 + v7951)
  t219 = (v7961 * v7859)
  t220 = (v7969 + v7941)
  t221 = (v8187 - v7973)
  t222 = (v8664 - v7973)
  t223 = (v8666 - v8674)
  t224 = (v8684 + v8676)
  t225 = (v8750 ^ v8746)
  t226 = (v8752 * v8746)
  t227 = (v8763 >> 0x3c)
  t228 = (v8772 >> 0x20)
  t229 = (v8774 >> (zext<64>(extract<7:0>(v8765)) & 0x3f))
  t230 = (v8781 ^ v8759)
  t231 = (v8797 ^ v8795)
  t232 = (v8799 * v8795)
  t233 = (v8810 >> 0x3c)
  t234 = (v8819 >> 0x20)
  t235 = (v8821 >> (zext<64>(extract<7:0>(v8812)) & 0x3f))
  t236 = (v8788 * v8746)
  t237 = (v8828 ^ v8806)
  t238 = (v8839 * v8795)
  t239 = (v8865 + v7973)
  t240 = (v8881 - v8873)
  t241 = (v8835 ^ v8846)
  t242 = concat(0xe7a37fd57ccafd, ((v8923 == 1) ? 0x1 : 0x0))
  t243 = (v8933 ^ v8931)
  t244 = (v8935 * v8931)
  t245 = (v8946 >> 0x3c)
  t246 = (v8955 >> 0x20)
  t247 = (v8957 >> (zext<64>(extract<7:0>(v8948)) & 0x3f))
  t248 = (v8964 ^ v8942)
  t249 = (v8982 * v8931)
  t250 = (v8989 ^ v8846)
  t251 = concat(0x8f2b8f3579773e, ((v9008 == 1) ? 0x1 : 0x0))
  t252 = (v9018 ^ v9016)
  t253 = (v9020 * v9016)
  t254 = (v9031 >> 0x3c)
  t255 = (v9040 >> 0x20)
  t256 = (v9042 >> (zext<64>(extract<7:0>(v9033)) & 0x3f))
  t257 = (v9049 ^ v9027)
  t258 = (v9056 * v9016)
  t259 = (v9063 ^ v8846)
  t260 = concat(extract<63:8>(v7103), ((v9082 == 1) ? 0x1 : 0x0))
  t261 = (v9092 ^ v9090)
  t262 = (v9094 * v9090)
  t263 = (v9105 >> 0x3c)
  t264 = (v9114 >> 0x20)
  t265 = (v9116 >> (zext<64>(extract<7:0>(v9107)) & 0x3f))
  t266 = (v9123 ^ v9101)
  t267 = (v9130 * v9090)
  t268 = (v9137 ^ v8846)
  t269 = (v9141 - v7973)
  t270 = (v9148 - v8210)
  t271 = (v9164 - v8904)
  t272 = (v9180 + v9172)
  t273 = (v8873 + v2792)
  t274 = (v9190 + v8904)
  t275 = zext<?>(v9206)
  t276 = concat(extract<63:8>(v9207), (((v9008 == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)))
  t277 = concat(extract<63:8>(v9207), ((((v9008 == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) & ((v9082 == 1) ? 0x1 : 0x0)))
  t278 = zext<?>(v9224)
  t279 = zext<?>(v9227)
  t280 = (v9182 * v9228)
  t281 = (v9198 + v9235)
  t282 = (v9282 - v9275)
  t283 = (v9292 + v9284)
  t284 = (v9302 + v9275)
  t285 = (v9318 - v9306)
  t286 = zext<?>(v9351)
  t287 = (v9359 + v9322)
  t288 = zext<?>(v9369)
  t289 = zext<?>(v9396)
  t290 = zext<?>(v9404)
  t291 = zext<?>(v9433)
  t292 = zext<?>(v9441)
  t293 = zext<?>(v9449)
  t294 = (v9452 * v9450)
  t295 = (v9361 * v7852)
  t296 = (v9594 - v9306)
  t297 = (v9454 + v9596)
  t298 = (v9604 - v9590)
  t299 = (v9586 - v9306)
  t300 = (v9624 - v9590)
  t301 = (v9632 - v9620)
  t302 = (v9648 + v9640)
  t303 = (v9596 + v3133)
  t304 = (v9658 - v9590)
  t305 = (v9590 + v9306)
  t306 = (v9666 - v9620)
  t307 = (v9674 + v9620)
  t308 = (v9718 + v9710)
  t309 = (v9728 | v8891)
  t310 = (v9702 * v9730)
  t311 = (v9720 + v9737)
  t312 = (v9749 - v9751)
  t313 = (v9753 * v9730)
  t314 = (v9761 + v9751)
  t315 = (v9788 - v9786)
  t316 = (v9798 + v9790)
  t317 = (v9800 * v9765)
  t318 = (v9808 + v9786)
  t319 = (v9870 ^ v9866)
  t320 = (v9872 * v9866)
  t321 = (v9883 >> 0x3c)
  t322 = (v9892 >> 0x20)
  t323 = (v9894 >> (zext<64>(extract<7:0>(v9885)) & 0x3f))
  t324 = zext<?>(v9908)
  t325 = zext<?>(v9916)
  t326 = (v9868 ^ v9921)
  t327 = (v9923 * v9921)
  t328 = (v9934 >> 0x3c)
  t329 = (v9943 >> 0x20)
  t330 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
  t331 = zext<?>(v9959)
  t332 = zext<?>(v9967)
  t333 = zext<?>(v9972)
  t334 = concat(extract<63:8>(v9973), (extract<7:0>(v9972) ^ 0x8f))
  t335 = zext<?>(v9987)
  t336 = (v9830 * v7488)
  t337 = (v10015 - v10009)
  t338 = (v10027 + v10019)
  t339 = (v10049 - v10045)
  t340 = (v10057 * v7852)
  t341 = (v10071 - v10045)
  t342 = (v10073 - v10065)
  t343 = (v10089 + v10081)
  t344 = (v10120 + v10019)
  t345 = (v10128 - v10045)
  t346 = (v10142 - v10065)
  t347 = (v10150 - v10138)
  t348 = (v10166 + v10158)
  t349 = (v10065 + v10045)
  t350 = (v10029 - v10176)
  t351 = (v10184 + v6421)
  t352 = (v10009 + v10202)
  t353 = (v10206 + v10176)
  t354 = (v10192 - v10138)
  t355 = (v10214 + v10138)
  t356 = (v10260 + v10252)
  t357 = (v10244 * v9730)
  t358 = (v10262 + v10270)
  t359 = (v10298 | v7385)
  t360 = (0x14f92 + (v10307 + v10309))
  t361 = concat(0x0, ((v10305 == 0) ? 0x1 : 0x0))
  t362 = (v10381 | v10383)
  t363 = (v10392 | v10284)
  t364 = (v10394 | v10401)
  t365 = (v10403 | v10410)
  t366 = (v10428 * v10419)
  t367 = (v10434 + v10430)
  t368 = (v10436 * v3107)
  t369 = (v10284 | v10401)
  t370 = (v10578 * v10419)
  t371 = (v10584 + v10580)
  t372 = (v10586 * v3146)
  t373 = concat(0xc2e185a6e6ef5, ((v8923 == 1) ? 0x1 : 0x0))
  t374 = concat(0xc2e185a6e6ef5, (((v8923 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)))
  t375 = concat(0xc2e185a6e6ef5, ((((v8923 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) & ((v9008 == 1) ? 0x1 : 0x0)))
  t376 = zext<?>(v10665)
  t377 = zext<?>(v10680)
  t378 = zext<?>(v10683)
  t379 = zext<?>(v10711)
  t380 = zext<?>(v10719)
  t381 = concat(extract<63:8>(v10720), (((v5502 == 1) ? 0x1 : 0x0) & 0x1))
  t382 = zext<?>(v10729)
  t383 = concat(extract<63:8>(v10730), (((v5422 == 1) ? 0x1 : 0x0) & (((v5502 == 1) ? 0x1 : 0x0) & 0x1)))
  t384 = concat(extract<63:8>(v10720), 0x1)
  t385 = zext<?>(v10756)
  t386 = zext<?>(v10761)
  t387 = zext<?>(v10769)
  t388 = (v10777 * v10633)
  t389 = extract<127:64>((zext<?>(v10777) * 0x8f2b0f36795751c2))
  t390 = (v10788 + v2949)
  t391 = ((v10793 + v2968) + zext<?>(v10803))
  t392 = (v10839 + v7350)
  t393 = (v10841 * v10849)
  t394 = (v10855 - v10851)
  t395 = (v10871 * v10849)
  t396 = (v10873 + v10307)
  t397 = (v10865 | v10849)
  t398 = (v10883 | v10890)
  t399 = (v10892 | v10523)
  t400 = (v10908 * v2993)
  t401 = (v10921 - v10915)
  t402 = (v10936 + v10928)
  t403 = (v10938 * v9730)
  t404 = (v10950 + v10915)
  t405 = (v10952 + v10946)
  t406 = (v10867 + v10851)
  t407 = (v10987 - v10979)
  t408 = (v10997 + v10989)
  t409 = (v10999 * v10899)
  t410 = (v11011 - v10979)
  t411 = (v11013 - v11007)
  t412 = (v11033 - v10979)
  t413 = (v11035 - v11007)
  t414 = (v11043 - v11029)
  t415 = (v11061 + v11059)
  t416 = (v10979 + v2792)
  t417 = (v11071 + v11007)
  t418 = (v11079 + v11029)
  t419 = (v11095 + v11087)
  t420 = (v11128 * v10849)
  t421 = (v10873 - v10879)
  t422 = (v11142 + v11134)
  t423 = (v11144 * v10899)
  t424 = (v11134 - v11152)
  t425 = (v10307 + v11156)
  t426 = (v11156 - v11172)
  t427 = (v11184 + v11176)
  t428 = (v11206 + v11198)
  t429 = (v11198 - v11216)
  t430 = (v11228 + v11220)
  t431 = (v11230 * v9228)
  t432 = (v11130 + v3055)
  t433 = (v11242 + v10879)
  t434 = (v11250 + v11152)
  t435 = (v11258 + v11172)
  t436 = (v11274 + v11216)
  t437 = (v11282 + v11238)
  t438 = (v11298 + v11290)
  t439 = (v11300 + v10311)
  t440 = zext<?>(v11396)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2054)
  t456 = extract<55:48>(v2054)
  t457 = extract<47:40>(v2054)
  t458 = extract<39:32>(v2054)
  t459 = extract<31:24>(v2054)
  t460 = extract<23:16>(v2054)
  t461 = extract<15:8>(v2054)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2056)
  t470 = extract<55:48>(v2056)
  t471 = extract<47:40>(v2056)
  t472 = extract<39:32>(v2056)
  t473 = extract<31:24>(v2056)
  t474 = extract<23:16>(v2056)
  t475 = extract<15:8>(v2056)
  t476 = extract<63:56>(v2051)
  t477 = extract<55:48>(v2051)
  t478 = extract<47:40>(v2051)
  t479 = extract<39:32>(v2051)
  t480 = extract<31:24>(v2051)
  t481 = extract<23:16>(v2051)
  t482 = extract<15:8>(v2051)
  t483 = extract<63:56>(v2053)
  t484 = extract<55:48>(v2053)
  t485 = extract<47:40>(v2053)
  t486 = extract<39:32>(v2053)
  t487 = extract<31:24>(v2053)
  t488 = extract<23:16>(v2053)
  t489 = extract<15:8>(v2053)
  t490 = extract<63:56>(v2055)
  t491 = extract<55:48>(v2055)
  t492 = extract<47:40>(v2055)
  t493 = extract<39:32>(v2055)
  t494 = extract<31:24>(v2055)
  t495 = extract<23:16>(v2055)
  t496 = extract<15:8>(v2055)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2403)
  t505 = extract<55:48>(v2403)
  t506 = extract<47:40>(v2403)
  t507 = extract<39:32>(v2403)
  t508 = extract<31:24>(v2403)
  t509 = extract<23:16>(v2403)
  t510 = extract<15:8>(v2403)
  t511 = extract<63:56>(v2059)
  t512 = extract<55:48>(v2059)
  t513 = extract<47:40>(v2059)
  t514 = extract<39:32>(v2059)
  t515 = extract<31:24>(v2059)
  t516 = extract<23:16>(v2059)
  t517 = extract<15:8>(v2059)
  t518 = extract<63:56>(v2049)
  t519 = extract<55:48>(v2049)
  t520 = extract<47:40>(v2049)
  t521 = extract<39:32>(v2049)
  t522 = extract<31:24>(v2049)
  t523 = extract<23:16>(v2049)
  t524 = extract<15:8>(v2049)
  t525 = extract<63:56>(v2993)
  t526 = extract<55:48>(v2993)
  t527 = extract<47:40>(v2993)
  t528 = extract<39:32>(v2993)
  t529 = extract<31:24>(v2993)
  t530 = extract<23:16>(v2993)
  t531 = extract<15:8>(v2993)
  t532 = extract<63:56>(v3014)
  t533 = extract<55:48>(v3014)
  t534 = extract<47:40>(v3014)
  t535 = extract<39:32>(v3014)
  t536 = extract<31:24>(v3014)
  t537 = extract<23:16>(v3014)
  t538 = extract<15:8>(v3014)
  t539 = extract<63:56>(v3027)
  t540 = extract<55:48>(v3027)
  t541 = extract<47:40>(v3027)
  t542 = extract<39:32>(v3027)
  t543 = extract<31:24>(v3027)
  t544 = extract<23:16>(v3027)
  t545 = extract<15:8>(v3027)
  t546 = extract<63:56>(v3042)
  t547 = extract<55:48>(v3042)
  t548 = extract<47:40>(v3042)
  t549 = extract<39:32>(v3042)
  t550 = extract<31:24>(v3042)
  t551 = extract<23:16>(v3042)
  t552 = extract<15:8>(v3042)
  t553 = extract<63:56>(v3068)
  t554 = extract<55:48>(v3068)
  t555 = extract<47:40>(v3068)
  t556 = extract<39:32>(v3068)
  t557 = extract<31:24>(v3068)
  t558 = extract<23:16>(v3068)
  t559 = extract<15:8>(v3068)
  t560 = extract<63:56>(v3094)
  t561 = extract<55:48>(v3094)
  t562 = extract<47:40>(v3094)
  t563 = extract<39:32>(v3094)
  t564 = extract<31:24>(v3094)
  t565 = extract<23:16>(v3094)
  t566 = extract<15:8>(v3094)
  t567 = extract<63:56>(v3107)
  t568 = extract<55:48>(v3107)
  t569 = extract<47:40>(v3107)
  t570 = extract<39:32>(v3107)
  t571 = extract<31:24>(v3107)
  t572 = extract<23:16>(v3107)
  t573 = extract<15:8>(v3107)
  t574 = extract<63:56>(v3133)
  t575 = extract<55:48>(v3133)
  t576 = extract<47:40>(v3133)
  t577 = extract<39:32>(v3133)
  t578 = extract<31:24>(v3133)
  t579 = extract<23:16>(v3133)
  t580 = extract<15:8>(v3133)
  t581 = extract<63:56>(v3146)
  t582 = extract<55:48>(v3146)
  t583 = extract<47:40>(v3146)
  t584 = extract<39:32>(v3146)
  t585 = extract<31:24>(v3146)
  t586 = extract<23:16>(v3146)
  t587 = extract<15:8>(v3146)
  t588 = extract<63:56>(v3040)
  t589 = extract<55:48>(v3040)
  t590 = extract<47:40>(v3040)
  t591 = extract<39:32>(v3040)
  t592 = extract<31:24>(v3040)
  t593 = extract<23:16>(v3040)
  t594 = extract<15:8>(v3040)
  t595 = extract<31:0>(v3685)
  t596 = (v3689 & 0x3ffffff)
  t597 = extract<31:24>(v3692)
  t598 = extract<23:16>(v3692)
  t599 = extract<15:8>(v3692)
  t600 = extract<7:0>(v3692)
  t601 = extract<31:0>((v3685 + v3670))
  t602 = (v3707 & 0x3ffffff)
  t603 = (v3718 + 0x14)
  t604 = (v3721 & 0x3ffffff)
  t605 = extract<63:56>(v3685)
  t606 = extract<55:48>(v3685)
  t607 = extract<47:40>(v3685)
  t608 = extract<39:32>(v3685)
  t609 = extract<31:24>(v3685)
  t610 = extract<23:16>(v3685)
  t611 = extract<15:8>(v3685)
  t612 = extract<31:0>(v3789)
  t613 = (v3796 & 0x3ffffff)
  t614 = extract<31:24>(v3799)
  t615 = extract<23:16>(v3799)
  t616 = extract<15:8>(v3799)
  t617 = extract<7:0>(v3799)
  t618 = (v3692 - v3710)
  t619 = extract<31:0>((v3833 + v3753))
  t620 = extract<31:0>((v3836 + v3789))
  t621 = (v3838 & 0x3ffffff)
  t622 = (v3732 - v3710)
  t623 = ((v3835 + extract<31:0>(v3789)) + zext<?>(v3851))
  t624 = (v3859 & 0x3ffffff)
  t625 = (v3884 - v3841)
  t626 = (v3799 - v3841)
  t627 = (v3835 & 0x3ffffff)
  t628 = (extract<31:0>(v3959) & extract<31:0>(v3833))
  t629 = (v3961 | extract<31:0>(v3943))
  t630 = (v3969 + extract<31:0>(v3920))
  t631 = extract<31:0>((v4446 + v4448))
  t632 = (v4450 & 0x3ffffff)
  t633 = (v4463 + 0x14)
  t634 = (v4466 & 0x3ffffff)
  t635 = (v3692 - v4455)
  t636 = (0x353c3261 + extract<31:0>(v4533))
  t637 = extract<31:0>((v4536 + v3789))
  t638 = (v4544 & 0x3ffffff)
  t639 = (v4475 - v4455)
  t640 = ((extract<31:0>(v3789) + v4535) + zext<?>(v4557))
  t641 = (v4563 & 0x3ffffff)
  t642 = (v4588 - v4547)
  t643 = (v3799 - v4547)
  t644 = (v4535 & 0x3ffffff)
  t645 = (extract<31:0>(v4665) & extract<31:0>(v4533))
  t646 = (v4667 | extract<31:0>(v4649))
  t647 = (v4675 + extract<31:0>(v4626))
  t648 = extract<63:56>(v4706)
  t649 = extract<55:48>(v4706)
  t650 = extract<47:40>(v4706)
  t651 = extract<39:32>(v4706)
  t652 = extract<31:24>(v4706)
  t653 = extract<23:16>(v4706)
  t654 = extract<15:8>(v4706)
  t655 = extract<63:56>(v4734)
  t656 = extract<55:48>(v4734)
  t657 = extract<47:40>(v4734)
  t658 = extract<39:32>(v4734)
  t659 = extract<31:24>(v4734)
  t660 = extract<23:16>(v4734)
  t661 = extract<15:8>(v4734)
  t662 = extract<63:56>(v5225)
  t663 = extract<55:48>(v5225)
  t664 = extract<47:40>(v5225)
  t665 = extract<39:32>(v5225)
  t666 = extract<31:24>(v5225)
  t667 = extract<23:16>(v5225)
  t668 = extract<15:8>(v5225)
  t669 = extract<31:0>(v5424)
  t670 = ((v5422 == 1) ? 0x1 : 0x0)
  t671 = (v5487 - v5494)
  t672 = ((v5502 == 1) ? 0x1 : 0x0)
  t673 = extract<31:0>(v5506)
  t674 = (v5426 & extract<31:0>(v5506))
  t675 = extract<63:56>(v5518)
  t676 = extract<55:48>(v5518)
  t677 = extract<47:40>(v5518)
  t678 = extract<39:32>(v5518)
  t679 = extract<31:24>(v5517)
  t680 = extract<23:16>(v5517)
  t681 = extract<15:8>(v5517)
  t682 = extract<63:56>(v5667)
  t683 = extract<55:48>(v5667)
  t684 = extract<47:40>(v5667)
  t685 = extract<39:32>(v5667)
  t686 = extract<31:24>(v5667)
  t687 = extract<23:16>(v5667)
  t688 = extract<15:8>(v5667)
  t689 = extract<63:56>(v6451)
  t690 = extract<55:48>(v6451)
  t691 = extract<47:40>(v6451)
  t692 = extract<39:32>(v6451)
  t693 = extract<31:24>(v6451)
  t694 = extract<23:16>(v6451)
  t695 = extract<15:8>(v6451)
  t696 = (extract<31:0>(v3014) * 0xce638feb)
  t697 = (v6665 >> 0x11)
  t698 = (v6665 >> 0x4)
  t699 = (v6665 << 0xd)
  t700 = (v6682 & 0x7fff)
  t701 = (v6665 ^ v6692)
  t702 = (v6712 ^ v6702)
  t703 = (v6720 ^ v6672)
  t704 = (v6672 ^ v6665)
  t705 = (v6702 ^ v6736)
  t706 = (v6744 ^ v6692)
  t707 = (v6692 ^ v6682)
  t708 = (v6760 ^ v6736)
  t709 = (v6768 << 0x5)
  t710 = (v6776 ^ v6728)
  t711 = (v6728 << 0x5)
  t712 = (v6752 ^ 0x1fffff)
  t713 = (v6800 ^ v6792)
  t714 = ~(v6784)
  t715 = (v6816 & 0x86a8ae3e)
  t716 = (v6821 + v6821)
  t717 = extract<31:0>((v6809 + v6819))
  t718 = (v6838 - v6829)
  t719 = extract<31:24>(v6665)
  t720 = extract<23:16>(v6665)
  t721 = extract<15:8>(v6665)
  t722 = (v6665 >> 0x10)
  t723 = (v6665 >> 0x15)
  t724 = (v6871 ^ v6863)
  t725 = (v6665 >> 0x8)
  t726 = (v6665 >> 0x3)
  t727 = (v6899 ^ v6889)
  t728 = (v6907 ^ v6879)
  t729 = (v6665 >> 0x14)
  t730 = (v6665 >> 0x2)
  t731 = (v6935 ^ v6925)
  t732 = (v6665 >> 0x7)
  t733 = (v6665 >> 0xf)
  t734 = (v6963 ^ v6953)
  t735 = (v6971 ^ v6943)
  t736 = ~(v6979)
  t737 = (v6996 & 0x86a)
  t738 = (v6808 & 0x1fffff)
  t739 = (v6838 & 0x1fffff)
  t740 = (v6843 & 0x1fffff)
  t741 = (v7015 - v7023)
  t742 = (v7015 - v7007)
  t743 = ~(v6915)
  t744 = (extract<31:0>(v7067) - extract<31:0>(v7048))
  t745 = (v7085 << 0x15)
  t746 = (v7094 | v7023)
  t747 = extract<63:56>(v7350)
  t748 = extract<55:48>(v7350)
  t749 = extract<47:40>(v7350)
  t750 = extract<39:32>(v7350)
  t751 = extract<31:24>(v7350)
  t752 = extract<23:16>(v7350)
  t753 = extract<15:8>(v7350)
  t754 = extract<63:56>(v7385)
  t755 = extract<55:48>(v7385)
  t756 = extract<47:40>(v7385)
  t757 = extract<39:32>(v7385)
  t758 = extract<31:24>(v7385)
  t759 = extract<23:16>(v7385)
  t760 = extract<15:8>(v7385)
  t761 = extract<63:56>(v7465)
  t762 = extract<55:48>(v7465)
  t763 = extract<47:40>(v7465)
  t764 = extract<39:32>(v7465)
  t765 = extract<31:24>(v7465)
  t766 = extract<23:16>(v7465)
  t767 = extract<15:8>(v7465)
  t768 = (extract<31:0>(v7485) & extract<31:0>(v7403))
  t769 = extract<63:56>(v7488)
  t770 = extract<55:48>(v7488)
  t771 = extract<47:40>(v7488)
  t772 = extract<39:32>(v7488)
  t773 = extract<31:24>(v7487)
  t774 = extract<23:16>(v7487)
  t775 = extract<15:8>(v7487)
  t776 = (v5517 & 0x1)
  t777 = (0x1 & v7841)
  t778 = extract<63:56>(v7852)
  t779 = extract<55:48>(v7852)
  t780 = extract<47:40>(v7852)
  t781 = extract<39:32>(v7852)
  t782 = extract<31:24>(v7851)
  t783 = extract<23:16>(v7851)
  t784 = extract<15:8>(v7851)
  t785 = extract<63:56>(v7923)
  t786 = extract<55:48>(v7923)
  t787 = extract<47:40>(v7923)
  t788 = extract<39:32>(v7923)
  t789 = extract<31:24>(v7923)
  t790 = extract<23:16>(v7923)
  t791 = extract<15:8>(v7923)
  t792 = extract<63:56>(v8210)
  t793 = extract<55:48>(v8210)
  t794 = extract<47:40>(v8210)
  t795 = extract<39:32>(v8210)
  t796 = extract<31:24>(v8210)
  t797 = extract<23:16>(v8210)
  t798 = extract<15:8>(v8210)
  t799 = extract<63:56>(v8293)
  t800 = extract<55:48>(v8293)
  t801 = extract<47:40>(v8293)
  t802 = extract<39:32>(v8293)
  t803 = extract<31:24>(v8293)
  t804 = extract<23:16>(v8293)
  t805 = extract<15:8>(v8293)
  t806 = (v8908 - v8915)
  t807 = extract<31:24>(v7102)
  t808 = extract<23:16>(v7102)
  t809 = extract<15:8>(v7102)
  t810 = (v8993 - v9000)
  t811 = (v9067 - v9074)
  t812 = extract<31:0>(v9010)
  t813 = ((((v9008 == 1) ? 0x1 : 0x0) & ((v8923 == 1) ? 0x1 : 0x0)) & ((v9082 == 1) ? 0x1 : 0x0))
  t814 = zext<?>(v9223)
  t815 = (v9224 & 0x1)
  t816 = extract<63:56>(v9228)
  t817 = extract<55:48>(v9228)
  t818 = extract<47:40>(v9228)
  t819 = extract<39:32>(v9228)
  t820 = extract<31:24>(v9227)
  t821 = extract<23:16>(v9227)
  t822 = extract<15:8>(v9227)
  t823 = extract<63:56>(v9252)
  t824 = extract<55:48>(v9252)
  t825 = extract<47:40>(v9252)
  t826 = extract<39:32>(v9252)
  t827 = extract<31:24>(v9252)
  t828 = extract<23:16>(v9252)
  t829 = extract<15:8>(v9252)
  t830 = (v6665 << 0x7)
  t831 = (v9351 ^ v6665)
  t832 = (v9369 >> 0x7)
  t833 = (v9396 ^ v9369)
  t834 = (v9404 << 0xb)
  t835 = (v9433 ^ v9404)
  t836 = ~(v9441)
  t837 = extract<63:56>(v9730)
  t838 = extract<55:48>(v9730)
  t839 = extract<47:40>(v9730)
  t840 = extract<39:32>(v9730)
  t841 = extract<31:24>(v9730)
  t842 = extract<23:16>(v9730)
  t843 = extract<15:8>(v9730)
  t844 = (extract<31:0>(v9879) ^ extract<31:0>(v9901))
  t845 = (0x9d11c95d * v9908)
  t846 = (extract<31:0>(v9930) ^ extract<31:0>(v9952))
  t847 = (0x25d8a335 * v9959)
  t848 = (v9967 ^ v9916)
  t849 = extract<31:0>(v9980)
  t850 = extract<63:56>(v10311)
  t851 = extract<55:48>(v10311)
  t852 = extract<47:40>(v10311)
  t853 = extract<39:32>(v10311)
  t854 = extract<31:24>(v10311)
  t855 = extract<23:16>(v10311)
  t856 = extract<15:8>(v10311)
  t857 = extract<63:56>(v9741)
  t858 = extract<55:48>(v9741)
  t859 = extract<47:40>(v9741)
  t860 = extract<39:32>(v9741)
  t861 = extract<31:24>(v9741)
  t862 = extract<23:16>(v9741)
  t863 = extract<15:8>(v9741)
  t864 = extract<63:56>(v9778)
  t865 = extract<55:48>(v9778)
  t866 = extract<47:40>(v9778)
  t867 = extract<39:32>(v9778)
  t868 = extract<31:24>(v9778)
  t869 = extract<23:16>(v9778)
  t870 = extract<15:8>(v9778)
  t871 = extract<63:56>(v9812)
  t872 = extract<55:48>(v9812)
  t873 = extract<47:40>(v9812)
  t874 = extract<39:32>(v9812)
  t875 = extract<31:24>(v9812)
  t876 = extract<23:16>(v9812)
  t877 = extract<15:8>(v9812)
  t878 = extract<63:56>(v10274)
  t879 = extract<55:48>(v10274)
  t880 = extract<47:40>(v10274)
  t881 = extract<39:32>(v10274)
  t882 = extract<31:24>(v10274)
  t883 = extract<23:16>(v10274)
  t884 = extract<15:8>(v10274)
  t885 = extract<63:56>(v10444)
  t886 = extract<55:48>(v10444)
  t887 = extract<47:40>(v10444)
  t888 = extract<39:32>(v10444)
  t889 = extract<31:24>(v10444)
  t890 = extract<23:16>(v10444)
  t891 = extract<15:8>(v10444)
  t892 = extract<63:56>(v10594)
  t893 = extract<55:48>(v10594)
  t894 = extract<47:40>(v10594)
  t895 = extract<39:32>(v10594)
  t896 = extract<31:24>(v10594)
  t897 = extract<23:16>(v10594)
  t898 = extract<15:8>(v10594)
  t899 = extract<31:0>(v10658)
  t900 = ((((v8923 == 1) ? 0x1 : 0x0) & ((v9082 == 1) ? 0x1 : 0x0)) & ((v9008 == 1) ? 0x1 : 0x0))
  t901 = zext<?>(v10679)
  t902 = (v10680 & 0x1)
  t903 = (v10683 | 0x1)
  t904 = (((v5422 == 1) ? 0x1 : 0x0) & (((v5502 == 1) ? 0x1 : 0x0) & 0x1))
  t905 = zext<?>(v10755)
  t906 = (v10756 & 0x1)
  t907 = (v10761 | v10711)
  t908 = extract<63:56>(v10809)
  t909 = extract<55:48>(v10809)
  t910 = extract<47:40>(v10809)
  t911 = extract<39:32>(v10809)
  t912 = extract<31:24>(v10809)
  t913 = extract<23:16>(v10809)
  t914 = extract<15:8>(v10809)
  t915 = extract<63:56>(v10801)
  t916 = extract<55:48>(v10801)
  t917 = extract<47:40>(v10801)
  t918 = extract<39:32>(v10801)
  t919 = extract<31:24>(v10801)
  t920 = extract<23:16>(v10801)
  t921 = extract<15:8>(v10801)
  t922 = extract<63:56>(v10960)
  t923 = extract<55:48>(v10960)
  t924 = extract<47:40>(v10960)
  t925 = extract<39:32>(v10960)
  t926 = extract<31:24>(v10960)
  t927 = extract<23:16>(v10960)
  t928 = extract<15:8>(v10960)
  t929 = extract<63:56>(v11109)
  t930 = extract<55:48>(v11109)
  t931 = extract<47:40>(v11109)
  t932 = extract<39:32>(v11109)
  t933 = extract<31:24>(v11109)
  t934 = extract<23:16>(v11109)
  t935 = extract<15:8>(v11109)
  t936 = concat(v10818, v10819, v10820, v10821, v10822, v10823, v10824, v10825, v10829, v10830, v10831, v10832, v10833, v10834, v10835, v10836)
  t937 = extract<7:0>(v11374)
  t938 = (0x2 * extract<7:0>(v11374))
  t939 = (0x3 * extract<7:0>(v11374))
  t940 = (0x4 * extract<7:0>(v11374))
  t941 = (0x5 * extract<7:0>(v11374))
  t942 = (0x6 * extract<7:0>(v11374))
  t943 = (0x7 * extract<7:0>(v11374))
  t944 = (0x8 * extract<7:0>(v11374))
  t945 = (0x9 * extract<7:0>(v11374))
  t946 = (0xa * extract<7:0>(v11374))
  t947 = (0xb * extract<7:0>(v11374))
  t948 = (0xc * extract<7:0>(v11374))
  t949 = (0xd * extract<7:0>(v11374))
  t950 = (0xe * extract<7:0>(v11374))
  t951 = (0xf * extract<7:0>(v11374))
  t952 = (0x10 * extract<7:0>(v11374))
  t953 = (0x11 * extract<7:0>(v11374))
  t954 = (0x12 * extract<7:0>(v11374))
  t955 = (0x13 * extract<7:0>(v11374))
  t956 = (0x14 * extract<7:0>(v11374))
  t957 = (0x15 * extract<7:0>(v11374))
  t958 = (0x16 * extract<7:0>(v11374))
  t959 = (0x17 * extract<7:0>(v11374))
  t960 = (0x18 * extract<7:0>(v11374))
  t961 = (0x19 * extract<7:0>(v11374))
  t962 = (0x1a * extract<7:0>(v11374))
  t963 = (0x1b * extract<7:0>(v11374))
  t964 = (0x1c * extract<7:0>(v11374))
  t965 = (0x1d * extract<7:0>(v11374))
  t966 = (0x1e * extract<7:0>(v11374))
  t967 = (0x1f * extract<7:0>(v11374))
  t968 = (0x20 * extract<7:0>(v11374))
  t969 = (0x21 * extract<7:0>(v11374))
  t970 = (0x22 * extract<7:0>(v11374))
  t971 = (0x23 * extract<7:0>(v11374))
  t972 = (0x24 * extract<7:0>(v11374))
  t973 = (0x25 * extract<7:0>(v11374))
  t974 = (0x26 * extract<7:0>(v11374))
  t975 = (0x27 * extract<7:0>(v11374))
  t976 = (0x28 * extract<7:0>(v11374))
  t977 = (0x29 * extract<7:0>(v11374))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c0c7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141989773: mov rbp, rsp
    rbp = v2770;

    // 0x14198977d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141989788: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141989790: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1419897d0: mov rdx, rcx
    rdx = v2851;

    // 0x1419897d3: mov rdi, rcx
    rdi = v2851;

    // 0x1419897d9: mov rcx, rdx
    rcx = v2857;

    // 0x1419897dc: mov r11, rdx
    r11 = v2857;

    // 0x1419897f3: imul rdx, rsi
    rdx = v2890;

    // 0x1419897f7: mov rbx, rsi
    rbx = v2849;

    // 0x141989849: add rcx, qword ptr [r12 + 0x170]
    rcx = t1;

    // 0x14198985c: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x141989868: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141989874: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141989879: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141989885: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141989894: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1419898a3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1419898af: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1419898bb: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1419898d9: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1419898e8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141989936: mov rsi, r14
    rsi = v2805;

    // 0x141989950: mov r15, rsi
    r15 = v3238;

    // 0x141989960: imul rsi, rcx
    rsi = v3267;

    // 0x141989975: mov rax, r11
    rax = v2867;

    // 0x14198998f: imul rdx, rbx
    rdx = v3311;

    // 0x1419899b9: imul rdi, rcx
    rdi = v3361;

    // 0x1419899bd: mov r11, rcx
    r11 = v3223;

    // 0x1419899e4: mov rcx, r8
    rcx = v2807;

    // 0x141989a07: imul rdi, r11
    rdi = v3448;

    // 0x141989a33: imul rax, rbx
    rax = v3519;

    // 0x141989a44: mov rdx, rcx
    rdx = v3428;

    // 0x141989a96: imul rdi, rcx
    rdi = v3628;

    // 0x141989aaa: imul rdi, r11
    rdi = v3658;

    // 0x141989ac7: imul rax, r10
    rax = t2;

    // 0x141989acb: mov edx, eax
    rdx = t3;

    // 0x141989acd: and edx, ecx
    rdx = t4;

    // 0x141989ad2: lea r15d, [rax + r13]
    r15 = t5;

    // 0x141989ad6: and r15d, ecx
    r15 = t6;

    // 0x141989ad9: lea edi, [rax + r13]
    rdi = t7;

    // 0x141989add: add edi, 0x14
    rdi = t8;

    // 0x141989ae0: mov r10, rax
    r10 = v3685;

    // 0x141989ae3: and edi, ecx
    rdi = t9;

    // 0x141989aec: mov r12, r13
    r12 = v3670;

    // 0x141989afb: mov r9, rax
    r9 = v3685;

    // 0x141989b05: shr r9, 0x1a
    r9 = t10;

    // 0x141989b09: mov eax, r9d
    rax = t11;

    // 0x141989b0c: and eax, ecx
    rax = t12;

    // 0x141989b0e: mov ebx, eax
    rbx = t12;

    // 0x141989b1e: seta sil
    rsi = t13;

    // 0x141989b22: lea r8d, [rsi + r12]
    r8 = t14;

    // 0x141989b26: lea ecx, [r8 + r9]
    rcx = t15;

    // 0x141989b2a: and ecx, r14d
    rcx = t16;

    // 0x141989b30: mov r15d, r8d
    r15 = t14;

    // 0x141989b33: adc r15d, r9d
    r15 = t17;

    // 0x141989b36: mov eax, r15d
    rax = t17;

    // 0x141989b39: shl r15, 0x1a
    r15 = t18;

    // 0x141989b3d: or rdi, r15
    rdi = t19;

    // 0x141989b40: and eax, r14d
    rax = t20;

    // 0x141989b43: mov r14, r13
    r14 = v3670;

    // 0x141989b4a: mov r15, r10
    r15 = v3730;

    // 0x141989b4d: shr r15, 0x34
    r15 = t21;

    // 0x141989b56: adc dx, r15w
    rdx = t22;

    // 0x141989b5e: seta al
    rax = t23;

    // 0x141989b6a: sete cl
    rcx = t24;

    // 0x141989b6d: and ecx, esi
    rcx = t25;

    // 0x141989b6f: or ecx, eax
    rcx = t26;

    // 0x141989b71: add ecx, edx
    rcx = t27;

    // 0x141989b73: shl rcx, 0x34
    rcx = t28;

    // 0x141989b81: and rdi, rax
    rdi = t29;

    // 0x141989b84: or rdi, rcx
    rdi = t30;

    // 0x141989b87: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3575;

    // 0x141989b8e: mov cl, byte ptr [rbp - 0x10]
    rcx = t31;

    // 0x141989b91: or cl, bl
    rcx = t32;

    // 0x141989b9a: sub rax, rdi
    rax = t33;

    // 0x141989ba4: imul rax, rcx
    rax = v4022;

    // 0x141989bd3: mov rdx, r8
    rdx = v4049;

    // 0x141989bd6: mov r13, r8
    r13 = v4049;

    // 0x141989c11: mov r11, r13
    r11 = v4082;

    // 0x141989c18: mov r12, r11
    r12 = v4181;

    // 0x141989c5c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3389;

    // 0x141989c6d: mov rax, r8
    rax = v4300;

    // 0x141989c7d: imul rax, rcx
    rax = v4304;

    // 0x141989c92: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3428;

    // 0x141989c99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3263;

    // 0x141989cbd: imul rcx, qword ptr [rbp - 0x90]
    rcx = v4365;

    // 0x141989cd5: imul rdx, rbx
    rdx = v4404;

    // 0x141989ce9: imul rdx, rdi
    rdx = v4434;

    // 0x141989cf1: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3685;

    // 0x141989cf8: lea edx, [rsi + r11]
    rdx = t34;

    // 0x141989d01: and edx, ecx
    rdx = t35;

    // 0x141989d03: lea ebx, [rsi + r11]
    rbx = t36;

    // 0x141989d07: add ebx, 0x14
    rbx = t37;

    // 0x141989d0a: and ebx, ecx
    rbx = t38;

    // 0x141989d11: mov rcx, rsi
    rcx = v4446;

    // 0x141989d14: mov r12, rsi
    r12 = v4446;

    // 0x141989d2b: seta al
    rax = t39;

    // 0x141989d2e: add ecx, eax
    rcx = t40;

    // 0x141989d30: lea esi, [rcx + r9]
    rsi = t41;

    // 0x141989d34: and esi, edi
    rsi = t42;

    // 0x141989d38: adc r9d, ecx
    r9 = t43;

    // 0x141989d3b: mov edx, r9d
    rdx = t43;

    // 0x141989d3e: shl r9, 0x1a
    r9 = t44;

    // 0x141989d42: or rbx, r9
    rbx = t45;

    // 0x141989d45: and edx, edi
    rdx = t46;

    // 0x141989d47: mov rdi, r12
    rdi = v4487;

    // 0x141989d59: adc dx, r15w
    rdx = t47;

    // 0x141989d62: seta dil
    rdi = t48;

    // 0x141989d6e: sete sil
    rsi = t49;

    // 0x141989d72: and esi, eax
    rsi = t50;

    // 0x141989d74: or esi, edi
    rsi = t51;

    // 0x141989d76: add esi, edx
    rsi = t52;

    // 0x141989d78: shl rsi, 0x34
    rsi = t53;

    // 0x141989d7c: and rbx, r10
    rbx = t54;

    // 0x141989d7f: or rbx, rsi
    rbx = t55;

    // 0x141989d89: mov rax, r8
    rax = v4300;

    // 0x141989d8c: sub rax, rbx
    rax = t56;

    // 0x141989d8f: imul rax, qword ptr [rbp - 0x10]
    rax = v4726;

    // 0x141989e1a: mov r14, r13
    r14 = v4216;

    // 0x141989e72: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3428;

    // 0x141989e80: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2805;

    // 0x141989e94: mov r10, r11
    r10 = v4448;

    // 0x141989e97: xor r10, r9
    r10 = t57;

    // 0x141989e9a: imul r10, r9
    r10 = t58;

    // 0x141989e9e: mov rcx, r10
    rcx = v5128;

    // 0x141989ea1: shr rcx, 0x3c
    rcx = t59;

    // 0x141989ea5: mov rdx, r10
    rdx = v5128;

    // 0x141989ea8: shr rdx, 0x20
    rdx = t60;

    // 0x141989eac: shr rdx, cl
    rdx = t61;

    // 0x141989ebc: xor rdx, r10
    rdx = t62;

    // 0x141989ebf: imul rdx, r9
    rdx = t63;

    // 0x141989ecd: mov r9, r11
    r9 = v4448;

    // 0x141989ed0: xor r9, rsi
    r9 = t64;

    // 0x141989ed3: imul r9, rsi
    r9 = t65;

    // 0x141989ed7: mov rcx, r9
    rcx = v5189;

    // 0x141989eda: shr rcx, 0x3c
    rcx = t66;

    // 0x141989ede: mov r8, r9
    r8 = v5189;

    // 0x141989ee1: shr r8, 0x20
    r8 = t67;

    // 0x141989ee5: shr r8, cl
    r8 = t68;

    // 0x141989ee8: xor r8, r9
    r8 = t69;

    // 0x141989eeb: imul r8, rsi
    r8 = t70;

    // 0x141989eef: xor rdx, r8
    rdx = t71;

    // 0x141989efc: mov r9, r11
    r9 = v4448;

    // 0x141989eff: xor r9, rdi
    r9 = t72;

    // 0x141989f02: imul r9, rdi
    r9 = t73;

    // 0x141989f06: mov rcx, r9
    rcx = v5247;

    // 0x141989f09: shr rcx, 0x3c
    rcx = t74;

    // 0x141989f0d: mov r10, r9
    r10 = v5247;

    // 0x141989f10: shr r10, 0x20
    r10 = t75;

    // 0x141989f14: shr r10, cl
    r10 = t76;

    // 0x141989f21: xor rcx, rdx
    rcx = t77;

    // 0x141989f24: xor r10, r9
    r10 = t78;

    // 0x141989f27: imul r10, rdi
    r10 = t79;

    // 0x141989f2b: xor r10, r8
    r10 = t80;

    // 0x141989f3c: xor rdx, r10
    rdx = t81;

    // 0x141989f6b: mov r9, rbx
    r9 = v5088;

    // 0x141989f73: or rdx, rcx
    rdx = t82;

    // 0x141989f76: sete sil
    rsi = t83;

    // 0x141989f7a: mov ebx, esi
    rbx = t84;

    // 0x141989f89: mov rsi, r11
    rsi = v4448;

    // 0x141989f8c: xor rsi, rdx
    rsi = t85;

    // 0x141989f8f: imul rsi, rdx
    rsi = t86;

    // 0x141989f93: mov rcx, rsi
    rcx = v5447;

    // 0x141989f96: shr rcx, 0x3c
    rcx = t87;

    // 0x141989f9a: mov rdi, rsi
    rdi = v5447;

    // 0x141989f9d: shr rdi, 0x20
    rdi = t88;

    // 0x141989fa1: shr rdi, cl
    rdi = t89;

    // 0x141989fa4: xor rdi, rsi
    rdi = t90;

    // 0x141989fa7: imul rdi, rdx
    rdi = t91;

    // 0x141989fab: xor rdi, r8
    rdi = t92;

    // 0x141989fc0: sete cl
    rcx = t93;

    // 0x141989fc6: mov edx, ebx
    rdx = t84;

    // 0x141989fc8: and edx, ecx
    rdx = t94;

    // 0x141989fce: imul rdx, r15
    rdx = t95;

    // 0x141989fe9: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x141989ff0: add r8, rdx
    r8 = t96;

    // 0x141989ff7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2902;

    // 0x141989ffe: imul r8, rsi
    r8 = v5570;

    // 0x14198a002: sub rcx, r8
    rcx = t97;

    // 0x14198a005: add r8, rax
    r8 = t98;

    // 0x14198a008: imul rcx, qword ptr [rbp - 0x98]
    rcx = v5592;

    // 0x14198a01d: sub rax, r8
    rax = t99;

    // 0x14198a020: sub rax, rcx
    rax = t100;

    // 0x14198a02d: add rdx, rax
    rdx = t101;

    // 0x14198a030: add r8, rdi
    r8 = t102;

    // 0x14198a033: add r8, rcx
    r8 = t103;

    // 0x14198a036: imul rdx, qword ptr [rbp - 0x80]
    rdx = v5639;

    // 0x14198a03b: add r8, rdx
    r8 = t104;

    // 0x14198a042: mov r13, qword ptr [rbp - 0x118]
    r13 = v3133;

    // 0x14198a049: mov rax, qword ptr [rbp - 0x68]
    rax = v3094;

    // 0x14198a04d: sub r13, rax
    r13 = t105;

    // 0x14198a050: imul r13, rsi
    r13 = v5690;

    // 0x14198a054: add r13, rax
    r13 = t106;

    // 0x14198a05c: mov rax, qword ptr [rbp - 0x28]
    rax = v3081;

    // 0x14198a060: mov rbx, rax
    rbx = v5712;

    // 0x14198a074: mov rsi, rcx
    rsi = v5737;

    // 0x14198a086: add rsi, rdx
    rsi = v5750;

    // 0x14198a090: mov r14, rdx
    r14 = v5773;

    // 0x14198a097: add r14, rsi
    r14 = v5765;

    // 0x14198a0da: mov rdi, r14
    rdi = v5786;

    // 0x14198a134: mov rax, qword ptr [rbp - 0x28]
    rax = v3081;

    // 0x14198a158: mov rbx, r8
    rbx = v5803;

    // 0x14198a1ed: mov rax, qword ptr [rbp - 0xc0]
    rax = v4049;

    // 0x14198a1f4: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4446;

    // 0x14198a21e: mov r15, r11
    r15 = v6275;

    // 0x14198a221: btr r15, 0x3f
    r15 = v6416;

    // 0x14198a22d: sub r15, r13
    r15 = t107;

    // 0x14198a230: imul r15, qword ptr [rbp - 0x80]
    r15 = v6439;

    // 0x14198a235: add r15, r13
    r15 = t108;

    // 0x14198a251: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4500;

    // 0x14198a25a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4095;

    // 0x14198a263: mov r8, rdx
    r8 = v6498;

    // 0x14198a271: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4181;

    // 0x14198a2ba: imul rax, qword ptr [rbp - 0xd0]
    rax = v6642;

    // 0x14198a2c9: imul ebx, dword ptr [rbp - 0x108], 0xce638feb
    rbx = t109;

    // 0x14198a2d3: mov ecx, ebx
    rcx = t109;

    // 0x14198a2d5: shr ecx, 0x11
    rcx = t110;

    // 0x14198a2d8: mov edi, ebx
    rdi = t109;

    // 0x14198a2da: shr edi, 4
    rdi = t111;

    // 0x14198a2dd: mov esi, ebx
    rsi = t109;

    // 0x14198a2df: shl esi, 0xd
    rsi = t112;

    // 0x14198a2e2: mov eax, edi
    rax = t111;

    // 0x14198a2e4: and eax, 0x7fff
    rax = t113;

    // 0x14198a2e9: mov edx, ebx
    rdx = t109;

    // 0x14198a2eb: xor edx, esi
    rdx = t114;

    // 0x14198a2ed: xor edx, eax
    rdx = t115;

    // 0x14198a2ef: xor edx, ecx
    rdx = t116;

    // 0x14198a2f1: xor ecx, ebx
    rcx = t117;

    // 0x14198a2f3: xor eax, ecx
    rax = t118;

    // 0x14198a2f5: xor eax, esi
    rax = t119;

    // 0x14198a2f7: xor esi, edi
    rsi = t120;

    // 0x14198a2f9: xor esi, ecx
    rsi = t121;

    // 0x14198a2fb: shl esi, 5
    rsi = t122;

    // 0x14198a2fe: xor esi, edx
    rsi = t123;

    // 0x14198a300: shl edx, 5
    rdx = t124;

    // 0x14198a303: xor eax, r14d
    rax = t125;

    // 0x14198a306: xor eax, edx
    rax = t126;

    // 0x14198a308: not esi
    rsi = t127;

    // 0x14198a30a: mov r13, qword ptr [rbp - 0x48]
    r13 = v4329;

    // 0x14198a30e: and esi, r13d
    rsi = t128;

    // 0x14198a311: add esi, esi
    rsi = t129;

    // 0x14198a313: lea ecx, [rax + r13]
    rcx = t130;

    // 0x14198a317: mov edx, ecx
    rdx = t130;

    // 0x14198a319: sub ecx, esi
    rcx = t131;

    // 0x14198a31b: mov edi, ebx
    rdi = t109;

    // 0x14198a323: mov esi, ebx
    rsi = t109;

    // 0x14198a325: shr esi, 0x10
    rsi = t132;

    // 0x14198a328: shr ebx, 0x15
    rbx = t133;

    // 0x14198a32b: xor ebx, esi
    rbx = t134;

    // 0x14198a32d: mov esi, edi
    rsi = t109;

    // 0x14198a32f: shr esi, 8
    rsi = t135;

    // 0x14198a332: mov r12d, edi
    r12 = t109;

    // 0x14198a335: shr r12d, 3
    r12 = t136;

    // 0x14198a339: xor r12d, esi
    r12 = t137;

    // 0x14198a33c: xor r12d, ebx
    r12 = t138;

    // 0x14198a33f: mov esi, edi
    rsi = t109;

    // 0x14198a341: shr esi, 0x14
    rsi = t139;

    // 0x14198a344: mov ebx, edi
    rbx = t109;

    // 0x14198a346: shr ebx, 2
    rbx = t140;

    // 0x14198a349: xor ebx, esi
    rbx = t141;

    // 0x14198a34b: mov r8d, edi
    r8 = t109;

    // 0x14198a34e: shr r8d, 7
    r8 = t142;

    // 0x14198a352: mov esi, edi
    rsi = t109;

    // 0x14198a354: shr esi, 0xf
    rsi = t143;

    // 0x14198a357: xor esi, r8d
    rsi = t144;

    // 0x14198a35a: xor esi, ebx
    rsi = t145;

    // 0x14198a362: not esi
    rsi = t146;

    // 0x14198a364: and esi, ebx
    rsi = t147;

    // 0x14198a366: and eax, r14d
    rax = t148;

    // 0x14198a369: and edx, r14d
    rdx = t149;

    // 0x14198a36c: and ecx, r14d
    rcx = t150;

    // 0x14198a377: adc si, 0
    rsi = t151;

    // 0x14198a37d: not r12d
    r12 = t152;

    // 0x14198a380: adc r12w, bx
    r12 = t153;

    // 0x14198a384: mov rax, qword ptr [rbp - 0xe0]
    rax = v4706;

    // 0x14198a38b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4734;

    // 0x14198a399: sub r12d, esi
    r12 = t154;

    // 0x14198a39c: shl r12d, 0x15
    r12 = t155;

    // 0x14198a3a0: or r12d, ecx
    r12 = t156;

    // 0x14198a3ad: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3042;

    // 0x14198a3b1: mov rsi, rdx
    rsi = v7112;

    // 0x14198a3b4: xor rsi, rax
    rsi = t157;

    // 0x14198a3b7: imul rsi, rax
    rsi = t158;

    // 0x14198a3bb: mov rcx, rsi
    rcx = v7123;

    // 0x14198a3be: shr rcx, 0x3c
    rcx = t159;

    // 0x14198a3c2: mov rdi, rsi
    rdi = v7123;

    // 0x14198a3c5: shr rdi, 0x20
    rdi = t160;

    // 0x14198a3c9: shr rdi, cl
    rdi = t161;

    // 0x14198a3d6: mov r9, rdx
    r9 = v7112;

    // 0x14198a3d9: mov r10, rdx
    r10 = v7112;

    // 0x14198a3dc: xor r9, r8
    r9 = t162;

    // 0x14198a3df: imul r9, r8
    r9 = t163;

    // 0x14198a3e3: mov rcx, r9
    rcx = v7165;

    // 0x14198a3e6: shr rcx, 0x3c
    rcx = t164;

    // 0x14198a3ea: mov rdx, r9
    rdx = v7165;

    // 0x14198a3ed: shr rdx, 0x20
    rdx = t165;

    // 0x14198a3f1: shr rdx, cl
    rdx = t166;

    // 0x14198a3f4: xor rdi, rsi
    rdi = t167;

    // 0x14198a3f7: imul rdi, rax
    rdi = t168;

    // 0x14198a3fb: xor rdx, r9
    rdx = t169;

    // 0x14198a3fe: imul rdx, r8
    rdx = t170;

    // 0x14198a40c: mov r8, r10
    r8 = v7156;

    // 0x14198a40f: xor r8, rsi
    r8 = t171;

    // 0x14198a412: imul r8, rsi
    r8 = t172;

    // 0x14198a416: mov rcx, r8
    rcx = v7227;

    // 0x14198a419: shr rcx, 0x3c
    rcx = t173;

    // 0x14198a41d: mov rax, r8
    rax = v7227;

    // 0x14198a420: shr rax, 0x20
    rax = t174;

    // 0x14198a424: shr rax, cl
    rax = t175;

    // 0x14198a427: xor rax, r8
    rax = t176;

    // 0x14198a42a: imul rax, rsi
    rax = t177;

    // 0x14198a42e: xor rax, rdx
    rax = t178;

    // 0x14198a43b: mov r8, r10
    r8 = v7156;

    // 0x14198a43e: xor r8, rsi
    r8 = t179;

    // 0x14198a441: imul r8, rsi
    r8 = t180;

    // 0x14198a445: mov rcx, r8
    rcx = v7285;

    // 0x14198a448: shr rcx, 0x3c
    rcx = t181;

    // 0x14198a44c: mov r9, r8
    r9 = v7285;

    // 0x14198a44f: shr r9, 0x20
    r9 = t182;

    // 0x14198a453: shr r9, cl
    r9 = t183;

    // 0x14198a460: xor rcx, rax
    rcx = t184;

    // 0x14198a463: xor r9, r8
    r9 = t185;

    // 0x14198a466: imul r9, rsi
    r9 = t186;

    // 0x14198a46a: xor r9, rdx
    r9 = t187;

    // 0x14198a477: xor r8, r9
    r8 = t188;

    // 0x14198a47a: xor rdi, rdx
    rdi = t189;

    // 0x14198a48e: add rax, rdi
    rax = t190;

    // 0x14198a493: or r8, rcx
    r8 = t191;

    // 0x14198a49d: sete sil
    rsi = t192;

    // 0x14198a4ab: mov r9, r10
    r9 = v7156;

    // 0x14198a4ae: xor r9, r8
    r9 = t193;

    // 0x14198a4b1: imul r9, r8
    r9 = t194;

    // 0x14198a4b5: mov rcx, r9
    rcx = v7416;

    // 0x14198a4b8: shr rcx, 0x3c
    rcx = t195;

    // 0x14198a4bc: mov r11, r9
    r11 = v7416;

    // 0x14198a4bf: shr r11, 0x20
    r11 = t196;

    // 0x14198a4c3: shr r11, cl
    r11 = t197;

    // 0x14198a4c6: xor r11, r9
    r11 = t198;

    // 0x14198a4c9: imul r11, r8
    r11 = t199;

    // 0x14198a4cd: xor r11, rdx
    r11 = t200;

    // 0x14198a4da: xor rcx, r11
    rcx = t201;

    // 0x14198a4e9: sete cl
    rcx = t202;

    // 0x14198a4ec: and ecx, esi
    rcx = t203;

    // 0x14198a4ee: mov rdi, rcx
    rdi = v7488;

    // 0x14198a502: mov r10, qword ptr [rbp - 0x30]
    r10 = v4216;

    // 0x14198a506: mov r9, r10
    r9 = v7510;

    // 0x14198a510: mov rcx, r9
    rcx = v7521;

    // 0x14198a517: mov r8, r9
    r8 = v7521;

    // 0x14198a52b: mov rbx, r10
    rbx = v7510;

    // 0x14198a535: mov rcx, rbx
    rcx = v7561;

    // 0x14198a53c: mov rdx, rbx
    rdx = v7561;

    // 0x14198a554: imul rax, rdi
    rax = t204;

    // 0x14198a558: mov r15, qword ptr [rbp - 0x40]
    r15 = v3428;

    // 0x14198a55f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2902;

    // 0x14198a576: sub rsi, rax
    rsi = t205;

    // 0x14198a579: imul rsi, rcx
    rsi = v7642;

    // 0x14198a5a0: mov r9, r10
    r9 = v7510;

    // 0x14198a5aa: mov rcx, r9
    rcx = v7688;

    // 0x14198a5b1: mov r11, r9
    r11 = v7688;

    // 0x14198a5ee: mov rcx, r10
    rcx = v7760;

    // 0x14198a5f5: mov r9, r10
    r9 = v7760;

    // 0x14198a626: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5518;

    // 0x14198a62a: and edx, edi
    rdx = t206;

    // 0x14198a62f: and ecx, edx
    rcx = t207;

    // 0x14198a631: mov r9, rcx
    r9 = v7852;

    // 0x14198a642: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3685;

    // 0x14198a649: xor r8, rdx
    r8 = t208;

    // 0x14198a64c: imul r8, rdx
    r8 = t209;

    // 0x14198a650: mov rcx, r8
    rcx = v7883;

    // 0x14198a653: shr rcx, 0x3c
    rcx = t210;

    // 0x14198a657: mov rdi, r8
    rdi = v7883;

    // 0x14198a65a: shr rdi, 0x20
    rdi = t211;

    // 0x14198a65e: shr rdi, cl
    rdi = t212;

    // 0x14198a661: xor rdi, r8
    rdi = t213;

    // 0x14198a664: imul rdi, rdx
    rdi = t214;

    // 0x14198a668: xor rdi, qword ptr [rbp - 0x20]
    rdi = t215;

    // 0x14198a673: add rsi, rax
    rsi = t216;

    // 0x14198a676: mov rax, rdi
    rax = v7923;

    // 0x14198a679: sub rax, rsi
    rax = t217;

    // 0x14198a686: add r10, rax
    r10 = t218;

    // 0x14198a689: imul r10, r9
    r10 = t219;

    // 0x14198a68d: add r10, rsi
    r10 = t220;

    // 0x14198a6a9: mov rsi, rcx
    rsi = v7983;

    // 0x14198a6ac: mov rdx, rcx
    rdx = v7983;

    // 0x14198a6af: xor rsi, rax
    rsi = v7987;

    // 0x14198a6b6: mov rcx, rsi
    rcx = v8000;

    // 0x14198a6bd: mov r8, rsi
    r8 = v8000;

    // 0x14198a6d1: mov rbx, rdx
    rbx = v7991;

    // 0x14198a6d4: xor rbx, r11
    rbx = v8029;

    // 0x14198a6db: mov rcx, rbx
    rcx = v8040;

    // 0x14198a6e2: mov r14, rbx
    r14 = v8040;

    // 0x14198a714: mov r11, rdx
    r11 = v7991;

    // 0x14198a717: mov rdi, rdx
    rdi = v7991;

    // 0x14198a71a: xor r11, rsi
    r11 = v8107;

    // 0x14198a721: mov rcx, r11
    rcx = v8120;

    // 0x14198a728: mov rbx, r11
    rbx = v8120;

    // 0x14198a74c: mov r14, qword ptr [rbp - 0x98]
    r14 = v3575;

    // 0x14198a760: sub rsi, r10
    rsi = t221;

    // 0x14198a76a: imul rsi, rdx
    rsi = v8189;

    // 0x14198a783: mov rsi, rdi
    rsi = v8111;

    // 0x14198a786: mov r9, rdi
    r9 = v8111;

    // 0x14198a790: xor rsi, rax
    rsi = v8236;

    // 0x14198a797: mov rcx, rsi
    rcx = v8260;

    // 0x14198a79e: mov r11, rsi
    r11 = v8260;

    // 0x14198a7b2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5667;

    // 0x14198a7b6: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6451;

    // 0x14198a7e6: mov r11, r13
    r11 = v6819;

    // 0x14198a7f0: mov rcx, r11
    rcx = v8347;

    // 0x14198a7f7: mov rsi, r11
    rsi = v8347;

    // 0x14198a80e: mov rax, r13
    rax = v6819;

    // 0x14198a818: mov rcx, rax
    rcx = v8394;

    // 0x14198a81f: mov r11, rax
    r11 = v8394;

    // 0x14198a841: mov rdx, r13
    rdx = v6819;

    // 0x14198a84b: mov rcx, rdx
    rcx = v8456;

    // 0x14198a852: mov rbx, rdx
    rbx = v8456;

    // 0x14198a88d: mov rdi, r13
    rdi = v6819;

    // 0x14198a897: mov rcx, rdi
    rcx = v8539;

    // 0x14198a89e: mov rdx, rdi
    rdx = v8539;

    // 0x14198a8c9: mov rsi, r9
    rsi = v8240;

    // 0x14198a8cc: xor rsi, rdx
    rsi = v8595;

    // 0x14198a8d3: mov rcx, rsi
    rcx = v8606;

    // 0x14198a8da: mov rdi, rsi
    rdi = v8606;

    // 0x14198a8f2: mov rcx, rdi
    rcx = v8646;

    // 0x14198a8f5: sub rcx, r10
    rcx = t222;

    // 0x14198a8f8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8210;

    // 0x14198a8fc: sub rcx, rdi
    rcx = t223;

    // 0x14198a909: add r9, rcx
    r9 = t224;

    // 0x14198a921: mov rsi, rcx
    rsi = v8726;

    // 0x14198a932: mov r13, qword ptr [rbp - 0x70]
    r13 = v3042;

    // 0x14198a936: mov rdx, r13
    rdx = v8748;

    // 0x14198a939: xor rdx, r8
    rdx = t225;

    // 0x14198a93c: imul rdx, r8
    rdx = t226;

    // 0x14198a940: mov rcx, rdx
    rcx = v8759;

    // 0x14198a943: shr rcx, 0x3c
    rcx = t227;

    // 0x14198a947: mov rax, rdx
    rax = v8759;

    // 0x14198a94a: shr rax, 0x20
    rax = t228;

    // 0x14198a94e: shr rax, cl
    rax = t229;

    // 0x14198a951: xor rax, rdx
    rax = t230;

    // 0x14198a95e: mov r11, r13
    r11 = v8748;

    // 0x14198a961: xor r11, rdx
    r11 = t231;

    // 0x14198a964: imul r11, rdx
    r11 = t232;

    // 0x14198a968: mov rcx, r11
    rcx = v8806;

    // 0x14198a96b: shr rcx, 0x3c
    rcx = t233;

    // 0x14198a96f: mov r15, r11
    r15 = v8806;

    // 0x14198a972: shr r15, 0x20
    r15 = t234;

    // 0x14198a976: shr r15, cl
    r15 = t235;

    // 0x14198a979: imul rax, r8
    rax = t236;

    // 0x14198a97d: xor r15, r11
    r15 = t237;

    // 0x14198a980: imul r15, rdx
    r15 = t238;

    // 0x14198a988: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3428;

    // 0x14198a98c: mov r11, qword ptr [rbp - 0x80]
    r11 = v3389;

    // 0x14198a993: add rdi, r9
    rdi = v8674;

    // 0x14198a996: add rdi, r10
    rdi = t239;

    // 0x14198a9a3: sub r8, rdi
    r8 = t240;

    // 0x14198a9ad: imul r8, rcx
    r8 = v8883;

    // 0x14198a9b1: xor rax, r15
    rax = t241;

    // 0x14198a9c1: sete bl
    rbx = t242;

    // 0x14198a9d4: mov rax, r13
    rax = v8748;

    // 0x14198a9d7: xor rax, rsi
    rax = t243;

    // 0x14198a9da: imul rax, rsi
    rax = t244;

    // 0x14198a9de: mov rcx, rax
    rcx = v8942;

    // 0x14198a9e1: shr rcx, 0x3c
    rcx = t245;

    // 0x14198a9e5: mov rdx, rax
    rdx = v8942;

    // 0x14198a9e8: shr rdx, 0x20
    rdx = t246;

    // 0x14198a9ec: shr rdx, cl
    rdx = t247;

    // 0x14198a9ef: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6622;

    // 0x14198a9f3: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6650;

    // 0x14198a9fe: xor rdx, rax
    rdx = t248;

    // 0x14198aa01: imul rdx, rsi
    rdx = t249;

    // 0x14198aa05: xor rdx, r15
    rdx = t250;

    // 0x14198aa15: sete r14b
    r14 = t251;

    // 0x14198aa27: mov rdx, r13
    rdx = v8748;

    // 0x14198aa2a: xor rdx, rax
    rdx = t252;

    // 0x14198aa2d: imul rdx, rax
    rdx = t253;

    // 0x14198aa31: mov rcx, rdx
    rcx = v9027;

    // 0x14198aa34: shr rcx, 0x3c
    rcx = t254;

    // 0x14198aa38: mov rsi, rdx
    rsi = v9027;

    // 0x14198aa3b: shr rsi, 0x20
    rsi = t255;

    // 0x14198aa3f: shr rsi, cl
    rsi = t256;

    // 0x14198aa42: xor rsi, rdx
    rsi = t257;

    // 0x14198aa45: imul rsi, rax
    rsi = t258;

    // 0x14198aa49: xor rsi, r15
    rsi = t259;

    // 0x14198aa59: sete r12b
    r12 = t260;

    // 0x14198aa6e: mov rsi, r13
    rsi = v8748;

    // 0x14198aa71: xor rsi, rax
    rsi = t261;

    // 0x14198aa74: imul rsi, rax
    rsi = t262;

    // 0x14198aa78: mov rcx, rsi
    rcx = v9101;

    // 0x14198aa7b: shr rcx, 0x3c
    rcx = t263;

    // 0x14198aa7f: mov rdx, rsi
    rdx = v9101;

    // 0x14198aa82: shr rdx, 0x20
    rdx = t264;

    // 0x14198aa86: shr rdx, cl
    rdx = t265;

    // 0x14198aa89: xor rdx, rsi
    rdx = t266;

    // 0x14198aa8c: imul rdx, rax
    rdx = t267;

    // 0x14198aa90: xor rdx, r15
    rdx = t268;

    // 0x14198aa93: sub rdx, r10
    rdx = t269;

    // 0x14198aa96: sub rdx, qword ptr [rbp - 0x20]
    rdx = t270;

    // 0x14198aa9a: sub rdx, r9
    rdx = v9156;

    // 0x14198aa9d: sub rdx, r8
    rdx = t271;

    // 0x14198aaaa: add rax, rdx
    rax = t272;

    // 0x14198aaad: add rdi, qword ptr [rbp - 0x128]
    rdi = t273;

    // 0x14198aab4: add rdi, r8
    rdi = t274;

    // 0x14198aab7: mov ecx, r14d
    rcx = t275;

    // 0x14198aaba: and cl, bl
    rcx = t276;

    // 0x14198aabc: and cl, r12b
    rcx = t277;

    // 0x14198aabf: movzx ecx, cl
    rcx = t278;

    // 0x14198aac2: and ecx, r11d
    rcx = t279;

    // 0x14198aac5: imul rax, rcx
    rax = t280;

    // 0x14198aac9: mov r14, rcx
    r14 = v9228;

    // 0x14198aad0: add rdi, rax
    rdi = t281;

    // 0x14198aae1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3428;

    // 0x14198aae8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3014;

    // 0x14198aaef: sub rcx, rax
    rcx = t282;

    // 0x14198aafc: add rdx, rcx
    rdx = t283;

    // 0x14198aaff: imul rdx, qword ptr [rbp - 0x78]
    rdx = v9294;

    // 0x14198ab04: add rdx, rax
    rdx = t284;

    // 0x14198ab11: mov r11, qword ptr [rbp - 0x50]
    r11 = v2805;

    // 0x14198ab19: sub rax, rdx
    rax = t285;

    // 0x14198ab25: mov ebx, dword ptr [rbp - 0xb0]
    rbx = t109;

    // 0x14198ab2b: mov edi, ebx
    rdi = t109;

    // 0x14198ab2d: shl edi, cl
    rdi = t286;

    // 0x14198ab39: add rsi, rax
    rsi = t287;

    // 0x14198ab3c: xor edi, ebx
    rdi = t288;

    // 0x14198ab47: mov eax, edi
    rax = t288;

    // 0x14198ab49: shr eax, cl
    rax = t289;

    // 0x14198ab4b: xor eax, edi
    rax = t290;

    // 0x14198ab50: mov rbx, r8
    rbx = v9273;

    // 0x14198ab59: mov r8d, eax
    r8 = t290;

    // 0x14198ab5c: shl r8d, cl
    r8 = t291;

    // 0x14198ab5f: xor r8d, eax
    r8 = t292;

    // 0x14198ab62: not r8d
    r8 = t293;

    // 0x14198ab6f: imul rdi, r8
    rdi = t294;

    // 0x14198ab7d: mov r9, qword ptr [rbp - 0x130]
    r9 = v8111;

    // 0x14198ab84: mov r10, r9
    r10 = v9460;

    // 0x14198ab87: xor r10, rax
    r10 = v9458;

    // 0x14198ab8e: mov rcx, r10
    rcx = v9471;

    // 0x14198ab95: mov r8, r10
    r8 = v9471;

    // 0x14198ab9c: shr r8, cl
    r8 = v9486;

    // 0x14198abac: xor r9, r10
    r9 = v9507;

    // 0x14198abb3: mov rcx, r9
    rcx = v9516;

    // 0x14198abba: mov r15, r9
    r15 = v9516;

    // 0x14198abf0: imul rsi, qword ptr [rbp - 0x10]
    rsi = t295;

    // 0x14198abff: sub rax, rdx
    rax = t296;

    // 0x14198ac02: add rdi, rax
    rdi = t297;

    // 0x14198ac05: sub rdi, rsi
    rdi = t298;

    // 0x14198ac08: imul rdi, qword ptr [rbp - 0x30]
    rdi = v9612;

    // 0x14198ac0d: sub rcx, rdx
    rcx = t299;

    // 0x14198ac10: sub rcx, rsi
    rcx = t300;

    // 0x14198ac13: sub rcx, rdi
    rcx = t301;

    // 0x14198ac20: add r8, rcx
    r8 = t302;

    // 0x14198ac23: add rax, qword ptr [rbp - 0x118]
    rax = t303;

    // 0x14198ac2a: sub rax, rsi
    rax = t304;

    // 0x14198ac2d: add rsi, rdx
    rsi = t305;

    // 0x14198ac30: sub rax, rdi
    rax = t306;

    // 0x14198ac33: add rsi, rdi
    rsi = t307;

    // 0x14198ac3b: sub rax, r8
    rax = v9682;

    // 0x14198ac3e: add rsi, r8
    rsi = v9690;

    // 0x14198ac4b: add r13, rsi
    r13 = t308;

    // 0x14198ac4e: mov rcx, r14
    rcx = v9239;

    // 0x14198ac51: or rcx, qword ptr [rbp - 0x38]
    rcx = t309;

    // 0x14198ac55: imul rax, rcx
    rax = t310;

    // 0x14198ac59: add r13, rax
    r13 = t311;

    // 0x14198ac5c: mov r14, qword ptr [rbp - 0x120]
    r14 = v3146;

    // 0x14198ac63: mov rax, qword ptr [rbp - 0x148]
    rax = v3027;

    // 0x14198ac6a: sub r14, rax
    r14 = t312;

    // 0x14198ac6d: imul r14, rcx
    r14 = t313;

    // 0x14198ac71: mov rdx, rcx
    rdx = v9730;

    // 0x14198ac78: add r14, rax
    r14 = t314;

    // 0x14198ac7b: mov rax, qword ptr [rbp - 0x150]
    rax = v3068;

    // 0x14198ac82: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3410;

    // 0x14198ac89: sub rcx, rax
    rcx = t315;

    // 0x14198ac96: add r11, rcx
    r11 = t316;

    // 0x14198ac99: imul r11, rdx
    r11 = t317;

    // 0x14198ac9d: add r11, rax
    r11 = t318;

    // 0x14198acaa: mov r10, qword ptr [rbp - 0x110]
    r10 = v3055;

    // 0x14198acca: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4751;

    // 0x14198acdf: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3685;

    // 0x14198ace6: mov rax, rsi
    rax = v9868;

    // 0x14198ace9: xor rax, rdx
    rax = t319;

    // 0x14198acec: imul rax, rdx
    rax = t320;

    // 0x14198acf0: mov rcx, rax
    rcx = v9879;

    // 0x14198acf3: shr rcx, 0x3c
    rcx = t321;

    // 0x14198acf7: mov r12, rax
    r12 = v9879;

    // 0x14198acfa: shr r12, 0x20
    r12 = t322;

    // 0x14198acfe: shr r12, cl
    r12 = t323;

    // 0x14198ad01: xor eax, r12d
    rax = t324;

    // 0x14198ad04: imul edx, eax
    rdx = t325;

    // 0x14198ad11: xor rsi, rax
    rsi = t326;

    // 0x14198ad14: imul rsi, rax
    rsi = t327;

    // 0x14198ad18: mov rcx, rsi
    rcx = v9930;

    // 0x14198ad1b: shr rcx, 0x3c
    rcx = t328;

    // 0x14198ad1f: mov r12, rsi
    r12 = v9930;

    // 0x14198ad22: shr r12, 0x20
    r12 = t329;

    // 0x14198ad26: shr r12, cl
    r12 = t330;

    // 0x14198ad29: xor esi, r12d
    rsi = t331;

    // 0x14198ad2c: imul eax, esi
    rax = t332;

    // 0x14198ad2f: xor eax, edx
    rax = t333;

    // 0x14198ad31: xor al, 0x8f
    rax = t334;

    // 0x14198ad33: mov ecx, eax
    rcx = t335;

    // 0x14198ad53: imul r9, qword ptr [rbp - 0x88]
    r9 = t336;

    // 0x14198ad69: sub r12, r9
    r12 = t337;

    // 0x14198ad76: add rcx, r12
    rcx = t338;

    // 0x14198ad79: add rsi, rcx
    rsi = v10029;

    // 0x14198ad7c: imul rsi, qword ptr [rbp - 0x78]
    rsi = v10037;

    // 0x14198ad81: add rdx, rcx
    rdx = v10029;

    // 0x14198ad84: sub rdx, rsi
    rdx = t339;

    // 0x14198ad87: imul rdx, qword ptr [rbp - 0x10]
    rdx = t340;

    // 0x14198ad8c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3081;

    // 0x14198ad90: lea rax, [r12 + rbx]
    rax = v10019;

    // 0x14198ad94: sub rax, rsi
    rax = t341;

    // 0x14198ad97: sub rax, rdx
    rax = t342;

    // 0x14198ada4: add r8, rax
    r8 = t343;

    // 0x14198add0: add r15, rdi
    r15 = v10116;

    // 0x14198add3: add r15, r12
    r15 = t344;

    // 0x14198add6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8197;

    // 0x14198adda: imul r8, rdi
    r8 = v10091;

    // 0x14198adde: sub r15, rsi
    r15 = t345;

    // 0x14198ade1: sub r15, rdx
    r15 = t346;

    // 0x14198ade4: sub r15, r8
    r15 = t347;

    // 0x14198adf1: add rax, r15
    rax = t348;

    // 0x14198adf4: add rdx, rsi
    rdx = t349;

    // 0x14198adf7: sub rcx, rdx
    rcx = t350;

    // 0x14198adfa: add rcx, qword ptr [rbp - 0x68]
    rcx = t351;

    // 0x14198ae0c: add r9, rsi
    r9 = t352;

    // 0x14198ae0f: add r9, rdx
    r9 = t353;

    // 0x14198ae12: sub rcx, r8
    rcx = t354;

    // 0x14198ae15: add r9, r8
    r9 = t355;

    // 0x14198ae18: mov r8, qword ptr [rbp - 0x48]
    r8 = v8726;

    // 0x14198ae20: sub rcx, rax
    rcx = v10222;

    // 0x14198ae23: add r9, rax
    r9 = v10230;

    // 0x14198ae30: add rsi, r9
    rsi = t356;

    // 0x14198ae33: imul rcx, qword ptr [rbp - 0x50]
    rcx = t357;

    // 0x14198ae38: add rsi, rcx
    rsi = t358;

    // 0x14198ae3b: mov rax, rdi
    rax = v10136;

    // 0x14198ae44: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7465;

    // 0x14198ae4b: or rcx, qword ptr [rbp - 0xd8]
    rcx = t359;

    // 0x14198ae5c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9252;

    // 0x14198ae60: lea rcx, [r15 + rcx + 0x14f92]
    rcx = t360;

    // 0x14198ae6c: mov r12, qword ptr [rbp - 0x158]
    r12 = v2673;

    // 0x14198ae91: setne dl
    rdx = t361;

    // 0x14198ae94: mov r14, qword ptr [rbp - 0x78]
    r14 = v7622;

    // 0x14198ae98: or rdx, r14
    rdx = t362;

    // 0x14198ae9b: mov rsi, rdx
    rsi = v10385;

    // 0x14198ae9e: or rsi, rax
    rsi = t363;

    // 0x14198aea1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9228;

    // 0x14198aea5: or rsi, rcx
    rsi = t364;

    // 0x14198aea8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7852;

    // 0x14198aeac: or rsi, rbx
    rsi = t365;

    // 0x14198aeaf: or rsi, r8
    rsi = v10412;

    // 0x14198aeb2: mov r13, r8
    r13 = v10238;

    // 0x14198aebf: imul rdi, rsi
    rdi = t366;

    // 0x14198aecd: add r8, rdi
    r8 = t367;

    // 0x14198aed0: imul r8, qword ptr [rbp - 0x160]
    r8 = t368;

    // 0x14198aeee: mov r11, qword ptr [rbp - 0x168]
    r11 = v3120;

    // 0x14198af07: mov rdi, rdx
    rdi = v10469;

    // 0x14198af0e: add rdi, r9
    rdi = v10465;

    // 0x14198af27: add r8, rdx
    r8 = v10489;

    // 0x14198af2a: add r11, rdx
    r11 = v10489;

    // 0x14198af31: mov r10, rbx
    r10 = v10410;

    // 0x14198af34: add rdi, r8
    rdi = v10519;

    // 0x14198af37: sub r11, r8
    r11 = v10511;

    // 0x14198af3a: or rax, rcx
    rax = t369;

    // 0x14198af3d: or rax, r13
    rax = v10541;

    // 0x14198af44: add r11, rdi
    r11 = v10525;

    // 0x14198af59: imul rax, rsi
    rax = t370;

    // 0x14198af67: add rdx, rax
    rdx = t371;

    // 0x14198af6a: imul rdx, qword ptr [rbp - 0x120]
    rdx = t372;

    // 0x14198af7a: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3172;

    // 0x14198af92: mov r8, qword ptr [rbp - 0x178]
    r8 = v3159;

    // 0x14198afac: mov al, byte ptr [rbp - 0xa0]
    rax = t373;

    // 0x14198afb2: and al, byte ptr [rbp - 0xa8]
    rax = t374;

    // 0x14198afb8: and al, byte ptr [rbp - 0x58]
    rax = t375;

    // 0x14198afbb: mov ecx, eax
    rcx = t376;

    // 0x14198afbd: mov rax, qword ptr [rbp - 0x80]
    rax = v3389;

    // 0x14198afc1: mov r9, qword ptr [rbp - 0x98]
    r9 = v3575;

    // 0x14198afcb: movzx esi, cl
    rsi = t377;

    // 0x14198afce: and esi, eax
    rsi = t378;

    // 0x14198afd0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2902;

    // 0x14198afde: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3428;

    // 0x14198afe4: or esi, eax
    rsi = t379;

    // 0x14198afe6: mov ebx, dword ptr [rbp - 0x14]
    rbx = t380;

    // 0x14198afe9: and bl, dil
    rbx = t381;

    // 0x14198afec: mov eax, dword ptr [rbp - 0x18]
    rax = t382;

    // 0x14198afef: and al, bl
    rax = t383;

    // 0x14198aff1: mov bl, byte ptr [rbp - 0xc8]
    rbx = t384;

    // 0x14198aff7: or bl, byte ptr [rbp - 0xc0]
    rbx = t384;

    // 0x14198affd: or bl, byte ptr [rbp - 0xd0]
    rbx = t384;

    // 0x14198b003: movzx eax, al
    rax = t385;

    // 0x14198b009: and eax, edi
    rax = t386;

    // 0x14198b00b: or eax, esi
    rax = t387;

    // 0x14198b00d: or eax, r13d
    rax = t387;

    // 0x14198b014: mul rdx
    rax = t388;
    rdx = t389;

    // 0x14198b017: add rdx, r8
    rdx = v10789;

    // 0x14198b01a: add rax, qword ptr [rbp - 0x188]
    rax = t390;

    // 0x14198b021: adc rdx, qword ptr [rbp - 0x190]
    rdx = t391;

    // 0x14198b042: add rdi, qword ptr [rbp - 0xe8]
    rdi = t392;

    // 0x14198b049: mov r11, qword ptr [rbp - 0x88]
    r11 = v7488;

    // 0x14198b050: imul rdi, r11
    rdi = t393;

    // 0x14198b05e: sub rax, rdi
    rax = t394;

    // 0x14198b061: mov r8, r14
    r8 = v10383;

    // 0x14198b064: imul rax, r14
    rax = v10857;

    // 0x14198b072: imul rsi, r11
    rsi = t395;

    // 0x14198b076: lea rdx, [rsi + r15]
    rdx = t396;

    // 0x14198b07a: imul rdx, r14
    rdx = v10877;

    // 0x14198b07e: or r8, r11
    r8 = t397;

    // 0x14198b081: mov r14, qword ptr [rbp - 0x30]
    r14 = v8197;

    // 0x14198b085: or r8, r14
    r8 = t398;

    // 0x14198b088: mov rbx, r10
    rbx = v10523;

    // 0x14198b08b: or r8, r10
    r8 = t399;

    // 0x14198b08e: or r8, r13
    r8 = v10901;

    // 0x14198b091: imul r8, qword ptr [rbp - 0x198]
    r8 = t400;

    // 0x14198b0a6: sub r9, r8
    r9 = t401;

    // 0x14198b0b3: add r10, r9
    r10 = t402;

    // 0x14198b0b6: imul r10, qword ptr [rbp - 0x50]
    r10 = t403;

    // 0x14198b0c5: add r9, r8
    r9 = t404;

    // 0x14198b0c8: add r9, r10
    r9 = t405;

    // 0x14198b0d3: add rax, rdi
    rax = t406;

    // 0x14198b0d6: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7923;

    // 0x14198b0dd: sub r8, rax
    r8 = t407;

    // 0x14198b0ea: add rdi, r8
    rdi = t408;

    // 0x14198b0ed: imul rdi, rbx
    rdi = t409;

    // 0x14198b0fb: sub r9, rax
    r9 = t410;

    // 0x14198b0fe: sub r9, rdi
    r9 = t411;

    // 0x14198b101: imul r9, r14
    r9 = v11021;

    // 0x14198b105: mov r8, qword ptr [rbp - 0x60]
    r8 = v8646;

    // 0x14198b109: sub r8, rax
    r8 = t412;

    // 0x14198b10c: sub r8, rdi
    r8 = t413;

    // 0x14198b10f: sub r8, r9
    r8 = t414;

    // 0x14198b112: mov r10, r8
    r10 = v11051;

    // 0x14198b11f: add r8, r10
    r8 = t415;

    // 0x14198b122: add rax, qword ptr [rbp - 0x128]
    rax = t416;

    // 0x14198b129: add rax, rdi
    rax = t417;

    // 0x14198b12c: add rax, r9
    rax = t418;

    // 0x14198b139: add rdi, rax
    rdi = t419;

    // 0x14198b140: add rdi, r8
    rdi = v11097;

    // 0x14198b155: imul rax, r11
    rax = t420;

    // 0x14198b159: sub rsi, rdx
    rsi = t421;

    // 0x14198b166: add rdi, rsi
    rdi = t422;

    // 0x14198b169: imul rdi, rbx
    rdi = t423;

    // 0x14198b16d: sub rsi, rdi
    rsi = t424;

    // 0x14198b170: add r15, rsi
    r15 = t425;

    // 0x14198b173: imul r15, r14
    r15 = v11164;

    // 0x14198b177: sub rsi, r15
    rsi = t426;

    // 0x14198b184: add r8, rsi
    r8 = t427;

    // 0x14198b18b: sub rsi, r8
    rsi = v11176;

    // 0x14198b198: add r9, rsi
    r9 = t428;

    // 0x14198b19b: imul r9, qword ptr [rbp - 0x38]
    r9 = v11208;

    // 0x14198b1a0: sub rsi, r9
    rsi = t429;

    // 0x14198b1ad: add r10, rsi
    r10 = t430;

    // 0x14198b1b0: imul r10, qword ptr [rbp - 0x70]
    r10 = t431;

    // 0x14198b1b5: add rax, qword ptr [rbp - 0x110]
    rax = t432;

    // 0x14198b1bc: add rax, rdx
    rax = t433;

    // 0x14198b1bf: add rax, rdi
    rax = t434;

    // 0x14198b1c2: add rax, r15
    rax = t435;

    // 0x14198b1c5: add rax, r8
    rax = v11266;

    // 0x14198b1c8: add rax, r9
    rax = t436;

    // 0x14198b1cb: add rax, r10
    rax = t437;

    // 0x14198b1d8: add rdx, rax
    rdx = t438;

    // 0x14198b1db: add rdx, qword ptr [rbp - 0x28]
    rdx = t439;

    // 0x14198b1e6: pop rbp
    rbp = v2057;

    // 0x1403e687b: mov rsp, r12
    rsp = v10324;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9741;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9778;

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
    r9 = v9812;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10274;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10444;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10559;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10594;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t440;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10960;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e688b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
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
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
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
    *(uint8_t*)0x7fff001fee97 = t455;
    *(uint8_t*)0x7fff001fee96 = t456;
    *(uint8_t*)0x7fff001fee95 = t457;
    *(uint8_t*)0x7fff001fee94 = t458;
    *(uint8_t*)0x7fff001fee93 = t459;
    *(uint8_t*)0x7fff001fee92 = t460;
    *(uint8_t*)0x7fff001fee91 = t461;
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
    *(uint8_t*)0x7fff001feecf = t462;
    *(uint8_t*)0x7fff001feece = t463;
    *(uint8_t*)0x7fff001feecd = t464;
    *(uint8_t*)0x7fff001feecc = t465;
    *(uint8_t*)0x7fff001feecb = t466;
    *(uint8_t*)0x7fff001feeca = t467;
    *(uint8_t*)0x7fff001feec9 = t468;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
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
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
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
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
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
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t511;
    *(uint8_t*)0x7fff001fef9e = t512;
    *(uint8_t*)0x7fff001fef9d = t513;
    *(uint8_t*)0x7fff001fef9c = t514;
    *(uint8_t*)0x7fff001fef9b = t515;
    *(uint8_t*)0x7fff001fef9a = t516;
    *(uint8_t*)0x7fff001fef99 = t517;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t518;
    *(uint8_t*)0x7fff001fefb6 = t519;
    *(uint8_t*)0x7fff001fefb5 = t520;
    *(uint8_t*)0x7fff001fefb4 = t521;
    *(uint8_t*)0x7fff001fefb3 = t522;
    *(uint8_t*)0x7fff001fefb2 = t523;
    *(uint8_t*)0x7fff001fefb1 = t524;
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

    // 0x14048e998: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c0c90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c0ca1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141989772: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141989781: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xe7;
    *(uint8_t*)0x7fff001fed0e = 0x34;
    *(uint8_t*)0x7fff001fed0d = 0x40;
    *(uint8_t*)0x7fff001fed0c = 0x18;
    *(uint8_t*)0x7fff001fed0b = 0x5e;
    *(uint8_t*)0x7fff001fed0a = 0xbf;
    *(uint8_t*)0x7fff001fed09 = 0xe;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1419897af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7e1537ff843748a5;

    // 0x1419897c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7e1537ff843748a6;

    // 0x1419897df: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2857;

    // 0x14198980d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x22;
    *(uint8_t*)0x7fff001fecb6 = 0x8d;
    *(uint8_t*)0x7fff001fecb5 = 0x14;
    *(uint8_t*)0x7fff001fecb4 = 0xd8;
    *(uint8_t*)0x7fff001fecb3 = 0x20;
    *(uint8_t*)0x7fff001fecb2 = 0xf2;
    *(uint8_t*)0x7fff001fecb1 = 0xe9;
    *(uint64_t*)0x7fff001fecb0 = v2922;

    // 0x141989823: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x70;
    *(uint8_t*)0x7fff001fecae = 0xd4;
    *(uint8_t*)0x7fff001fecad = 0xf0;
    *(uint8_t*)0x7fff001fecac = 0xc9;
    *(uint8_t*)0x7fff001fecab = 0x86;
    *(uint8_t*)0x7fff001fecaa = 0xa8;
    *(uint8_t*)0x7fff001feca9 = 0xae;
    *(uint64_t*)0x7fff001feca8 = v2949;

    // 0x14198982e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xff;
    *(uint8_t*)0x7fff001feca6 = 0xff;
    *(uint8_t*)0x7fff001feca5 = 0xff;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xff;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v2968;

    // 0x141989851: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t525;
    *(uint8_t*)0x7fff001fec9e = t526;
    *(uint8_t*)0x7fff001fec9d = t527;
    *(uint8_t*)0x7fff001fec9c = t528;
    *(uint8_t*)0x7fff001fec9b = t529;
    *(uint8_t*)0x7fff001fec9a = t530;
    *(uint8_t*)0x7fff001fec99 = t531;
    *(uint64_t*)0x7fff001fec98 = v2993;

    // 0x141989861: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t532;
    *(uint8_t*)0x7fff001fed2e = t533;
    *(uint8_t*)0x7fff001fed2d = t534;
    *(uint8_t*)0x7fff001fed2c = t535;
    *(uint8_t*)0x7fff001fed2b = t536;
    *(uint8_t*)0x7fff001fed2a = t537;
    *(uint8_t*)0x7fff001fed29 = t538;
    *(uint64_t*)0x7fff001fed28 = v3014;

    // 0x14198986d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t539;
    *(uint8_t*)0x7fff001fecee = t540;
    *(uint8_t*)0x7fff001feced = t541;
    *(uint8_t*)0x7fff001fecec = t542;
    *(uint8_t*)0x7fff001feceb = t543;
    *(uint8_t*)0x7fff001fecea = t544;
    *(uint8_t*)0x7fff001fece9 = t545;
    *(uint64_t*)0x7fff001fece8 = v3027;

    // 0x141989881: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t546;
    *(uint8_t*)0x7fff001fedc6 = t547;
    *(uint8_t*)0x7fff001fedc5 = t548;
    *(uint8_t*)0x7fff001fedc4 = t549;
    *(uint8_t*)0x7fff001fedc3 = t550;
    *(uint8_t*)0x7fff001fedc2 = t551;
    *(uint8_t*)0x7fff001fedc1 = t552;
    *(uint64_t*)0x7fff001fedc0 = v3042;

    // 0x14198988d: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3055;

    // 0x14198989c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t553;
    *(uint8_t*)0x7fff001fece6 = t554;
    *(uint8_t*)0x7fff001fece5 = t555;
    *(uint8_t*)0x7fff001fece4 = t556;
    *(uint8_t*)0x7fff001fece3 = t557;
    *(uint8_t*)0x7fff001fece2 = t558;
    *(uint8_t*)0x7fff001fece1 = t559;
    *(uint64_t*)0x7fff001fece0 = v3068;

    // 0x1419898ab: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3081;

    // 0x1419898b7: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t560;
    *(uint8_t*)0x7fff001fedce = t561;
    *(uint8_t*)0x7fff001fedcd = t562;
    *(uint8_t*)0x7fff001fedcc = t563;
    *(uint8_t*)0x7fff001fedcb = t564;
    *(uint8_t*)0x7fff001fedca = t565;
    *(uint8_t*)0x7fff001fedc9 = t566;
    *(uint64_t*)0x7fff001fedc8 = v3094;

    // 0x1419898c3: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t567;
    *(uint8_t*)0x7fff001fecd6 = t568;
    *(uint8_t*)0x7fff001fecd5 = t569;
    *(uint8_t*)0x7fff001fecd4 = t570;
    *(uint8_t*)0x7fff001fecd3 = t571;
    *(uint8_t*)0x7fff001fecd2 = t572;
    *(uint8_t*)0x7fff001fecd1 = t573;
    *(uint64_t*)0x7fff001fecd0 = v3107;

    // 0x1419898d2: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3120;

    // 0x1419898e1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t574;
    *(uint8_t*)0x7fff001fed1e = t575;
    *(uint8_t*)0x7fff001fed1d = t576;
    *(uint8_t*)0x7fff001fed1c = t577;
    *(uint8_t*)0x7fff001fed1b = t578;
    *(uint8_t*)0x7fff001fed1a = t579;
    *(uint8_t*)0x7fff001fed19 = t580;
    *(uint64_t*)0x7fff001fed18 = v3133;

    // 0x1419898f0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t581;
    *(uint8_t*)0x7fff001fed16 = t582;
    *(uint8_t*)0x7fff001fed15 = t583;
    *(uint8_t*)0x7fff001fed14 = t584;
    *(uint8_t*)0x7fff001fed13 = t585;
    *(uint8_t*)0x7fff001fed12 = t586;
    *(uint8_t*)0x7fff001fed11 = t587;
    *(uint64_t*)0x7fff001fed10 = v3146;

    // 0x1419898ff: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3159;

    // 0x14198990e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3172;

    // 0x14198991f: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint8_t*)0x7fff001fed38 = 0xff;
    *(uint8_t*)0x7fff001fed37 = 0x70;
    *(uint8_t*)0x7fff001fed36 = 0xd4;
    *(uint8_t*)0x7fff001fed35 = 0xf0;
    *(uint8_t*)0x7fff001fed34 = 0xc9;
    *(uint128_t*)0x7fff001fed30 = 0xffffffffffffffff70d4f0c986a8ae3e;

    // 0x141989930: cmp r8, rax
    *(bytes<0>*)<sym> = 0x626941de6456732;

    // 0x141989939: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x141989964: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff027 = t588;
    *(uint8_t*)0x7fff001ff026 = t589;
    *(uint8_t*)0x7fff001ff025 = t590;
    *(uint8_t*)0x7fff001ff024 = t591;
    *(uint8_t*)0x7fff001ff023 = t592;
    *(uint8_t*)0x7fff001ff022 = t593;
    *(uint8_t*)0x7fff001ff021 = t594;
    *(uint64_t*)0x7fff001ff020 = v3040;

    // 0x141989988: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2902;

    // 0x1419899dd: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x47;
    *(uint8_t*)0x7fff001fecf6 = 0x29;
    *(uint8_t*)0x7fff001fecf5 = 0xd;
    *(uint8_t*)0x7fff001fecf4 = 0x76;
    *(uint8_t*)0x7fff001fecf3 = 0x7;
    *(uint8_t*)0x7fff001fecf2 = 0x3;
    *(uint8_t*)0x7fff001fecf1 = 0x71;
    *(uint64_t*)0x7fff001fecf0 = v3410;

    // 0x141989a0b: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3389;

    // 0x141989a1f: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3263;

    // 0x141989a41: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x450f4da1ae93db43;

    // 0x141989a47: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xfb;
    *(uint8_t*)0x7fff001fedf6 = 0x74;
    *(uint8_t*)0x7fff001fedf5 = 0xaa;
    *(uint8_t*)0x7fff001fedf4 = 0x5f;
    *(uint8_t*)0x7fff001fedf3 = 0x15;
    *(uint8_t*)0x7fff001fedf2 = 0x6f;
    *(uint8_t*)0x7fff001fedf1 = 0x17;
    *(uint64_t*)0x7fff001fedf0 = v3428;

    // 0x141989a5b: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x450f4da1ae93db44;

    // 0x141989a61: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3575;

    // 0x141989a72: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3481;

    // 0x141989acb: mov edx, eax
    *(bytes<0>*)<sym> = t595;

    // 0x141989acd: and edx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x141989acf: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t597;
    *(uint8_t*)0x7fff001fee1a = t598;
    *(uint8_t*)0x7fff001fee19 = t599;
    *(uint8_t*)0x7fff001fee18 = t600;
    *(uint32_t*)0x7fff001fee18 = v3692;

    // 0x141989ad2: lea r15d, [rax + r13]
    *(bytes<0>*)<sym> = t601;

    // 0x141989ad6: and r15d, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x141989ad9: lea edi, [rax + r13]
    *(bytes<0>*)<sym> = t601;

    // 0x141989add: add edi, 0x14
    *(bytes<0>*)<sym> = t603;

    // 0x141989ae3: and edi, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x141989ae5: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x141989af8: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x13c3261;

    // 0x141989afe: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t605;
    *(uint8_t*)0x7fff001fed46 = t606;
    *(uint8_t*)0x7fff001fed45 = t607;
    *(uint8_t*)0x7fff001fed44 = t608;
    *(uint8_t*)0x7fff001fed43 = t609;
    *(uint8_t*)0x7fff001fed42 = t610;
    *(uint8_t*)0x7fff001fed41 = t611;
    *(uint64_t*)0x7fff001fed40 = v3685;

    // 0x141989b09: mov eax, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x141989b0c: and eax, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x141989b10: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t614;
    *(uint8_t*)0x7fff001fee1e = t615;
    *(uint8_t*)0x7fff001fee1d = t616;
    *(uint8_t*)0x7fff001fee1c = t617;
    *(uint32_t*)0x7fff001fee1c = v3799;

    // 0x141989b1b: cmp edx, r15d
    *(bytes<0>*)<sym> = t618;

    // 0x141989b22: lea r8d, [rsi + r12]
    *(bytes<0>*)<sym> = t619;

    // 0x141989b26: lea ecx, [r8 + r9]
    *(bytes<0>*)<sym> = t620;

    // 0x141989b2a: and ecx, r14d
    *(bytes<0>*)<sym> = t621;

    // 0x141989b2d: cmp edi, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x141989b33: adc r15d, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x141989b40: and eax, r14d
    *(bytes<0>*)<sym> = t624;

    // 0x141989b51: cmp eax, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x141989b5c: cmp ebx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x141989b63: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t627;

    // 0x141989b6d: and ecx, esi
    *(bytes<0>*)<sym> = t628;

    // 0x141989b6f: or ecx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141989b71: add ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x141989ba0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4030;

    // 0x141989bc0: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141989bd9: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4049;

    // 0x141989be6: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4095;

    // 0x141989bf0: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141989bf6: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141989c1b: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4181;

    // 0x141989c25: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141989c33: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141989c76: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4312;

    // 0x141989c84: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4329;

    // 0x141989cf8: lea edx, [rsi + r11]
    *(bytes<0>*)<sym> = t631;

    // 0x141989d01: and edx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x141989d03: lea ebx, [rsi + r11]
    *(bytes<0>*)<sym> = t631;

    // 0x141989d07: add ebx, 0x14
    *(bytes<0>*)<sym> = t633;

    // 0x141989d0a: and ebx, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x141989d17: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4446;

    // 0x141989d1f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4500;

    // 0x141989d28: cmp dword ptr [rbp - 0x18], edx
    *(bytes<0>*)<sym> = t635;

    // 0x141989d2e: add ecx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x141989d30: lea esi, [rcx + r9]
    *(bytes<0>*)<sym> = t637;

    // 0x141989d34: and esi, edi
    *(bytes<0>*)<sym> = t638;

    // 0x141989d36: cmp ebx, edx
    *(bytes<0>*)<sym> = t639;

    // 0x141989d38: adc r9d, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x141989d45: and edx, edi
    *(bytes<0>*)<sym> = t641;

    // 0x141989d4e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4598;

    // 0x141989d55: cmp edx, esi
    *(bytes<0>*)<sym> = t642;

    // 0x141989d5f: cmp dword ptr [rbp - 0x14], esi
    *(bytes<0>*)<sym> = t643;

    // 0x141989d68: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t644;

    // 0x141989d72: and esi, eax
    *(bytes<0>*)<sym> = t645;

    // 0x141989d74: or esi, edi
    *(bytes<0>*)<sym> = t646;

    // 0x141989d76: add esi, edx
    *(bytes<0>*)<sym> = t647;

    // 0x141989d82: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t648;
    *(uint8_t*)0x7fff001fed56 = t649;
    *(uint8_t*)0x7fff001fed55 = t650;
    *(uint8_t*)0x7fff001fed54 = t651;
    *(uint8_t*)0x7fff001fed53 = t652;
    *(uint8_t*)0x7fff001fed52 = t653;
    *(uint8_t*)0x7fff001fed51 = t654;
    *(uint64_t*)0x7fff001fed50 = v4706;

    // 0x141989d94: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t655;
    *(uint8_t*)0x7fff001fed5e = t656;
    *(uint8_t*)0x7fff001fed5d = t657;
    *(uint8_t*)0x7fff001fed5c = t658;
    *(uint8_t*)0x7fff001fed5b = t659;
    *(uint8_t*)0x7fff001fed5a = t660;
    *(uint8_t*)0x7fff001fed59 = t661;
    *(uint64_t*)0x7fff001fed58 = v4734;

    // 0x141989de6: cmp sil, bl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141989df0: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141989e1d: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4216;

    // 0x141989e2d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4751;

    // 0x141989e42: cmp dil, r8b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x141989e4b: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x141989e58: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141989e63: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141989f2e: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v5225;

    // 0x141989f5e: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x3e;

    // 0x141989f7a: mov ebx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x141989f7c: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee18 = t670;
    *(uint32_t*)0x7fff001fee18 = t669;

    // 0x141989fb8: cmp rdi, rcx
    *(bytes<0>*)<sym> = t671;

    // 0x141989fc3: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t672;
    *(uint32_t*)0x7fff001fee1c = t673;

    // 0x141989fc8: and edx, ecx
    *(bytes<0>*)<sym> = t674;

    // 0x141989fca: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t675;
    *(uint8_t*)0x7fff001fedd6 = t676;
    *(uint8_t*)0x7fff001fedd5 = t677;
    *(uint8_t*)0x7fff001fedd4 = t678;
    *(uint8_t*)0x7fff001fedd3 = t679;
    *(uint8_t*)0x7fff001fedd2 = t680;
    *(uint8_t*)0x7fff001fedd1 = t681;
    *(uint64_t*)0x7fff001fedd0 = v5518;

    // 0x14198a03e: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t682;
    *(uint8_t*)0x7fff001fedfe = t683;
    *(uint8_t*)0x7fff001fedfd = t684;
    *(uint8_t*)0x7fff001fedfc = t685;
    *(uint8_t*)0x7fff001fedfb = t686;
    *(uint8_t*)0x7fff001fedfa = t687;
    *(uint8_t*)0x7fff001fedf9 = t688;
    *(uint64_t*)0x7fff001fedf8 = v5667;

    // 0x14198a082: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5750;

    // 0x14198a0f5: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198a0fc: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xdb7f7;

    // 0x14198a161: cmp qword ptr [rbp - 0x68], rsi
    *(bytes<0>*)<sym> = v5750;

    // 0x14198a168: cmp r8, rsi
    *(bytes<0>*)<sym> = v5803;

    // 0x14198a17b: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x13c976;

    // 0x14198a1a6: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198a1e2: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xfffb714d;

    // 0x14198a1ea: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198a208: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14198a229: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x92;
    *(uint8_t*)0x7fff001fedce = 0x3a;
    *(uint8_t*)0x7fff001fedcd = 0xce;
    *(uint8_t*)0x7fff001fedcc = 0x79;
    *(uint8_t*)0x7fff001fedcb = 0x2e;
    *(uint8_t*)0x7fff001fedca = 0xcd;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v6421;

    // 0x14198a238: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t689;
    *(uint8_t*)0x7fff001fed96 = t690;
    *(uint8_t*)0x7fff001fed95 = t691;
    *(uint8_t*)0x7fff001fed94 = t692;
    *(uint8_t*)0x7fff001fed93 = t693;
    *(uint8_t*)0x7fff001fed92 = t694;
    *(uint8_t*)0x7fff001fed91 = t695;
    *(uint64_t*)0x7fff001fed90 = v6451;

    // 0x14198a248: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = 0xfd5751c2;

    // 0x14198a280: cmp dword ptr [rbp - 0x78], edx
    *(bytes<0>*)<sym> = 0xfec3cd9f;

    // 0x14198a288: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x13c3261;

    // 0x14198a2ac: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x70;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0xf0;
    *(uint8_t*)0x7fff001feddc = 0xc9;
    *(uint8_t*)0x7fff001feddb = 0x86;
    *(uint8_t*)0x7fff001fedda = 0xa8;
    *(uint8_t*)0x7fff001fedd9 = 0xae;
    *(uint64_t*)0x7fff001fedd8 = v6622;

    // 0x14198a2c2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x8f;
    *(uint8_t*)0x7fff001fed8e = 0x2b;
    *(uint8_t*)0x7fff001fed8d = 0x8f;
    *(uint8_t*)0x7fff001fed8c = 0x35;
    *(uint8_t*)0x7fff001fed8b = 0x79;
    *(uint8_t*)0x7fff001fed8a = 0x77;
    *(uint8_t*)0x7fff001fed89 = 0x3e;
    *(uint64_t*)0x7fff001fed88 = v6650;

    // 0x14198a2c9: imul ebx, dword ptr [rbp - 0x108], 0xce638feb
    *(bytes<0>*)<sym> = t696;

    // 0x14198a2d5: shr ecx, 0x11
    *(bytes<0>*)<sym> = t697;

    // 0x14198a2da: shr edi, 4
    *(bytes<0>*)<sym> = t698;

    // 0x14198a2df: shl esi, 0xd
    *(bytes<0>*)<sym> = t699;

    // 0x14198a2e4: and eax, 0x7fff
    *(bytes<0>*)<sym> = t700;

    // 0x14198a2eb: xor edx, esi
    *(bytes<0>*)<sym> = t701;

    // 0x14198a2ed: xor edx, eax
    *(bytes<0>*)<sym> = t702;

    // 0x14198a2ef: xor edx, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x14198a2f1: xor ecx, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x14198a2f3: xor eax, ecx
    *(bytes<0>*)<sym> = t705;

    // 0x14198a2f5: xor eax, esi
    *(bytes<0>*)<sym> = t706;

    // 0x14198a2f7: xor esi, edi
    *(bytes<0>*)<sym> = t707;

    // 0x14198a2f9: xor esi, ecx
    *(bytes<0>*)<sym> = t708;

    // 0x14198a2fb: shl esi, 5
    *(bytes<0>*)<sym> = t709;

    // 0x14198a2fe: xor esi, edx
    *(bytes<0>*)<sym> = t710;

    // 0x14198a300: shl edx, 5
    *(bytes<0>*)<sym> = t711;

    // 0x14198a303: xor eax, r14d
    *(bytes<0>*)<sym> = t712;

    // 0x14198a306: xor eax, edx
    *(bytes<0>*)<sym> = t713;

    // 0x14198a308: not esi
    *(bytes<0>*)<sym> = t714;

    // 0x14198a30e: and esi, r13d
    *(bytes<0>*)<sym> = t715;

    // 0x14198a311: add esi, esi
    *(bytes<0>*)<sym> = t716;

    // 0x14198a313: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t717;

    // 0x14198a319: sub ecx, esi
    *(bytes<0>*)<sym> = t718;

    // 0x14198a31d: mov dword ptr [rbp - 0xb0], ebx
    *(uint8_t*)0x7fff001fed83 = t719;
    *(uint8_t*)0x7fff001fed82 = t720;
    *(uint8_t*)0x7fff001fed81 = t721;
    *(uint32_t*)0x7fff001fed80 = v6665;

    // 0x14198a325: shr esi, 0x10
    *(bytes<0>*)<sym> = t722;

    // 0x14198a328: shr ebx, 0x15
    *(bytes<0>*)<sym> = t723;

    // 0x14198a32b: xor ebx, esi
    *(bytes<0>*)<sym> = t724;

    // 0x14198a32f: shr esi, 8
    *(bytes<0>*)<sym> = t725;

    // 0x14198a335: shr r12d, 3
    *(bytes<0>*)<sym> = t726;

    // 0x14198a339: xor r12d, esi
    *(bytes<0>*)<sym> = t727;

    // 0x14198a33c: xor r12d, ebx
    *(bytes<0>*)<sym> = t728;

    // 0x14198a341: shr esi, 0x14
    *(bytes<0>*)<sym> = t729;

    // 0x14198a346: shr ebx, 2
    *(bytes<0>*)<sym> = t730;

    // 0x14198a349: xor ebx, esi
    *(bytes<0>*)<sym> = t731;

    // 0x14198a34e: shr r8d, 7
    *(bytes<0>*)<sym> = t732;

    // 0x14198a354: shr esi, 0xf
    *(bytes<0>*)<sym> = t733;

    // 0x14198a357: xor esi, r8d
    *(bytes<0>*)<sym> = t734;

    // 0x14198a35a: xor esi, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x14198a362: not esi
    *(bytes<0>*)<sym> = t736;

    // 0x14198a364: and esi, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x14198a366: and eax, r14d
    *(bytes<0>*)<sym> = t738;

    // 0x14198a369: and edx, r14d
    *(bytes<0>*)<sym> = t739;

    // 0x14198a36c: and ecx, r14d
    *(bytes<0>*)<sym> = t740;

    // 0x14198a375: cmp edx, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x14198a37b: cmp edx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x14198a37d: not r12d
    *(bytes<0>*)<sym> = t743;

    // 0x14198a399: sub r12d, esi
    *(bytes<0>*)<sym> = t744;

    // 0x14198a39c: shl r12d, 0x15
    *(bytes<0>*)<sym> = t745;

    // 0x14198a3a0: or r12d, ecx
    *(bytes<0>*)<sym> = t746;

    // 0x14198a47d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t747;
    *(uint8_t*)0x7fff001fed4e = t748;
    *(uint8_t*)0x7fff001fed4d = t749;
    *(uint8_t*)0x7fff001fed4c = t750;
    *(uint8_t*)0x7fff001fed4b = t751;
    *(uint8_t*)0x7fff001fed4a = t752;
    *(uint8_t*)0x7fff001fed49 = t753;
    *(uint64_t*)0x7fff001fed48 = v7350;

    // 0x14198a496: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t754;
    *(uint8_t*)0x7fff001fed5e = t755;
    *(uint8_t*)0x7fff001fed5d = t756;
    *(uint8_t*)0x7fff001fed5c = t757;
    *(uint8_t*)0x7fff001fed5b = t758;
    *(uint8_t*)0x7fff001fed5a = t759;
    *(uint8_t*)0x7fff001fed59 = t760;
    *(uint64_t*)0x7fff001fed58 = v7385;

    // 0x14198a4dd: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t761;
    *(uint8_t*)0x7fff001fed7e = t762;
    *(uint8_t*)0x7fff001fed7d = t763;
    *(uint8_t*)0x7fff001fed7c = t764;
    *(uint8_t*)0x7fff001fed7b = t765;
    *(uint8_t*)0x7fff001fed7a = t766;
    *(uint8_t*)0x7fff001fed79 = t767;
    *(uint64_t*)0x7fff001fed78 = v7465;

    // 0x14198a4ec: and ecx, esi
    *(bytes<0>*)<sym> = t768;

    // 0x14198a4f1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t769;
    *(uint8_t*)0x7fff001fedae = t770;
    *(uint8_t*)0x7fff001fedad = t771;
    *(uint8_t*)0x7fff001fedac = t772;
    *(uint8_t*)0x7fff001fedab = t773;
    *(uint8_t*)0x7fff001fedaa = t774;
    *(uint8_t*)0x7fff001feda9 = t775;
    *(uint64_t*)0x7fff001feda8 = v7488;

    // 0x14198a568: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7622;

    // 0x14198a58a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf7c073cdf393b21f;

    // 0x14198a5cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9c556a335dae4691;

    // 0x14198a618: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x917255dfd6d88f42;

    // 0x14198a62a: and edx, edi
    *(bytes<0>*)<sym> = t776;

    // 0x14198a62f: and ecx, edx
    *(bytes<0>*)<sym> = t777;

    // 0x14198a634: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t778;
    *(uint8_t*)0x7fff001fee26 = t779;
    *(uint8_t*)0x7fff001fee25 = t780;
    *(uint8_t*)0x7fff001fee24 = t781;
    *(uint8_t*)0x7fff001fee23 = t782;
    *(uint8_t*)0x7fff001fee22 = t783;
    *(uint8_t*)0x7fff001fee21 = t784;
    *(uint64_t*)0x7fff001fee20 = v7852;

    // 0x14198a66c: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t785;
    *(uint8_t*)0x7fff001fed56 = t786;
    *(uint8_t*)0x7fff001fed55 = t787;
    *(uint8_t*)0x7fff001fed54 = t788;
    *(uint8_t*)0x7fff001fed53 = t789;
    *(uint8_t*)0x7fff001fed52 = t790;
    *(uint8_t*)0x7fff001fed51 = t791;
    *(uint64_t*)0x7fff001fed50 = v7923;

    // 0x14198a766: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8197;

    // 0x14198a76e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t792;
    *(uint8_t*)0x7fff001fee16 = t793;
    *(uint8_t*)0x7fff001fee15 = t794;
    *(uint8_t*)0x7fff001fee14 = t795;
    *(uint8_t*)0x7fff001fee13 = t796;
    *(uint8_t*)0x7fff001fee12 = t797;
    *(uint8_t*)0x7fff001fee11 = t798;
    *(uint64_t*)0x7fff001fee10 = v8210;

    // 0x14198a775: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14198a789: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8111;

    // 0x14198a7bd: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = t799;
    *(uint8_t*)0x7fff001ff00e = t800;
    *(uint8_t*)0x7fff001ff00d = t801;
    *(uint8_t*)0x7fff001ff00c = t802;
    *(uint8_t*)0x7fff001ff00b = t803;
    *(uint8_t*)0x7fff001ff00a = t804;
    *(uint8_t*)0x7fff001ff009 = t805;
    *(uint64_t*)0x7fff001ff008 = v8293;

    // 0x14198a7d5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbf8f4aa9107a4f0a;

    // 0x14198a8ee: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xf;
    *(uint8_t*)0x7fff001fedd6 = 0x7a;
    *(uint8_t*)0x7fff001fedd5 = 0x27;
    *(uint8_t*)0x7fff001fedd4 = 0x42;
    *(uint8_t*)0x7fff001fedd3 = 0xa3;
    *(uint8_t*)0x7fff001fedd2 = 0xbe;
    *(uint8_t*)0x7fff001fedd1 = 0xd5;
    *(uint64_t*)0x7fff001fedd0 = v8646;

    // 0x14198a924: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8726;

    // 0x14198a9a9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8891;

    // 0x14198a9be: cmp rax, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x14198a9fa: mov dword ptr [r14 + rcx], r12d
    *(uint8_t*)0x7fff001fed33 = t807;
    *(uint8_t*)0x7fff001fed32 = t808;
    *(uint8_t*)0x7fff001fed31 = t809;
    *(uint32_t*)0x7fff001fed30 = v7102;

    // 0x14198aa12: cmp rdx, rax
    *(bytes<0>*)<sym> = t810;

    // 0x14198aa56: cmp rsi, rax
    *(bytes<0>*)<sym> = t811;

    // 0x14198aab7: mov ecx, r14d
    *(bytes<0>*)<sym> = t812;

    // 0x14198aabf: movzx ecx, cl
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x14198aac2: and ecx, r11d
    *(bytes<0>*)<sym> = t815;

    // 0x14198aacc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t816;
    *(uint8_t*)0x7fff001fedc6 = t817;
    *(uint8_t*)0x7fff001fedc5 = t818;
    *(uint8_t*)0x7fff001fedc4 = t819;
    *(uint8_t*)0x7fff001fedc3 = t820;
    *(uint8_t*)0x7fff001fedc2 = t821;
    *(uint8_t*)0x7fff001fedc1 = t822;
    *(uint64_t*)0x7fff001fedc0 = v9228;

    // 0x14198aad3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t823;
    *(uint8_t*)0x7fff001fee16 = t824;
    *(uint8_t*)0x7fff001fee15 = t825;
    *(uint8_t*)0x7fff001fee14 = t826;
    *(uint8_t*)0x7fff001fee13 = t827;
    *(uint8_t*)0x7fff001fee12 = t828;
    *(uint8_t*)0x7fff001fee11 = t829;
    *(uint64_t*)0x7fff001fee10 = v9252;

    // 0x14198ab2d: shl edi, cl
    *(bytes<0>*)<sym> = t830;

    // 0x14198ab3c: xor edi, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x14198ab49: shr eax, cl
    *(bytes<0>*)<sym> = t832;

    // 0x14198ab4b: xor eax, edi
    *(bytes<0>*)<sym> = t833;

    // 0x14198ab5c: shl r8d, cl
    *(bytes<0>*)<sym> = t834;

    // 0x14198ab5f: xor r8d, eax
    *(bytes<0>*)<sym> = t835;

    // 0x14198ab62: not r8d
    *(bytes<0>*)<sym> = t836;

    // 0x14198ac74: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t837;
    *(uint8_t*)0x7fff001fede6 = t838;
    *(uint8_t*)0x7fff001fede5 = t839;
    *(uint8_t*)0x7fff001fede4 = t840;
    *(uint8_t*)0x7fff001fede3 = t841;
    *(uint8_t*)0x7fff001fede2 = t842;
    *(uint8_t*)0x7fff001fede1 = t843;
    *(uint64_t*)0x7fff001fede0 = v9730;

    // 0x14198ad01: xor eax, r12d
    *(bytes<0>*)<sym> = t844;

    // 0x14198ad04: imul edx, eax
    *(bytes<0>*)<sym> = t845;

    // 0x14198ad29: xor esi, r12d
    *(bytes<0>*)<sym> = t846;

    // 0x14198ad2c: imul eax, esi
    *(bytes<0>*)<sym> = t847;

    // 0x14198ad2f: xor eax, edx
    *(bytes<0>*)<sym> = t848;

    // 0x14198ad33: mov ecx, eax
    *(bytes<0>*)<sym> = t849;

    // 0x14198ae68: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t850;
    *(uint8_t*)0x7fff001fee0e = t851;
    *(uint8_t*)0x7fff001fee0d = t852;
    *(uint8_t*)0x7fff001fee0c = t853;
    *(uint8_t*)0x7fff001fee0b = t854;
    *(uint8_t*)0x7fff001fee0a = t855;
    *(uint8_t*)0x7fff001fee09 = t856;
    *(uint64_t*)0x7fff001fee08 = v10311;

    // 0x14198ae73: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t850;
    *(uint8_t*)0x7fff001fee46 = t851;
    *(uint8_t*)0x7fff001fee45 = t852;
    *(uint8_t*)0x7fff001fee44 = t853;
    *(uint8_t*)0x7fff001fee43 = t854;
    *(uint8_t*)0x7fff001fee42 = t855;
    *(uint8_t*)0x7fff001fee41 = t856;
    *(uint64_t*)0x7fff001fee40 = v10311;

    // 0x14198ae77: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t857;
    *(uint8_t*)0x7fff001fee4e = t858;
    *(uint8_t*)0x7fff001fee4d = t859;
    *(uint8_t*)0x7fff001fee4c = t860;
    *(uint8_t*)0x7fff001fee4b = t861;
    *(uint8_t*)0x7fff001fee4a = t862;
    *(uint8_t*)0x7fff001fee49 = t863;
    *(uint64_t*)0x7fff001fee48 = v9741;

    // 0x14198ae7c: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t864;
    *(uint8_t*)0x7fff001fee76 = t865;
    *(uint8_t*)0x7fff001fee75 = t866;
    *(uint8_t*)0x7fff001fee74 = t867;
    *(uint8_t*)0x7fff001fee73 = t868;
    *(uint8_t*)0x7fff001fee72 = t869;
    *(uint8_t*)0x7fff001fee71 = t870;
    *(uint64_t*)0x7fff001fee70 = v9778;

    // 0x14198ae81: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t871;
    *(uint8_t*)0x7fff001fef2e = t872;
    *(uint8_t*)0x7fff001fef2d = t873;
    *(uint8_t*)0x7fff001fef2c = t874;
    *(uint8_t*)0x7fff001fef2b = t875;
    *(uint8_t*)0x7fff001fef2a = t876;
    *(uint8_t*)0x7fff001fef29 = t877;
    *(uint64_t*)0x7fff001fef28 = v9812;

    // 0x14198ae89: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t878;
    *(uint8_t*)0x7fff001fef36 = t879;
    *(uint8_t*)0x7fff001fef35 = t880;
    *(uint8_t*)0x7fff001fef34 = t881;
    *(uint8_t*)0x7fff001fef33 = t882;
    *(uint8_t*)0x7fff001fef32 = t883;
    *(uint8_t*)0x7fff001fef31 = t884;
    *(uint64_t*)0x7fff001fef30 = v10274;

    // 0x14198aed8: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t885;
    *(uint8_t*)0x7fff001fef66 = t886;
    *(uint8_t*)0x7fff001fef65 = t887;
    *(uint8_t*)0x7fff001fef64 = t888;
    *(uint8_t*)0x7fff001fef63 = t889;
    *(uint8_t*)0x7fff001fef62 = t890;
    *(uint8_t*)0x7fff001fef61 = t891;
    *(uint64_t*)0x7fff001fef60 = v10444;

    // 0x14198af47: mov qword ptr [r12 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10559;

    // 0x14198af72: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t892;
    *(uint8_t*)0x7fff001fef9e = t893;
    *(uint8_t*)0x7fff001fef9d = t894;
    *(uint8_t*)0x7fff001fef9c = t895;
    *(uint8_t*)0x7fff001fef9b = t896;
    *(uint8_t*)0x7fff001fef9a = t897;
    *(uint8_t*)0x7fff001fef99 = t898;
    *(uint64_t*)0x7fff001fef98 = v10594;

    // 0x14198afbb: mov ecx, eax
    *(bytes<0>*)<sym> = t899;

    // 0x14198afcb: movzx esi, cl
    *(bytes<0>*)<sym> = t900;
    *(bytes<0>*)<sym> = t901;

    // 0x14198afce: and esi, eax
    *(bytes<0>*)<sym> = t902;

    // 0x14198afe4: or esi, eax
    *(bytes<0>*)<sym> = t903;

    // 0x14198afe6: mov ebx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t673;

    // 0x14198afec: mov eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t669;

    // 0x14198b003: movzx eax, al
    *(bytes<0>*)<sym> = t904;
    *(bytes<0>*)<sym> = t905;

    // 0x14198b009: and eax, edi
    *(bytes<0>*)<sym> = t906;

    // 0x14198b00b: or eax, esi
    *(bytes<0>*)<sym> = t907;

    // 0x14198b028: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t908;
    *(uint8_t*)0x7fff001fefae = t909;
    *(uint8_t*)0x7fff001fefad = t910;
    *(uint8_t*)0x7fff001fefac = t911;
    *(uint8_t*)0x7fff001fefab = t912;
    *(uint8_t*)0x7fff001fefaa = t913;
    *(uint8_t*)0x7fff001fefa9 = t914;
    *(uint64_t*)0x7fff001fefa8 = v10809;

    // 0x14198b030: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t915;
    *(uint8_t*)0x7fff001fefa6 = t916;
    *(uint8_t*)0x7fff001fefa5 = t917;
    *(uint8_t*)0x7fff001fefa4 = t918;
    *(uint8_t*)0x7fff001fefa3 = t919;
    *(uint8_t*)0x7fff001fefa2 = t920;
    *(uint8_t*)0x7fff001fefa1 = t921;
    *(uint64_t*)0x7fff001fefa0 = v10801;

    // 0x14198b0cb: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t922;
    *(uint8_t*)0x7fff001fefb6 = t923;
    *(uint8_t*)0x7fff001fefb5 = t924;
    *(uint8_t*)0x7fff001fefb4 = t925;
    *(uint8_t*)0x7fff001fefb3 = t926;
    *(uint8_t*)0x7fff001fefb2 = t927;
    *(uint8_t*)0x7fff001fefb1 = t928;
    *(uint64_t*)0x7fff001fefb0 = v10960;

    // 0x14198b143: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t929;
    *(uint8_t*)0x7fff001fefde = t930;
    *(uint8_t*)0x7fff001fefdd = t931;
    *(uint8_t*)0x7fff001fefdc = t932;
    *(uint8_t*)0x7fff001fefdb = t933;
    *(uint8_t*)0x7fff001fefda = t934;
    *(uint8_t*)0x7fff001fefd9 = t935;
    *(uint64_t*)0x7fff001fefd8 = v11109;

    // 0x1403e687e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1403e6883;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t936;

    // 0x1403e688b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1403e688f;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t937;
    *(uint8_t*)0x923ace792ecdb7f7 = t937;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t938;
    *(uint8_t*)0x923ace792ecdb7f7 = t938;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t939;
    *(uint8_t*)0x923ace792ecdb7f7 = t939;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t940;
    *(uint8_t*)0x923ace792ecdb7f7 = t940;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t941;
    *(uint8_t*)0x923ace792ecdb7f7 = t941;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t942;
    *(uint8_t*)0x923ace792ecdb7f7 = t942;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t943;
    *(uint8_t*)0x923ace792ecdb7f7 = t943;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t944;
    *(uint8_t*)0x923ace792ecdb7f7 = t944;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t945;
    *(uint8_t*)0x923ace792ecdb7f7 = t945;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t946;
    *(uint8_t*)0x923ace792ecdb7f7 = t946;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t947;
    *(uint8_t*)0x923ace792ecdb7f7 = t947;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t948;
    *(uint8_t*)0x923ace792ecdb7f7 = t948;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t949;
    *(uint8_t*)0x923ace792ecdb7f7 = t949;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t950;
    *(uint8_t*)0x923ace792ecdb7f7 = t950;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t951;
    *(uint8_t*)0x923ace792ecdb7f7 = t951;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t952;
    *(uint8_t*)0x923ace792ecdb7f7 = t952;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t953;
    *(uint8_t*)0x923ace792ecdb7f7 = t953;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t954;
    *(uint8_t*)0x923ace792ecdb7f7 = t954;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t955;
    *(uint8_t*)0x923ace792ecdb7f7 = t955;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t956;
    *(uint8_t*)0x923ace792ecdb7f7 = t956;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t957;
    *(uint8_t*)0x923ace792ecdb7f7 = t957;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t958;
    *(uint8_t*)0x923ace792ecdb7f7 = t958;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t959;
    *(uint8_t*)0x923ace792ecdb7f7 = t959;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t960;
    *(uint8_t*)0x923ace792ecdb7f7 = t960;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t961;
    *(uint8_t*)0x923ace792ecdb7f7 = t961;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t962;
    *(uint8_t*)0x923ace792ecdb7f7 = t962;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t963;
    *(uint8_t*)0x923ace792ecdb7f7 = t963;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t964;
    *(uint8_t*)0x923ace792ecdb7f7 = t964;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t965;
    *(uint8_t*)0x923ace792ecdb7f7 = t965;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t966;
    *(uint8_t*)0x923ace792ecdb7f7 = t966;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t967;
    *(uint8_t*)0x923ace792ecdb7f7 = t967;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t968;
    *(uint8_t*)0x923ace792ecdb7f7 = t968;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t969;
    *(uint8_t*)0x923ace792ecdb7f7 = t969;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t970;
    *(uint8_t*)0x923ace792ecdb7f7 = t970;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t971;
    *(uint8_t*)0x923ace792ecdb7f7 = t971;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t972;
    *(uint8_t*)0x923ace792ecdb7f7 = t972;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t973;
    *(uint8_t*)0x923ace792ecdb7f7 = t973;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t974;
    *(uint8_t*)0x923ace792ecdb7f7 = t974;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t975;
    *(uint8_t*)0x923ace792ecdb7f7 = t975;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t976;
    *(uint8_t*)0x923ace792ecdb7f7 = t976;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t977;
    *(uint8_t*)0x923ace792ecdb7f7 = t977;
```
