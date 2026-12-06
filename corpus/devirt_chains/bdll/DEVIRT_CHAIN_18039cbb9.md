# Devirtualized pseudocode — chain bdll_18039cbb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039cbb9` |
| seed | `0x6f7eedaa377a00b4` |
| insns_emulated | `5008` |
| expected_insns | `2575` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf9774a7fb0a94c72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2433 |
| raw mem_writes | 6909 |
| stmts after lifting | 4788 |
| constant-only writes before fold | 2703 |
| constant-only writes after fold  | 2703 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 1981 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xf9774a7fb0a93a58
   rcx = 0x46068cf5f2a95a11
   rdx = 0xc84e6aa0a5253598
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf9774a7fb0a94c74
```

## CSE common sub-expressions

```
    t1 = (v2954 - v2902)
    t2 = (v3299 - v2902)
    t3 = (v3312 - v3295)
    t4 = (v3295 + v2902)
    t5 = (v3267 ^ v3340)
    t6 = (v3371 * v3353)
    t7 = (v3373 + v2055)
    t8 = (v3235 ^ v3340)
    t9 = (v3704 * v3686)
   t10 = (v3612 + v3706)
   t11 = (v4864 ^ v4872)
   t12 = (v4974 ^ v4872)
   t13 = (v5082 ^ v4872)
   t14 = (v5190 ^ v4872)
   t15 = (v5298 ^ v4872)
   t16 = (v5406 ^ v4872)
   t17 = (v5516 ^ v4872)
   t18 = (v5626 ^ v4872)
   t19 = (v5736 ^ v6299)
   t20 = (v6811 ^ v6807)
   t21 = (v6813 * v6807)
   t22 = (v6824 >> 0x3c)
   t23 = (v6833 >> 0xe)
   t24 = zext<?>(v6844)
   t25 = (v6837 >> (zext<64>(extract<7:0>(v6826)) & 0x3f))
   t26 = (v6847 ^ v6820)
   t27 = (v6863 ^ v6861)
   t28 = (v6867 * v6861)
   t29 = (v6878 >> 0x3c)
   t30 = (v6887 >> 0xe)
   t31 = zext<?>(v6898)
   t32 = (v6891 >> (zext<64>(extract<7:0>(v6880)) & 0x3f))
   t33 = (v6854 * v6807)
   t34 = (v6901 ^ v6874)
   t35 = (v6912 * v6861)
   t36 = (v6919 ^ v6908)
   t37 = concat(0x0, ((v7055 == 1) ? 0x1 : 0x0))
   t38 = (v7068 ^ v7066)
   t39 = (v7070 * v7066)
   t40 = (v7081 >> 0x3c)
   t41 = (v7090 >> 0xe)
   t42 = zext<?>(v7101)
   t43 = (v7094 >> (zext<64>(extract<7:0>(v7083)) & 0x3f))
   t44 = (v5837 ^ v6299)
   t45 = (v7104 ^ v7077)
   t46 = (v7128 * v7066)
   t47 = (v7135 ^ v6908)
   t48 = concat(0x0, ((v7161 == 1) ? 0x1 : 0x0))
   t49 = (v7180 ^ v7178)
   t50 = (v7184 * v7178)
   t51 = (v7195 >> 0x3c)
   t52 = (v7204 >> 0xe)
   t53 = zext<?>(v7215)
   t54 = (v7208 >> (zext<64>(extract<7:0>(v7197)) & 0x3f))
   t55 = (v7218 ^ v7191)
   t56 = (v7225 * v7178)
   t57 = zext<?>(v7236)
   t58 = concat(extract<63:8>(v7237), (((v7055 == 1) ? 0x1 : 0x0) & ((v7161 == 1) ? 0x1 : 0x0)))
   t59 = concat(extract<63:8>(v7237), 0x0)
   t60 = (v7232 ^ v6908)
   t61 = concat(0x0, ((v7275 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v7279)
   t63 = (v7291 ^ v7289)
   t64 = (v7293 * v7289)
   t65 = (v7304 >> 0x3c)
   t66 = (v7313 >> 0xe)
   t67 = zext<?>(v7324)
   t68 = (v7317 >> (zext<64>(extract<7:0>(v7306)) & 0x3f))
   t69 = (v7327 ^ v7300)
   t70 = (v7334 * v7289)
   t71 = (v7341 ^ v6908)
   t72 = (v7345 - v6666)
   t73 = (v7384 + v7376)
   t74 = (v7398 * v3508)
   t75 = (v7404 >> 0x20)
   t76 = zext<?>(v7415)
   t77 = zext<?>(v7418)
   t78 = zext<?>(v7426)
   t79 = zext<?>(v7429)
   t80 = (v7483 >> 0x32)
   t81 = concat(extract<63:16>(v7485), (extract<15:0>(v7485) + zext<?>(v7494)))
   t82 = zext<?>(v7525)
   t83 = zext<?>(v7533)
   t84 = zext<?>(v7541)
   t85 = (v7400 >> 0x3f)
   t86 = zext<?>(v7556)
   t87 = concat(extract<63:8>(v7557), (extract<7:0>(v7549) ^ extract<7:0>(v7541)))
   t88 = concat(extract<63:8>(v7557), ((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)))
   t89 = (v7575 ^ v7573)
   t90 = (v7577 * v7573)
   t91 = (v7588 >> 0x3c)
   t92 = concat(extract<63:8>(v6908), 0x8e)
   t93 = zext<?>(v7601)
   t94 = (v7597 >> 0xe)
   t95 = zext<?>(v7611)
   t96 = (v7604 >> (zext<64>(extract<7:0>(v7590)) & 0x3f))
   t97 = concat(extract<63:8>(v7557), (((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541)))
   t98 = (v7630 ^ v7628)
   t99 = (v7634 * v7628)
  t100 = (v7645 >> 0x3c)
  t101 = zext<?>(v7656)
  t102 = (v7654 >> 0xe)
  t103 = zext<?>(v7666)
  t104 = (v7659 >> (zext<64>(extract<7:0>(v7647)) & 0x3f))
  t105 = (v7614 ^ v7584)
  t106 = (v7676 * v7683)
  t107 = (v7669 ^ v7641)
  t108 = (v7689 * v7628)
  t109 = (v7685 ^ v7696)
  t110 = (v7720 ^ v7707)
  t111 = (v7722 * v7707)
  t112 = (v7733 >> 0x3c)
  t113 = zext<?>(v7744)
  t114 = (v7742 >> 0xe)
  t115 = zext<?>(v7754)
  t116 = (v7747 >> (zext<64>(extract<7:0>(v7735)) & 0x3f))
  t117 = (v7764 ^ v7700)
  t118 = (v7757 ^ v7729)
  t119 = (v7773 * v7707)
  t120 = (v7780 ^ v7696)
  t121 = (v7791 ^ v7784)
  t122 = (v7793 | v7766)
  t123 = (v7632 ^ v7807)
  t124 = (v7809 * v7807)
  t125 = (v7820 >> 0x3c)
  t126 = zext<?>(v7831)
  t127 = (v7829 >> 0xe)
  t128 = zext<?>(v7841)
  t129 = (v7834 >> (zext<64>(extract<7:0>(v7822)) & 0x3f))
  t130 = (v7844 ^ v7816)
  t131 = (v7851 * v7807)
  t132 = (v7858 ^ v7696)
  t133 = (v7869 ^ v7862)
  t134 = (v7871 | v7800)
  t135 = concat(extract<63:8>(v7557), ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541))))
  t136 = concat(extract<63:8>(v7878), ((v7883 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v7878), (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541)))))
  t138 = zext<?>(v7896)
  t139 = concat(extract<63:8>(v7897), (extract<7:0>(v7549) ^ (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541))))))
  t140 = concat(extract<63:8>(v7897), ((extract<7:0>(v7549) ^ (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541))))) & extract<7:0>(v7549)))
  t141 = concat(extract<63:8>(v7897), (((extract<7:0>(v7549) ^ (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541))))) & extract<7:0>(v7549)) ^ (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541))))))
  t142 = zext<?>(v8009)
  t143 = (v8069 + v2902)
  t144 = (v8071 + v8065)
  t145 = (v8089 + v8156)
  t146 = zext<?>(v8181)
  t147 = zext<?>(v8186)
  t148 = (v8194 >> 0x1a)
  t149 = zext<?>(v8205)
  t150 = zext<?>(v8208)
  t151 = concat(0x0, ((v8228 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v8232)
  t153 = zext<?>(v8241)
  t154 = zext<?>(v8249)
  t155 = zext<?>(v8258)
  t156 = zext<?>(v8267)
  t157 = zext<?>(v8278)
  t158 = zext<?>(v8286)
  t159 = zext<?>(v8297)
  t160 = (v8298 << 0x1a)
  t161 = (v8187 | v8308)
  t162 = zext<?>(v8322)
  t163 = zext<?>(v8330)
  t164 = zext<?>(v8338)
  t165 = (v8346 >> 0x34)
  t166 = zext<?>(v8355)
  t167 = zext<?>(v8358)
  t168 = concat(0x0, ((v8375 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((~(v8392) & ~(v8396)) == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, (extract<15:0>(v8398) + zext<?>(v8402)))
  t171 = concat(0x0, ((extract<15:0>(v8381) + extract<15:0>(v8348)) + zext<?>(v8418)))
  t172 = zext<?>(v8432)
  t173 = (v8433 << 0x34)
  t174 = (v8315 & v8448)
  t175 = (v8450 - v8457)
  t176 = (v8459 + v8441)
  t177 = zext<?>(v8475)
  t178 = zext<?>(v8485)
  t179 = zext<?>(v8490)
  t180 = zext<?>(v8498)
  t181 = zext<?>(v8508)
  t182 = zext<?>(v8516)
  t183 = zext<?>(v8524)
  t184 = zext<?>(v8532)
  t185 = (v8535 << 0x1a)
  t186 = zext<?>(v8544)
  t187 = zext<?>(v8547)
  t188 = (v8548 | v8537)
  t189 = zext<?>(v8568)
  t190 = zext<?>(v8571)
  t191 = zext<?>(v8579)
  t192 = zext<?>(v8589)
  t193 = (v8597 >> 0x3a)
  t194 = zext<?>(v8614)
  t195 = zext<?>(v8617)
  t196 = zext<?>(v8626)
  t197 = zext<?>(v8642)
  t198 = concat(extract<63:16>(v8643), (extract<15:0>(v8642) + zext<?>(v8670)))
  t199 = zext<?>(v8685)
  t200 = (v8686 << 0x34)
  t201 = (v8555 & v8695)
  t202 = (v8697 - v8457)
  t203 = (v8704 + v8688)
  t204 = (v8801 * v8799)
  t205 = (v8819 * v3353)
  t206 = (v8827 + v8821)
  t207 = -(v8653)
  t208 = zext<?>(v8866)
  t209 = zext<?>(v8876)
  t210 = zext<?>(v8879)
  t211 = zext<?>(v8882)
  t212 = zext<?>(v8891)
  t213 = zext<?>(v8899)
  t214 = zext<?>(v8907)
  t215 = (v8179 >> 0x2b)
  t216 = zext<?>(v8933)
  t217 = concat(0x0, (((~(v8950) & ~(v8954)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8958)
  t219 = zext<?>(v8966)
  t220 = zext<?>(v8969)
  t221 = zext<?>(v8978)
  t222 = zext<?>(v8981)
  t223 = zext<?>(v8997)
  t224 = zext<?>(v9006)
  t225 = (v8998 << 0x1a)
  t226 = (v8908 | v9014)
  t227 = zext<?>(v9037)
  t228 = concat(0x0, (((~(v9054) & ~(v9058)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v9062)
  t230 = concat(0x0, ((v9083 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v9087)
  t232 = zext<?>(v9095)
  t233 = concat(0x0, (((~(v9112) & ~(v9116)) == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (extract<15:0>(v9118) + zext<?>(v9122)))
  t235 = zext<?>(v9201)
  t236 = (v9021 & v9210)
  t237 = (v9202 << 0x34)
  t238 = (v9212 - v9226)
  t239 = (v9236 + v9219)
  t240 = (v9305 * v3686)
  t241 = (v9330 - v9326)
  t242 = (v9344 + v9332)
  t243 = (v9383 + v9375)
  t244 = (v9324 - v9326)
  t245 = (v9326 + v9307)
  t246 = (v9543 - v9536)
  t247 = (v9553 + v9545)
  t248 = (v9569 + v9563)
  t249 = zext<?>(v9713)
  t250 = zext<?>(v9723)
  t251 = (v10663 + v9577)
  t252 = (v13134 ^ v13130)
  t253 = (v13136 * v13130)
  t254 = (v13147 >> 0x3c)
  t255 = (v13173 >> 0x28)
  t256 = zext<?>(v13184)
  t257 = (v13177 >> (zext<64>(extract<7:0>(v13149)) & 0x3f))
  t258 = (v13206 ^ v13204)
  t259 = (v13208 * v13204)
  t260 = (v13219 >> 0x3c)
  t261 = (v13228 >> 0x28)
  t262 = zext<?>(v13239)
  t263 = (v13232 >> (zext<64>(extract<7:0>(v13221)) & 0x3f))
  t264 = (v13187 ^ v13143)
  t265 = (v13249 * v13130)
  t266 = (v13242 ^ v13215)
  t267 = (v13260 * v13204)
  t268 = (v13256 ^ v13267)
  t269 = (v13282 ^ v13278)
  t270 = (v13284 * v13278)
  t271 = (v13295 >> 0x3c)
  t272 = (v13304 >> 0x28)
  t273 = zext<?>(v13315)
  t274 = (v13308 >> (zext<64>(extract<7:0>(v13297)) & 0x3f))
  t275 = (v13325 ^ v13271)
  t276 = (v13318 ^ v13291)
  t277 = (v13334 * v13278)
  t278 = (v13341 ^ v13267)
  t279 = (v13352 ^ v13345)
  t280 = (v13354 | v13327)
  t281 = concat(0x0, ((v13410 == 1) ? 0x1 : 0x0))
  t282 = (v13416 ^ v13414)
  t283 = (v13420 * v13414)
  t284 = (v13431 >> 0x3c)
  t285 = (v13440 >> 0x28)
  t286 = zext<?>(v13451)
  t287 = (v13444 >> (zext<64>(extract<7:0>(v13433)) & 0x3f))
  t288 = (v13454 ^ v13427)
  t289 = (v13468 * v13414)
  t290 = (v13475 ^ v13267)
  t291 = concat(0x0, ((v13501 == 1) ? 0x1 : 0x0))
  t292 = (v13509 ^ v13507)
  t293 = (v13511 * v13507)
  t294 = (v13522 >> 0x3c)
  t295 = (v13531 >> 0x28)
  t296 = zext<?>(v13542)
  t297 = (v13535 >> (zext<64>(extract<7:0>(v13524)) & 0x3f))
  t298 = (v13545 ^ v13518)
  t299 = (v13561 * v13507)
  t300 = (v13568 ^ v13267)
  t301 = (v12913 + v13572)
  t302 = (v13590 - v12999)
  t303 = (v13598 - v13361)
  t304 = (v13622 + v13614)
  t305 = (v13795 - v13418)
  t306 = -(v13802)
  t307 = (v13920 - v13820)
  t308 = (v13910 + v13940)
  t309 = -(v13940)
  t310 = (v14004 + v13948)
  t311 = (v14025 - v14027)
  t312 = (v14029 + v14018)
  t313 = (v14045 + v14037)
  t314 = (v14059 & v14055)
  t315 = (v14061 + v14061)
  t316 = (v14057 + v14055)
  t317 = (v14076 - v14068)
  t318 = (v14027 + v14108)
  t319 = (v14078 & v13793)
  t320 = (v14138 >> 0x24)
  t321 = (v14057 >> 0x23)
  t322 = zext<?>(v14167)
  t323 = zext<?>(v14170)
  t324 = (v14080 & v13793)
  t325 = concat(0x0, (((~(v14194) & ~(v14198)) == 1) ? 0x1 : 0x0))
  t326 = zext<?>(v14202)
  t327 = zext<?>(v14218)
  t328 = zext<?>(v14227)
  t329 = zext<?>(v14236)
  t330 = (v14237 << 0x24)
  t331 = (v14178 - v14112)
  t332 = concat(extract<63:8>(v14171), 0x20)
  t333 = zext<?>(v14290)
  t334 = (v14252 + v14245)
  t335 = zext<?>(v14343)
  t336 = (v14429 - v14499)
  t337 = (v14501 + v14492)
  t338 = (v14499 + v14410)
  t339 = (v14509 - v14410)
  t340 = (v14410 + v14108)
  t341 = (v14517 + v14541)
  t342 = (v14533 + v14541)
  t343 = -(v14553)
  t344 = (v14592 * v14594)
  t345 = (v14613 * v14611)
  t346 = (v14619 + v14615)
  t347 = (v14709 + v14717)
  t348 = (v14717 & v14709)
  t349 = (v14721 + v14721)
  t350 = (v14719 - v14736)
  t351 = zext<?>(v14759)
  t352 = (v14615 - v14623)
  t353 = (v14675 + v14767)
  t354 = (v14787 + v14767)
  t355 = (v14789 - v14783)
  t356 = (v14738 & v14809)
  t357 = zext<?>(v14840)
  t358 = (v14740 & v14809)
  t359 = zext<?>(v14864)
  t360 = (v14865 << 0x24)
  t361 = (v14873 + v14849)
  t362 = (v14888 * v14594)
  t363 = (v14594 - v14899)
  t364 = (v14946 + v14899)
  t365 = (v14958 * v14950)
  t366 = (v14767 - v14783)
  t367 = (v14880 + v14964)
  t368 = (v14960 + v14964)
  t369 = (v14895 - v14623)
  t370 = (v14988 - v14783)
  t371 = (v14623 + v14596)
  t372 = (v15004 + v14783)
  t373 = (v15028 - v15054)
  t374 = (v15036 - v15054)
  t375 = (v15044 + v15054)
  t376 = (v15152 - v15159)
  t377 = (v15159 + v15169)
  t378 = -(v15173)
  t379 = (v15214 + v15238)
  t380 = (v15230 + v15238)
  t381 = -(v15250)
  t382 = (v15410 + v10627)
  t383 = (v15871 - v15869)
  t384 = (v15881 + v15873)
  t385 = (v16270 * v16268)
  t386 = (v16276 >> 0x20)
  t387 = (v16285 >> 0x3c)
  t388 = (v16278 >> (zext<64>(extract<7:0>(v16287)) & 0x3f))
  t389 = (v16294 ^ v16272)
  t390 = (v16301 * v16268)
  t391 = (v16308 ^ v16110)
  t392 = (v16336 * v16312)
  t393 = (v16342 ^ v16110)
  t394 = (v16344 ^ v16338)
  t395 = (v16358 * v16312)
  t396 = (v16364 ^ v16360)
  t397 = (v16312 * v16266)
  t398 = (v16403 - v16399)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2056)
  t414 = extract<55:48>(v2056)
  t415 = extract<47:40>(v2056)
  t416 = extract<39:32>(v2056)
  t417 = extract<31:24>(v2056)
  t418 = extract<23:16>(v2056)
  t419 = extract<15:8>(v2056)
  t420 = extract<63:56>(v2048)
  t421 = extract<55:48>(v2048)
  t422 = extract<47:40>(v2048)
  t423 = extract<39:32>(v2048)
  t424 = extract<31:24>(v2048)
  t425 = extract<23:16>(v2048)
  t426 = extract<15:8>(v2048)
  t427 = extract<63:56>(v2049)
  t428 = extract<55:48>(v2049)
  t429 = extract<47:40>(v2049)
  t430 = extract<39:32>(v2049)
  t431 = extract<31:24>(v2049)
  t432 = extract<23:16>(v2049)
  t433 = extract<15:8>(v2049)
  t434 = extract<63:56>(v2055)
  t435 = extract<55:48>(v2055)
  t436 = extract<47:40>(v2055)
  t437 = extract<39:32>(v2055)
  t438 = extract<31:24>(v2055)
  t439 = extract<23:16>(v2055)
  t440 = extract<15:8>(v2055)
  t441 = extract<63:56>(v2054)
  t442 = extract<55:48>(v2054)
  t443 = extract<47:40>(v2054)
  t444 = extract<39:32>(v2054)
  t445 = extract<31:24>(v2054)
  t446 = extract<23:16>(v2054)
  t447 = extract<15:8>(v2054)
  t448 = extract<63:56>(v2051)
  t449 = extract<55:48>(v2051)
  t450 = extract<47:40>(v2051)
  t451 = extract<39:32>(v2051)
  t452 = extract<31:24>(v2051)
  t453 = extract<23:16>(v2051)
  t454 = extract<15:8>(v2051)
  t455 = extract<63:56>(v2247)
  t456 = extract<55:48>(v2247)
  t457 = extract<47:40>(v2247)
  t458 = extract<39:32>(v2247)
  t459 = extract<31:24>(v2247)
  t460 = extract<23:16>(v2247)
  t461 = extract<15:8>(v2247)
  t462 = extract<63:56>(v2058)
  t463 = extract<55:48>(v2058)
  t464 = extract<47:40>(v2058)
  t465 = extract<39:32>(v2058)
  t466 = extract<31:24>(v2058)
  t467 = extract<23:16>(v2058)
  t468 = extract<15:8>(v2058)
  t469 = extract<63:56>(v2053)
  t470 = extract<55:48>(v2053)
  t471 = extract<47:40>(v2053)
  t472 = extract<39:32>(v2053)
  t473 = extract<31:24>(v2053)
  t474 = extract<23:16>(v2053)
  t475 = extract<15:8>(v2053)
  t476 = extract<63:56>(v2057)
  t477 = extract<55:48>(v2057)
  t478 = extract<47:40>(v2057)
  t479 = extract<39:32>(v2057)
  t480 = extract<31:24>(v2057)
  t481 = extract<23:16>(v2057)
  t482 = extract<15:8>(v2057)
  t483 = extract<63:56>(v2902)
  t484 = extract<55:48>(v2902)
  t485 = extract<47:40>(v2902)
  t486 = extract<39:32>(v2902)
  t487 = extract<31:24>(v2902)
  t488 = extract<23:16>(v2902)
  t489 = extract<15:8>(v2902)
  t490 = extract<63:56>(v3340)
  t491 = extract<55:48>(v3340)
  t492 = extract<47:40>(v3340)
  t493 = extract<39:32>(v3340)
  t494 = extract<31:24>(v3340)
  t495 = extract<23:16>(v3340)
  t496 = extract<15:8>(v3340)
  t497 = extract<63:56>(v3353)
  t498 = extract<55:48>(v3353)
  t499 = extract<47:40>(v3353)
  t500 = extract<39:32>(v3353)
  t501 = extract<31:24>(v3353)
  t502 = extract<23:16>(v3353)
  t503 = extract<15:8>(v3353)
  t504 = extract<63:56>(v3377)
  t505 = extract<55:48>(v3377)
  t506 = extract<47:40>(v3377)
  t507 = extract<39:32>(v3377)
  t508 = extract<31:24>(v3377)
  t509 = extract<23:16>(v3377)
  t510 = extract<15:8>(v3377)
  t511 = extract<63:56>(v3495)
  t512 = extract<55:48>(v3495)
  t513 = extract<47:40>(v3495)
  t514 = extract<39:32>(v3495)
  t515 = extract<31:24>(v3495)
  t516 = extract<23:16>(v3495)
  t517 = extract<15:8>(v3495)
  t518 = extract<63:56>(v3508)
  t519 = extract<55:48>(v3508)
  t520 = extract<47:40>(v3508)
  t521 = extract<39:32>(v3508)
  t522 = extract<31:24>(v3508)
  t523 = extract<23:16>(v3508)
  t524 = extract<15:8>(v3508)
  t525 = extract<63:56>(v3547)
  t526 = extract<55:48>(v3547)
  t527 = extract<47:40>(v3547)
  t528 = extract<39:32>(v3547)
  t529 = extract<31:24>(v3547)
  t530 = extract<23:16>(v3547)
  t531 = extract<15:8>(v3547)
  t532 = extract<63:56>(v3560)
  t533 = extract<55:48>(v3560)
  t534 = extract<47:40>(v3560)
  t535 = extract<39:32>(v3560)
  t536 = extract<31:24>(v3560)
  t537 = extract<23:16>(v3560)
  t538 = extract<15:8>(v3560)
  t539 = extract<63:56>(v3599)
  t540 = extract<55:48>(v3599)
  t541 = extract<47:40>(v3599)
  t542 = extract<39:32>(v3599)
  t543 = extract<31:24>(v3599)
  t544 = extract<23:16>(v3599)
  t545 = extract<15:8>(v3599)
  t546 = extract<63:56>(v3686)
  t547 = extract<55:48>(v3686)
  t548 = extract<47:40>(v3686)
  t549 = extract<39:32>(v3686)
  t550 = extract<31:24>(v3686)
  t551 = extract<23:16>(v3686)
  t552 = extract<15:8>(v3686)
  t553 = extract<63:56>(v3706)
  t554 = extract<55:48>(v3706)
  t555 = extract<47:40>(v3706)
  t556 = extract<39:32>(v3706)
  t557 = extract<31:24>(v3706)
  t558 = extract<23:16>(v3706)
  t559 = extract<15:8>(v3706)
  t560 = extract<63:56>(v3721)
  t561 = extract<55:48>(v3721)
  t562 = extract<47:40>(v3721)
  t563 = extract<39:32>(v3721)
  t564 = extract<31:24>(v3721)
  t565 = extract<23:16>(v3721)
  t566 = extract<15:8>(v3721)
  t567 = extract<63:56>(v4874)
  t568 = extract<55:48>(v4874)
  t569 = extract<47:40>(v4874)
  t570 = extract<39:32>(v4874)
  t571 = extract<31:24>(v4874)
  t572 = extract<23:16>(v4874)
  t573 = extract<15:8>(v4874)
  t574 = extract<63:56>(v4982)
  t575 = extract<55:48>(v4982)
  t576 = extract<47:40>(v4982)
  t577 = extract<39:32>(v4982)
  t578 = extract<31:24>(v4982)
  t579 = extract<23:16>(v4982)
  t580 = extract<15:8>(v4982)
  t581 = extract<63:56>(v5090)
  t582 = extract<55:48>(v5090)
  t583 = extract<47:40>(v5090)
  t584 = extract<39:32>(v5090)
  t585 = extract<31:24>(v5090)
  t586 = extract<23:16>(v5090)
  t587 = extract<15:8>(v5090)
  t588 = extract<63:56>(v5198)
  t589 = extract<55:48>(v5198)
  t590 = extract<47:40>(v5198)
  t591 = extract<39:32>(v5198)
  t592 = extract<31:24>(v5198)
  t593 = extract<23:16>(v5198)
  t594 = extract<15:8>(v5198)
  t595 = extract<63:56>(v5306)
  t596 = extract<55:48>(v5306)
  t597 = extract<47:40>(v5306)
  t598 = extract<39:32>(v5306)
  t599 = extract<31:24>(v5306)
  t600 = extract<23:16>(v5306)
  t601 = extract<15:8>(v5306)
  t602 = extract<63:56>(v5414)
  t603 = extract<55:48>(v5414)
  t604 = extract<47:40>(v5414)
  t605 = extract<39:32>(v5414)
  t606 = extract<31:24>(v5414)
  t607 = extract<23:16>(v5414)
  t608 = extract<15:8>(v5414)
  t609 = extract<63:56>(v5524)
  t610 = extract<55:48>(v5524)
  t611 = extract<47:40>(v5524)
  t612 = extract<39:32>(v5524)
  t613 = extract<31:24>(v5524)
  t614 = extract<23:16>(v5524)
  t615 = extract<15:8>(v5524)
  t616 = extract<63:56>(v5634)
  t617 = extract<55:48>(v5634)
  t618 = extract<47:40>(v5634)
  t619 = extract<39:32>(v5634)
  t620 = extract<31:24>(v5634)
  t621 = extract<23:16>(v5634)
  t622 = extract<15:8>(v5634)
  t623 = extract<63:56>((v5837 ^ v6299))
  t624 = extract<55:48>((v5837 ^ v6299))
  t625 = extract<47:40>((v5837 ^ v6299))
  t626 = extract<39:32>((v5837 ^ v6299))
  t627 = extract<31:24>((v5837 ^ v6299))
  t628 = extract<23:16>((v5837 ^ v6299))
  t629 = extract<15:8>((v5837 ^ v6299))
  t630 = extract<63:56>(v6301)
  t631 = extract<55:48>(v6301)
  t632 = extract<47:40>(v6301)
  t633 = extract<39:32>(v6301)
  t634 = extract<31:24>(v6301)
  t635 = extract<23:16>(v6301)
  t636 = extract<15:8>(v6301)
  t637 = extract<31:0>(v6826)
  t638 = extract<31:0>(v6880)
  t639 = (v7033 - v7040)
  t640 = extract<31:0>(v7057)
  t641 = extract<31:0>(v7083)
  t642 = extract<63:56>(v7113)
  t643 = extract<55:48>(v7113)
  t644 = extract<47:40>(v7113)
  t645 = extract<39:32>(v7113)
  t646 = extract<31:24>(v7113)
  t647 = extract<23:16>(v7113)
  t648 = extract<15:8>(v7113)
  t649 = (v7139 - v7146)
  t650 = extract<31:0>(v7197)
  t651 = (v7253 - v7260)
  t652 = extract<31:0>(v7277)
  t653 = ((v7275 == 1) ? 0x1 : 0x0)
  t654 = extract<31:0>(v7306)
  t655 = extract<31:0>(v7406)
  t656 = (v7415 & 0x3ffff)
  t657 = extract<31:0>((0x3fff9 + v7406))
  t658 = (v7426 & 0x3ffff)
  t659 = extract<63:56>(v7400)
  t660 = extract<55:48>(v7400)
  t661 = extract<47:40>(v7400)
  t662 = extract<39:32>(v7400)
  t663 = extract<31:24>(v7400)
  t664 = extract<23:16>(v7400)
  t665 = extract<15:8>(v7400)
  t666 = (v7429 - v7418)
  t667 = extract<63:56>(v7510)
  t668 = extract<55:48>(v7510)
  t669 = extract<47:40>(v7510)
  t670 = extract<39:32>(v7510)
  t671 = extract<31:24>(v7510)
  t672 = extract<23:16>(v7510)
  t673 = extract<15:8>(v7510)
  t674 = (extract<31:0>(v7500) - 0x1)
  t675 = (v7525 >> 0xd)
  t676 = (v7533 & 0x1)
  t677 = extract<31:0>(v7549)
  t678 = extract<31:0>(v7599)
  t679 = extract<31:0>(v7590)
  t680 = extract<31:0>(v7647)
  t681 = extract<63:56>(v7632)
  t682 = extract<55:48>(v7632)
  t683 = extract<47:40>(v7632)
  t684 = extract<39:32>(v7632)
  t685 = extract<31:24>(v7632)
  t686 = extract<23:16>(v7632)
  t687 = extract<15:8>(v7632)
  t688 = extract<31:0>(v7735)
  t689 = extract<31:0>(v7822)
  t690 = (((extract<7:0>(v7549) ^ (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541))))) & extract<7:0>(v7549)) ^ (((v7883 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v7549) ^ extract<7:0>(v7541)) & extract<7:0>(v7549)) ^ extract<7:0>(v7541)))))
  t691 = zext<?>(v8008)
  t692 = extract<63:56>(v8160)
  t693 = extract<55:48>(v8160)
  t694 = extract<47:40>(v8160)
  t695 = extract<39:32>(v8160)
  t696 = extract<31:24>(v8160)
  t697 = extract<23:16>(v8160)
  t698 = extract<15:8>(v8160)
  t699 = extract<31:0>((0x1 + v8179))
  t700 = (v8181 & 0x3ffffff)
  t701 = extract<31:0>(v8196)
  t702 = (v8205 | 0x3ffffc0)
  t703 = (extract<31:0>(v8230) + extract<31:0>(v8196))
  t704 = (v8232 & 0x3f)
  t705 = -(v8208)
  t706 = (v8249 + extract<31:0>(v8196))
  t707 = (v8258 + 0x3ffffc0)
  t708 = (v8241 & v8267)
  t709 = (v8241 + v8267)
  t710 = (v8286 - v8278)
  t711 = (v8267 & 0x3ffffff)
  t712 = (v8286 & 0x3ffffff)
  t713 = (v8297 & 0x3ffffff)
  t714 = extract<31:0>((v8196 + v8203))
  t715 = (v8355 & 0x3ffffff)
  t716 = (v8358 - 0x3ffffc0)
  t717 = (v8338 - v8330)
  t718 = (v8358 - v8322)
  t719 = (v8330 - v8322)
  t720 = (extract<31:0>(v8424) - extract<31:0>(v8408))
  t721 = (extract<31:0>(v8196) & 0x3f)
  t722 = extract<31:0>((0x1 + v8483))
  t723 = (v8485 & 0x1fff)
  t724 = (v8490 << 0x6)
  t725 = (v8485 << 0x6)
  t726 = (v8508 & 0x3f80000)
  t727 = (v8516 | v8498)
  t728 = extract<31:0>((v8525 + v8476))
  t729 = extract<31:0>(v8179)
  t730 = (v8544 & 0x3ffffff)
  t731 = extract<31:0>(v8483)
  t732 = (v8568 & 0x3ffffff)
  t733 = (v8485 & 0x3ffffff)
  t734 = (v8579 >> 0x14)
  t735 = (v8579 - v8571)
  t736 = extract<31:0>(v8599)
  t737 = (v8614 + zext<?>(v8608))
  t738 = (v8617 << 0x6)
  t739 = (v8524 - v8498)
  t740 = ((v8626 + v8589) + zext<?>(v8636))
  t741 = extract<63:56>(v8653)
  t742 = extract<55:48>(v8653)
  t743 = extract<47:40>(v8653)
  t744 = extract<39:32>(v8653)
  t745 = extract<31:24>(v8653)
  t746 = extract<23:16>(v8653)
  t747 = extract<15:8>(v8653)
  t748 = (v8532 - v8475)
  t749 = (extract<15:0>(v8642) + zext<?>(v8670))
  t750 = zext<?>(v8684)
  t751 = extract<63:56>(v8831)
  t752 = extract<55:48>(v8831)
  t753 = extract<47:40>(v8831)
  t754 = extract<39:32>(v8831)
  t755 = extract<31:24>(v8831)
  t756 = extract<23:16>(v8831)
  t757 = extract<15:8>(v8831)
  t758 = (extract<31:0>(v8864) << 0xf)
  t759 = extract<31:0>((v8867 + v8874))
  t760 = (v8879 + 0x345927)
  t761 = (v8866 & 0x3ff8000)
  t762 = (v8876 & 0x3ffffff)
  t763 = (v8882 & 0x3ffffff)
  t764 = (extract<31:0>(v8599) << 0xf)
  t765 = (v8891 - v8899)
  t766 = (extract<31:0>(v8926) & 0x7fff)
  t767 = extract<31:0>((v8959 + v8919))
  t768 = (v8966 + v8933)
  t769 = extract<31:0>((v8970 + v8956))
  t770 = (v8978 & 0x3ffffff)
  t771 = (v8907 - v8899)
  t772 = ((v8969 + extract<31:0>(v8956)) + zext<?>(v8991))
  t773 = (0x3ffffff & v8997)
  t774 = (v8958 | v8933)
  t775 = (v9037 - v8981)
  t776 = (0x5f + extract<31:0>(v8956))
  t777 = (v9062 & 0x3ffffff)
  t778 = (extract<31:0>(v9085) & extract<31:0>(v8956))
  t779 = (v9087 | extract<31:0>(v9060))
  t780 = (v8933 - v9037)
  t781 = (v9006 - v8981)
  t782 = extract<63:56>(v9143)
  t783 = extract<55:48>(v9143)
  t784 = extract<47:40>(v9143)
  t785 = extract<39:32>(v9143)
  t786 = extract<31:24>(v9143)
  t787 = extract<23:16>(v9143)
  t788 = extract<15:8>(v9143)
  t789 = extract<63:56>(v8771)
  t790 = extract<55:48>(v8771)
  t791 = extract<47:40>(v8771)
  t792 = extract<39:32>(v8771)
  t793 = extract<31:24>(v8771)
  t794 = extract<23:16>(v8771)
  t795 = extract<15:8>(v8771)
  t796 = extract<63:56>(v8811)
  t797 = extract<55:48>(v8811)
  t798 = extract<47:40>(v8811)
  t799 = extract<39:32>(v8811)
  t800 = extract<31:24>(v8811)
  t801 = extract<23:16>(v8811)
  t802 = extract<15:8>(v8811)
  t803 = extract<63:56>(v9178)
  t804 = extract<55:48>(v9178)
  t805 = extract<47:40>(v9178)
  t806 = extract<39:32>(v9178)
  t807 = extract<31:24>(v9178)
  t808 = extract<23:16>(v9178)
  t809 = extract<15:8>(v9178)
  t810 = (extract<31:0>(v9193) + v9095)
  t811 = extract<63:56>(v9286)
  t812 = extract<55:48>(v9286)
  t813 = extract<47:40>(v9286)
  t814 = extract<39:32>(v9286)
  t815 = extract<31:24>(v9286)
  t816 = extract<23:16>(v9286)
  t817 = extract<15:8>(v9286)
  t818 = extract<63:56>(v9451)
  t819 = extract<55:48>(v9451)
  t820 = extract<47:40>(v9451)
  t821 = extract<39:32>(v9451)
  t822 = extract<31:24>(v9451)
  t823 = extract<23:16>(v9451)
  t824 = extract<15:8>(v9451)
  t825 = extract<63:56>(v9577)
  t826 = extract<55:48>(v9577)
  t827 = extract<47:40>(v9577)
  t828 = extract<39:32>(v9577)
  t829 = extract<31:24>(v9577)
  t830 = extract<23:16>(v9577)
  t831 = extract<15:8>(v9577)
  t832 = extract<63:56>(v9623)
  t833 = extract<55:48>(v9623)
  t834 = extract<47:40>(v9623)
  t835 = extract<39:32>(v9623)
  t836 = extract<31:24>(v9623)
  t837 = extract<23:16>(v9623)
  t838 = extract<15:8>(v9623)
  t839 = (extract<31:0>(v9711) & extract<31:0>(v7277))
  t840 = extract<63:56>(v9962)
  t841 = extract<55:48>(v9962)
  t842 = extract<47:40>(v9962)
  t843 = extract<39:32>(v9962)
  t844 = extract<31:24>(v9962)
  t845 = extract<23:16>(v9962)
  t846 = extract<15:8>(v9962)
  t847 = extract<63:56>(v10446)
  t848 = extract<55:48>(v10446)
  t849 = extract<47:40>(v10446)
  t850 = extract<39:32>(v10446)
  t851 = extract<31:24>(v10446)
  t852 = extract<23:16>(v10446)
  t853 = extract<15:8>(v10446)
  t854 = extract<63:56>(v10671)
  t855 = extract<55:48>(v10671)
  t856 = extract<47:40>(v10671)
  t857 = extract<39:32>(v10671)
  t858 = extract<31:24>(v10671)
  t859 = extract<23:16>(v10671)
  t860 = extract<15:8>(v10671)
  t861 = extract<63:56>(v10690)
  t862 = extract<55:48>(v10690)
  t863 = extract<47:40>(v10690)
  t864 = extract<39:32>(v10690)
  t865 = extract<31:24>(v10690)
  t866 = extract<23:16>(v10690)
  t867 = extract<15:8>(v10690)
  t868 = extract<63:56>(v10716)
  t869 = extract<55:48>(v10716)
  t870 = extract<47:40>(v10716)
  t871 = extract<39:32>(v10716)
  t872 = extract<31:24>(v10716)
  t873 = extract<23:16>(v10716)
  t874 = extract<15:8>(v10716)
  t875 = extract<63:56>(v10729)
  t876 = extract<55:48>(v10729)
  t877 = extract<47:40>(v10729)
  t878 = extract<39:32>(v10729)
  t879 = extract<31:24>(v10729)
  t880 = extract<23:16>(v10729)
  t881 = extract<15:8>(v10729)
  t882 = extract<63:56>(v10742)
  t883 = extract<55:48>(v10742)
  t884 = extract<47:40>(v10742)
  t885 = extract<39:32>(v10742)
  t886 = extract<31:24>(v10742)
  t887 = extract<23:16>(v10742)
  t888 = extract<15:8>(v10742)
  t889 = extract<63:56>(v10755)
  t890 = extract<55:48>(v10755)
  t891 = extract<47:40>(v10755)
  t892 = extract<39:32>(v10755)
  t893 = extract<31:24>(v10755)
  t894 = extract<23:16>(v10755)
  t895 = extract<15:8>(v10755)
  t896 = extract<31:0>(v13149)
  t897 = extract<31:0>(v13221)
  t898 = extract<31:0>(v13297)
  t899 = extract<31:0>(v13433)
  t900 = (v13479 - v13486)
  t901 = extract<31:0>(v13524)
  t902 = extract<63:56>(v13572)
  t903 = extract<55:48>(v13572)
  t904 = extract<47:40>(v13572)
  t905 = extract<39:32>(v13572)
  t906 = extract<31:24>(v13572)
  t907 = extract<23:16>(v13572)
  t908 = extract<15:8>(v13572)
  t909 = extract<63:56>(v14112)
  t910 = extract<55:48>(v14112)
  t911 = extract<47:40>(v14112)
  t912 = extract<39:32>(v14112)
  t913 = extract<31:24>(v14112)
  t914 = extract<23:16>(v14112)
  t915 = extract<15:8>(v14112)
  t916 = extract<63:56>(v14140)
  t917 = extract<55:48>(v14140)
  t918 = extract<47:40>(v14140)
  t919 = extract<39:32>(v14140)
  t920 = extract<31:24>(v14140)
  t921 = extract<23:16>(v14140)
  t922 = extract<15:8>(v14140)
  t923 = extract<31:0>(v14160)
  t924 = (v14167 & 0xbcc9d82)
  t925 = (v14178 - v14131)
  t926 = (extract<31:0>(v14200) | v14170)
  t927 = (v14131 - v14055)
  t928 = (extract<31:0>(v14147) + zext<?>(v14212))
  t929 = (v14218 - v14202)
  t930 = (v14227 + 0xde64ec1)
  t931 = extract<31:0>(v14288)
  t932 = extract<63:56>(v14008)
  t933 = extract<55:48>(v14008)
  t934 = extract<47:40>(v14008)
  t935 = extract<39:32>(v14008)
  t936 = extract<31:24>(v14008)
  t937 = extract<23:16>(v14008)
  t938 = extract<15:8>(v14008)
  t939 = extract<63:56>(v14573)
  t940 = extract<55:48>(v14573)
  t941 = extract<47:40>(v14573)
  t942 = extract<39:32>(v14573)
  t943 = extract<31:24>(v14573)
  t944 = extract<23:16>(v14573)
  t945 = extract<15:8>(v14573)
  t946 = extract<63:56>(v14596)
  t947 = extract<55:48>(v14596)
  t948 = extract<47:40>(v14596)
  t949 = extract<39:32>(v14596)
  t950 = extract<31:24>(v14596)
  t951 = extract<23:16>(v14596)
  t952 = extract<15:8>(v14596)
  t953 = (0xd1564be & extract<31:0>(v14160))
  t954 = (v14818 - v14811)
  t955 = ((0x68ab25f + extract<31:0>(v14140)) + zext<?>(v14834))
  t956 = (v14818 - v14849)
  t957 = (v14840 - (v14759 + zext<?>(v14858)))
  t958 = extract<63:56>(v15110)
  t959 = extract<55:48>(v15110)
  t960 = extract<47:40>(v15110)
  t961 = extract<39:32>(v15110)
  t962 = extract<31:24>(v15110)
  t963 = extract<23:16>(v15110)
  t964 = extract<15:8>(v15110)
  t965 = extract<63:56>(v15270)
  t966 = extract<55:48>(v15270)
  t967 = extract<47:40>(v15270)
  t968 = extract<39:32>(v15270)
  t969 = extract<31:24>(v15270)
  t970 = extract<23:16>(v15270)
  t971 = extract<15:8>(v15270)
  t972 = extract<63:56>(v15414)
  t973 = extract<55:48>(v15414)
  t974 = extract<47:40>(v15414)
  t975 = extract<39:32>(v15414)
  t976 = extract<31:24>(v15414)
  t977 = extract<23:16>(v15414)
  t978 = extract<15:8>(v15414)
  t979 = extract<63:56>(v16116)
  t980 = extract<55:48>(v16116)
  t981 = extract<47:40>(v16116)
  t982 = extract<39:32>(v16116)
  t983 = extract<31:24>(v16116)
  t984 = extract<23:16>(v16116)
  t985 = extract<15:8>(v16116)
  t986 = extract<63:56>(v16120)
  t987 = extract<55:48>(v16120)
  t988 = extract<47:40>(v16120)
  t989 = extract<39:32>(v16120)
  t990 = extract<31:24>(v16120)
  t991 = extract<23:16>(v16120)
  t992 = extract<15:8>(v16120)
  t993 = extract<63:56>(v16140)
  t994 = extract<55:48>(v16140)
  t995 = extract<47:40>(v16140)
  t996 = extract<39:32>(v16140)
  t997 = extract<31:24>(v16140)
  t998 = extract<23:16>(v16140)
  t999 = extract<15:8>(v16140)
  t1000 = extract<63:56>(v16136)
  t1001 = extract<55:48>(v16136)
  t1002 = extract<47:40>(v16136)
  t1003 = extract<39:32>(v16136)
  t1004 = extract<31:24>(v16136)
  t1005 = extract<23:16>(v16136)
  t1006 = extract<15:8>(v16136)
  t1007 = extract<63:56>(v16094)
  t1008 = extract<55:48>(v16094)
  t1009 = extract<47:40>(v16094)
  t1010 = extract<39:32>(v16094)
  t1011 = extract<31:24>(v16094)
  t1012 = extract<23:16>(v16094)
  t1013 = extract<15:8>(v16094)
  t1014 = extract<63:56>(v16128)
  t1015 = extract<55:48>(v16128)
  t1016 = extract<47:40>(v16128)
  t1017 = extract<39:32>(v16128)
  t1018 = extract<31:24>(v16128)
  t1019 = extract<23:16>(v16128)
  t1020 = extract<15:8>(v16128)
  t1021 = extract<7:0>(v16405)
  t1022 = (0x2 * extract<7:0>(v16405))
  t1023 = (0x3 * extract<7:0>(v16405))
  t1024 = (0x4 * extract<7:0>(v16405))
  t1025 = (0x5 * extract<7:0>(v16405))
  t1026 = (0x6 * extract<7:0>(v16405))
  t1027 = (0x7 * extract<7:0>(v16405))
  t1028 = (0x8 * extract<7:0>(v16405))
  t1029 = (0x9 * extract<7:0>(v16405))
  t1030 = (0xa * extract<7:0>(v16405))
  t1031 = (0xb * extract<7:0>(v16405))
  t1032 = (0xc * extract<7:0>(v16405))
  t1033 = (0xd * extract<7:0>(v16405))
  t1034 = (0xe * extract<7:0>(v16405))
  t1035 = (0xf * extract<7:0>(v16405))
  t1036 = (0x10 * extract<7:0>(v16405))
  t1037 = (0x11 * extract<7:0>(v16405))
  t1038 = (0x12 * extract<7:0>(v16405))
  t1039 = (0x13 * extract<7:0>(v16405))
  t1040 = (0x14 * extract<7:0>(v16405))
  t1041 = (0x15 * extract<7:0>(v16405))
  t1042 = (0x16 * extract<7:0>(v16405))
  t1043 = (0x17 * extract<7:0>(v16405))
  t1044 = (0x18 * extract<7:0>(v16405))
  t1045 = (0x19 * extract<7:0>(v16405))
  t1046 = (0x1a * extract<7:0>(v16405))
  t1047 = (0x1b * extract<7:0>(v16405))
  t1048 = (0x1c * extract<7:0>(v16405))
  t1049 = (0x1d * extract<7:0>(v16405))
  t1050 = (0x1e * extract<7:0>(v16405))
  t1051 = (0x1f * extract<7:0>(v16405))
  t1052 = (0x20 * extract<7:0>(v16405))
  t1053 = (0x21 * extract<7:0>(v16405))
  t1054 = (0x22 * extract<7:0>(v16405))
  t1055 = (0x23 * extract<7:0>(v16405))
  t1056 = (0x24 * extract<7:0>(v16405))
  t1057 = (0x25 * extract<7:0>(v16405))
  t1058 = (0x26 * extract<7:0>(v16405))
  t1059 = (0x27 * extract<7:0>(v16405))
  t1060 = (0x28 * extract<7:0>(v16405))
  t1061 = (0x29 * extract<7:0>(v16405))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815f6310: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fc1d20: mov rbp, rsp
    rbp = v2770;

    // 0x180fc1d2a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180fc1d48: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180fc1d64: mov rdi, rcx
    rdi = v2837;

    // 0x180fc1d67: mov r11, rcx
    r11 = v2837;

    // 0x180fc1d6a: xor rdi, rdx
    rdi = v2839;

    // 0x180fc1d71: mov rax, rdi
    rax = v2852;

    // 0x180fc1d83: mov rsi, rdi
    rsi = v2852;

    // 0x180fc1d91: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180fc1dae: mov r8, r11
    r8 = v2843;

    // 0x180fc1db1: mov r14, r11
    r14 = v2843;

    // 0x180fc1db4: xor r8, rdi
    r8 = v2917;

    // 0x180fc1dbb: mov rax, r8
    rax = v2930;

    // 0x180fc1dc2: mov r11, r8
    r11 = v2930;

    // 0x180fc1dcb: mov rdx, r10
    rdx = v2904;

    // 0x180fc1dd0: shr r11, cl
    r11 = v2947;

    // 0x180fc1dd3: sub rdx, r15
    rdx = t1;

    // 0x180fc1de0: mov r13, r11
    r13 = v2980;

    // 0x180fc1e08: mov rdi, r14
    rdi = v2921;

    // 0x180fc1e0b: mov r11, r14
    r11 = v2921;

    // 0x180fc1e12: xor rdi, rsi
    rdi = v3023;

    // 0x180fc1e19: mov rax, rdi
    rax = v3047;

    // 0x180fc1e20: mov r8, rdi
    r8 = v3047;

    // 0x180fc1e62: xor r11, rsi
    r11 = v3129;

    // 0x180fc1e69: mov rax, r11
    rax = v3138;

    // 0x180fc1e70: mov r8, r11
    r8 = v3138;

    // 0x180fc1ece: mov r8, rbx
    r8 = v2792;

    // 0x180fc1eeb: imul rdx, rax
    rdx = v2965;

    // 0x180fc1efd: sub rsi, r15
    rsi = t2;

    // 0x180fc1f00: sub rsi, rdx
    rsi = t3;

    // 0x180fc1f03: add rdx, r15
    rdx = t4;

    // 0x180fc1f0b: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180fc1f17: xor rdi, rax
    rdi = t5;

    // 0x180fc1f2b: imul rax, rdi
    rax = t6;

    // 0x180fc1f2f: add rax, qword ptr [r12 + 0xa0]
    rax = t7;

    // 0x180fc1f48: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2824;

    // 0x180fc1f5d: mov r10, r13
    r10 = v3400;

    // 0x180fc1f60: xor r10, rcx
    r10 = v3404;

    // 0x180fc1f67: mov rax, r10
    rax = v3415;

    // 0x180fc1f79: mov r8, r10
    r8 = v3415;

    // 0x180fc1f8b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180fc1f96: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180fc1fa2: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180fc1fab: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180fc1fba: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180fc1fd5: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180fc1fe4: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180fc2011: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180fc2020: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x180fc2036: mov rsi, r13
    rsi = v3400;

    // 0x180fc2039: xor rsi, rdi
    rsi = v3616;

    // 0x180fc2040: mov rax, rsi
    rax = v3627;

    // 0x180fc2047: mov rdx, rsi
    rdx = v3627;

    // 0x180fc2066: mov r9, rdx
    r9 = v3653;

    // 0x180fc2070: xor r14, qword ptr [rbp - 0x60]
    r14 = t8;

    // 0x180fc2085: imul rax, r14
    rax = t9;

    // 0x180fc2090: add r11, rax
    r11 = t10;

    // 0x180fc20a5: mov rdx, rax
    rdx = v3740;

    // 0x180fc20a8: mov rsi, r15
    rsi = v3614;

    // 0x180fc20b2: sub rdx, r15
    rdx = v3753;

    // 0x180fc20b5: imul rdx, qword ptr [rbp - 0x58]
    rdx = v3768;

    // 0x180fc20ba: mov r15, r13
    r15 = v3400;

    // 0x180fc20bd: sub r13, rsi
    r13 = v3400;

    // 0x180fc20ce: add rsi, rax
    rsi = v3740;

    // 0x180fc20f8: mov r10, r15
    r10 = v3780;

    // 0x180fc2102: xor r10, r14
    r10 = v3839;

    // 0x180fc2109: mov rax, r10
    rax = v3861;

    // 0x180fc2110: mov r11, r10
    r11 = v3861;

    // 0x180fc2155: mov r10, r15
    r10 = v3780;

    // 0x180fc2158: xor r10, rdi
    r10 = v3953;

    // 0x180fc215f: mov rax, r10
    rax = v3964;

    // 0x180fc2166: mov r11, r10
    r11 = v3964;

    // 0x180fc21a9: add rsi, r13
    rsi = v3782;

    // 0x180fc21af: mov r13, qword ptr [rbp - 0x98]
    r13 = v3614;

    // 0x180fc21b6: lea rax, [rdx + r13]
    rax = v3776;

    // 0x180fc21d1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3740;

    // 0x180fc21ff: mov r11, rsi
    r11 = v4095;

    // 0x180fc2202: mov rbx, rsi
    rbx = v4095;

    // 0x180fc2210: mov r8, r13
    r8 = v4087;

    // 0x180fc2244: or rcx, r14
    rcx = v4276;

    // 0x180fc224a: mov r14, rbx
    r14 = v4175;

    // 0x180fc22a5: or rsi, rcx
    rsi = v4429;

    // 0x180fc22b2: mov r10, rsi
    r10 = v4436;

    // 0x180fc22b5: mov rbx, rsi
    rbx = v4436;

    // 0x180fc22b8: xor r10, r8
    r10 = v4443;

    // 0x180fc22bf: mov rsi, r10
    rsi = v4456;

    // 0x180fc22c6: mov rdi, r10
    rdi = v4456;

    // 0x180fc22e8: mov r11, rbx
    r11 = v4447;

    // 0x180fc22eb: xor r11, r10
    r11 = v4498;

    // 0x180fc22f2: mov rsi, r11
    rsi = v4509;

    // 0x180fc22f9: mov r9, r11
    r9 = v4509;

    // 0x180fc2326: mov r10, rbx
    r10 = v4447;

    // 0x180fc2329: xor r10, r8
    r10 = v4564;

    // 0x180fc2330: mov rsi, r10
    rsi = v4586;

    // 0x180fc2337: mov r11, r10
    r11 = v4586;

    // 0x180fc236f: or rsi, rcx
    rsi = v4621;

    // 0x180fc2380: mov r10, rbx
    r10 = v4447;

    // 0x180fc2383: xor r10, r8
    r10 = v4682;

    // 0x180fc238a: mov rsi, r10
    rsi = v4693;

    // 0x180fc2391: mov r11, r10
    r11 = v4693;

    // 0x180fc23c8: or rsi, qword ptr [rbp - 0x58]
    rsi = v4758;

    // 0x180fc23cc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4108;

    // 0x180fc23d4: imul rcx, rsi
    rcx = v4785;

    // 0x180fc23d8: mov r10, rsi
    r10 = v4776;

    // 0x180fc23db: mov r8, qword ptr [rbp - 0x40]
    r8 = v3521;

    // 0x180fc23f5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2811;

    // 0x180fc23fd: add rax, rdx
    rax = v4829;

    // 0x180fc240a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x180fc241e: mov r9, qword ptr [rbp - 0x60]
    r9 = v3340;

    // 0x180fc2422: xor rdx, r9
    rdx = t11;

    // 0x180fc2451: imul rdx, r10
    rdx = v4913;

    // 0x180fc2465: add rax, rcx
    rax = v4943;

    // 0x180fc2482: xor rdx, r9
    rdx = t12;

    // 0x180fc24b1: imul rdx, r10
    rdx = v5021;

    // 0x180fc24c5: add rax, rcx
    rax = v5051;

    // 0x180fc24e2: xor rdx, r9
    rdx = t13;

    // 0x180fc2511: imul rdx, r10
    rdx = v5129;

    // 0x180fc2525: add rax, rcx
    rax = v5159;

    // 0x180fc2542: xor rdx, r9
    rdx = t14;

    // 0x180fc2571: imul rdx, r10
    rdx = v5237;

    // 0x180fc2585: add rax, rcx
    rax = v5267;

    // 0x180fc25a2: xor rdx, r9
    rdx = t15;

    // 0x180fc25d1: imul rdx, r10
    rdx = v5345;

    // 0x180fc25e5: add rax, rcx
    rax = v5375;

    // 0x180fc2602: xor rdx, r9
    rdx = t16;

    // 0x180fc2631: imul rdx, r10
    rdx = v5453;

    // 0x180fc2645: mov r11, rdi
    r11 = v4837;

    // 0x180fc2648: add rax, rcx
    rax = v5483;

    // 0x180fc2665: xor rdx, r9
    rdx = t17;

    // 0x180fc2694: imul rdx, r10
    rdx = v5563;

    // 0x180fc26a1: mov rdi, r8
    rdi = v4793;

    // 0x180fc26ab: add rax, rcx
    rax = v5595;

    // 0x180fc26c8: xor rdx, r9
    rdx = t18;

    // 0x180fc26f7: imul rcx, r10
    rcx = v5673;

    // 0x180fc270b: mov r9, r11
    r9 = v5495;

    // 0x180fc270e: add r8, rax
    r8 = v5703;

    // 0x180fc2749: mov rax, r10
    rax = v4791;

    // 0x180fc274c: imul rdx, r10
    rdx = v5763;

    // 0x180fc2760: add r14, rcx
    r14 = v5795;

    // 0x180fc27a3: imul rdx, r10
    rdx = v5875;

    // 0x180fc27b7: mov r10, rdi
    r10 = v5593;

    // 0x180fc27bd: mov r14, r9
    r14 = v5715;

    // 0x180fc27c4: add r12, rcx
    r12 = v5918;

    // 0x180fc27ee: imul rbx, rax
    rbx = v5970;

    // 0x180fc2805: mov rax, qword ptr [rbp - 0x98]
    rax = v3614;

    // 0x180fc280c: mov r12, rax
    r12 = v6016;

    // 0x180fc280f: xor r12, r15
    r12 = v6014;

    // 0x180fc2816: mov rsi, r12
    rsi = v6027;

    // 0x180fc281d: mov r9, r12
    r9 = v6027;

    // 0x180fc2832: add rdi, rdx
    rdi = v6006;

    // 0x180fc284d: mov r15, rax
    r15 = v6016;

    // 0x180fc2850: mov r12, rax
    r12 = v6016;

    // 0x180fc2853: xor r15, rdx
    r15 = v6096;

    // 0x180fc285a: mov rsi, r15
    rsi = v6109;

    // 0x180fc2861: mov rax, r15
    rax = v6109;

    // 0x180fc2876: mov r13, rax
    r13 = v6149;

    // 0x180fc2883: mov rax, r12
    rax = v6100;

    // 0x180fc2886: xor r12, rdx
    r12 = v6155;

    // 0x180fc288d: mov rsi, r12
    rsi = v6166;

    // 0x180fc2894: mov r15, r12
    r15 = v6166;

    // 0x180fc28c3: mov rsi, rax
    rsi = v6157;

    // 0x180fc28c6: mov rdx, rax
    rdx = v6157;

    // 0x180fc28c9: xor rsi, rdi
    rsi = v6226;

    // 0x180fc28d0: mov rax, rsi
    rax = v6239;

    // 0x180fc28d7: mov r15, rsi
    r15 = v6239;

    // 0x180fc28fc: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3340;

    // 0x180fc2900: xor r11, rcx
    r11 = t19;

    // 0x180fc2907: mov rcx, r13
    rcx = v6153;

    // 0x180fc2935: xor rdx, rdi
    rdx = v6370;

    // 0x180fc293c: mov rax, rdx
    rax = v6379;

    // 0x180fc2943: mov r12, rdx
    r12 = v6379;

    // 0x180fc294e: shr r12, cl
    r12 = v6396;

    // 0x180fc2981: mov rdi, rax
    rdi = v6457;

    // 0x180fc2995: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4447;

    // 0x180fc299c: xor rcx, rax
    rcx = v6477;

    // 0x180fc29a3: mov rsi, rcx
    rsi = v6488;

    // 0x180fc29aa: mov rdx, rcx
    rdx = v6488;

    // 0x180fc29ad: mov r8, rcx
    r8 = v6488;

    // 0x180fc29d1: mov rax, rdx
    rax = v6534;

    // 0x180fc29d4: sub rax, r13
    rax = v6556;

    // 0x180fc29e1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2921;

    // 0x180fc29e5: xor rcx, rdx
    rcx = v6566;

    // 0x180fc29ec: mov rsi, rcx
    rsi = v6577;

    // 0x180fc29f3: mov rdi, rcx
    rdi = v6577;

    // 0x180fc29f6: mov r9, rcx
    r9 = v6577;

    // 0x180fc2a23: imul rcx, qword ptr [rbp - 0xa0]
    rcx = v6614;

    // 0x180fc2a32: lea r9, [rcx + r13]
    r9 = v6651;

    // 0x180fc2a36: mov rax, rdi
    rax = v6633;

    // 0x180fc2a5c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3780;

    // 0x180fc2a63: xor rdx, rax
    rdx = v6703;

    // 0x180fc2a6a: mov rsi, rdx
    rsi = v6714;

    // 0x180fc2a71: mov rbx, rdx
    rbx = v6714;

    // 0x180fc2a94: sub r10, r14
    r10 = v6762;

    // 0x180fc2ab3: mov r9, qword ptr [rbp - 0x78]
    r9 = v3495;

    // 0x180fc2ab7: mov rax, r9
    rax = v6809;

    // 0x180fc2aba: xor rax, rdi
    rax = t20;

    // 0x180fc2abd: imul rax, rdi
    rax = t21;

    // 0x180fc2ac1: mov rsi, rax
    rsi = v6820;

    // 0x180fc2ac4: shr rsi, 0x3c
    rsi = t22;

    // 0x180fc2ac8: mov r15, rax
    r15 = v6820;

    // 0x180fc2ace: shr r15, cl
    r15 = t23;

    // 0x180fc2ad1: mov ecx, esi
    rcx = t24;

    // 0x180fc2ad3: shr r15, cl
    r15 = t25;

    // 0x180fc2ad6: xor r15, rax
    r15 = t26;

    // 0x180fc2ae3: mov rdx, r9
    rdx = v6809;

    // 0x180fc2ae6: mov r8, r9
    r8 = v6809;

    // 0x180fc2ae9: xor rdx, rax
    rdx = t27;

    // 0x180fc2aec: imul rdx, rax
    rdx = t28;

    // 0x180fc2af0: mov rsi, rdx
    rsi = v6874;

    // 0x180fc2af3: shr rsi, 0x3c
    rsi = t29;

    // 0x180fc2af7: mov r9, rdx
    r9 = v6874;

    // 0x180fc2afd: shr r9, cl
    r9 = t30;

    // 0x180fc2b00: mov ecx, esi
    rcx = t31;

    // 0x180fc2b02: shr r9, cl
    r9 = t32;

    // 0x180fc2b05: imul r15, rdi
    r15 = t33;

    // 0x180fc2b09: xor r9, rdx
    r9 = t34;

    // 0x180fc2b0c: imul r9, rax
    r9 = t35;

    // 0x180fc2b10: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2811;

    // 0x180fc2b28: mov rax, qword ptr [rbp - 0x50]
    rax = v4049;

    // 0x180fc2b32: mov r11, rcx
    r11 = v6923;

    // 0x180fc2b39: sub rbx, r14
    rbx = v6984;

    // 0x180fc2b3c: sub rbx, r10
    rbx = v6992;

    // 0x180fc2b54: xor r9, r15
    r9 = t36;

    // 0x180fc2b67: sete r10b
    r10 = t37;

    // 0x180fc2b7c: mov rdi, r8
    rdi = v6865;

    // 0x180fc2b7f: xor rdi, rax
    rdi = t38;

    // 0x180fc2b82: imul rdi, rax
    rdi = t39;

    // 0x180fc2b86: mov rsi, rdi
    rsi = v7077;

    // 0x180fc2b89: shr rsi, 0x3c
    rsi = t40;

    // 0x180fc2b8d: mov r9, rdi
    r9 = v7077;

    // 0x180fc2b93: shr r9, cl
    r9 = t41;

    // 0x180fc2b96: mov ecx, esi
    rcx = t42;

    // 0x180fc2b98: shr r9, cl
    r9 = t43;

    // 0x180fc2ba5: mov rsi, qword ptr [rbp - 0x38]
    rsi = t44;

    // 0x180fc2ba9: mov r14, qword ptr [rbp - 0x80]
    r14 = v5807;

    // 0x180fc2bb1: xor r9, rdi
    r9 = t45;

    // 0x180fc2bb4: imul r9, rax
    r9 = t46;

    // 0x180fc2bb8: xor r9, r15
    r9 = t47;

    // 0x180fc2bca: sete cl
    rcx = t48;

    // 0x180fc2bcd: mov r9, rcx
    r9 = v7163;

    // 0x180fc2bde: mov rdi, r8
    rdi = v6865;

    // 0x180fc2be1: mov r14, r8
    r14 = v6865;

    // 0x180fc2be4: xor rdi, rax
    rdi = t49;

    // 0x180fc2be7: imul rdi, rax
    rdi = t50;

    // 0x180fc2beb: mov rsi, rdi
    rsi = v7191;

    // 0x180fc2bee: shr rsi, 0x3c
    rsi = t51;

    // 0x180fc2bf2: mov r8, rdi
    r8 = v7191;

    // 0x180fc2bf8: shr r8, cl
    r8 = t52;

    // 0x180fc2bfb: mov ecx, esi
    rcx = t53;

    // 0x180fc2bfd: shr r8, cl
    r8 = t54;

    // 0x180fc2c00: xor r8, rdi
    r8 = t55;

    // 0x180fc2c03: imul r8, rax
    r8 = t56;

    // 0x180fc2c07: mov eax, r10d
    rax = t57;

    // 0x180fc2c0a: and al, r9b
    rax = t58;

    // 0x180fc2c0d: and al, r11b
    rax = t59;

    // 0x180fc2c10: xor r8, r15
    r8 = t60;

    // 0x180fc2c22: sete sil
    rsi = t61;

    // 0x180fc2c26: mov r10d, esi
    r10 = t62;

    // 0x180fc2c39: mov r8, r14
    r8 = v7182;

    // 0x180fc2c3c: xor r8, rdi
    r8 = t63;

    // 0x180fc2c3f: imul r8, rdi
    r8 = t64;

    // 0x180fc2c43: mov rsi, r8
    rsi = v7300;

    // 0x180fc2c46: shr rsi, 0x3c
    rsi = t65;

    // 0x180fc2c4a: mov r9, r8
    r9 = v7300;

    // 0x180fc2c50: shr r9, cl
    r9 = t66;

    // 0x180fc2c53: mov ecx, esi
    rcx = t67;

    // 0x180fc2c55: shr r9, cl
    r9 = t68;

    // 0x180fc2c58: xor r9, r8
    r9 = t69;

    // 0x180fc2c5b: imul r9, rdi
    r9 = t70;

    // 0x180fc2c5f: xor r9, r15
    r9 = t71;

    // 0x180fc2c62: sub r9, qword ptr [rbp - 0x18]
    r9 = t72;

    // 0x180fc2c66: sub r9, qword ptr [rbp - 0x20]
    r9 = v7352;

    // 0x180fc2c6a: sub r9, qword ptr [rbp - 0x28]
    r9 = v7360;

    // 0x180fc2c6e: sub r9, qword ptr [rbp - 0x30]
    r9 = v7368;

    // 0x180fc2c7c: add rcx, r9
    rcx = t73;

    // 0x180fc2c7f: mov r9, rcx
    r9 = v7386;

    // 0x180fc2c90: imul rdx, qword ptr [rbp - 0xe8]
    rdx = t74;

    // 0x180fc2c98: mov r8, rdx
    r8 = v7400;

    // 0x180fc2c9b: shr r8, 0x20
    r8 = t75;

    // 0x180fc2ca4: mov esi, r8d
    rsi = t76;

    // 0x180fc2ca7: and esi, ecx
    rsi = t77;

    // 0x180fc2ca9: lea edi, [r8 + 0x3fff9]
    rdi = t78;

    // 0x180fc2cb0: and edi, ecx
    rdi = t79;

    // 0x180fc2cce: mov r14, rdx
    r14 = v7400;

    // 0x180fc2cd1: shr r14, 0x32
    r14 = t80;

    // 0x180fc2cd7: adc r14w, 0
    r14 = t81;

    // 0x180fc2ce6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3686;

    // 0x180fc2ced: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5932;

    // 0x180fc2cf8: dec r14d
    r14 = t82;

    // 0x180fc2cfb: shr r14d, 0xd
    r14 = t83;

    // 0x180fc2cff: and r14d, 1
    r14 = t84;

    // 0x180fc2d03: shr rdx, 0x3f
    rdx = t85;

    // 0x180fc2d07: mov r10d, edx
    r10 = t86;

    // 0x180fc2d0a: xor r10b, r14b
    r10 = t87;

    // 0x180fc2d0d: and r10b, dl
    r10 = t88;

    // 0x180fc2d1a: mov rsi, r8
    rsi = v7406;

    // 0x180fc2d1d: xor rsi, rax
    rsi = t89;

    // 0x180fc2d20: imul rsi, rax
    rsi = t90;

    // 0x180fc2d24: mov rdi, rsi
    rdi = v7584;

    // 0x180fc2d27: shr rdi, 0x3c
    rdi = t91;

    // 0x180fc2d2b: mov r11, rsi
    r11 = v7584;

    // 0x180fc2d2e: mov r15b, byte ptr [rbp - 0x48]
    r15 = t92;

    // 0x180fc2d32: mov ecx, r15d
    rcx = t93;

    // 0x180fc2d35: shr r11, cl
    r11 = t94;

    // 0x180fc2d38: mov ecx, edi
    rcx = t95;

    // 0x180fc2d3a: shr r11, cl
    r11 = t96;

    // 0x180fc2d3d: xor r10b, r14b
    r10 = t97;

    // 0x180fc2d4a: mov rdi, r8
    rdi = v7406;

    // 0x180fc2d4d: mov r9, r8
    r9 = v7406;

    // 0x180fc2d50: xor rdi, rax
    rdi = t98;

    // 0x180fc2d53: imul rdi, rax
    rdi = t99;

    // 0x180fc2d57: mov r12, rdi
    r12 = v7641;

    // 0x180fc2d5a: shr r12, 0x3c
    r12 = t100;

    // 0x180fc2d5e: mov r14, rdi
    r14 = v7641;

    // 0x180fc2d61: mov ecx, r15d
    rcx = t101;

    // 0x180fc2d64: shr r14, cl
    r14 = t102;

    // 0x180fc2d67: mov ecx, r12d
    rcx = t103;

    // 0x180fc2d6a: shr r14, cl
    r14 = t104;

    // 0x180fc2d6d: xor r11, rsi
    r11 = t105;

    // 0x180fc2d7a: imul r11, rcx
    r11 = t106;

    // 0x180fc2d7e: xor r14, rdi
    r14 = t107;

    // 0x180fc2d81: imul r14, rax
    r14 = t108;

    // 0x180fc2d85: xor r11, r14
    r11 = t109;

    // 0x180fc2d96: mov rdi, r9
    rdi = v7632;

    // 0x180fc2d99: xor rdi, r8
    rdi = t110;

    // 0x180fc2d9c: imul rdi, r8
    rdi = t111;

    // 0x180fc2da0: mov rsi, rdi
    rsi = v7729;

    // 0x180fc2da3: shr rsi, 0x3c
    rsi = t112;

    // 0x180fc2da7: mov r12, rdi
    r12 = v7729;

    // 0x180fc2daa: mov ecx, r15d
    rcx = t113;

    // 0x180fc2dad: shr r12, cl
    r12 = t114;

    // 0x180fc2db0: mov ecx, esi
    rcx = t115;

    // 0x180fc2db2: shr r12, cl
    r12 = t116;

    // 0x180fc2dbf: xor rcx, r11
    rcx = t117;

    // 0x180fc2dc2: xor r12, rdi
    r12 = t118;

    // 0x180fc2dc5: imul r12, r8
    r12 = t119;

    // 0x180fc2dc9: xor r12, r14
    r12 = t120;

    // 0x180fc2dd6: xor rdi, r12
    rdi = t121;

    // 0x180fc2dd9: or rdi, rcx
    rdi = t122;

    // 0x180fc2de6: xor r9, r8
    r9 = t123;

    // 0x180fc2de9: imul r9, r8
    r9 = t124;

    // 0x180fc2ded: mov rsi, r9
    rsi = v7816;

    // 0x180fc2df0: shr rsi, 0x3c
    rsi = t125;

    // 0x180fc2df4: mov r12, r9
    r12 = v7816;

    // 0x180fc2df7: mov ecx, r15d
    rcx = t126;

    // 0x180fc2dfa: shr r12, cl
    r12 = t127;

    // 0x180fc2dfd: mov ecx, esi
    rcx = t128;

    // 0x180fc2dff: shr r12, cl
    r12 = t129;

    // 0x180fc2e02: xor r12, r9
    r12 = t130;

    // 0x180fc2e05: imul r12, r8
    r12 = t131;

    // 0x180fc2e09: xor r12, r14
    r12 = t132;

    // 0x180fc2e16: xor rcx, r12
    rcx = t133;

    // 0x180fc2e19: or rcx, rdi
    rcx = t134;

    // 0x180fc2e1c: not r10b
    r10 = t135;

    // 0x180fc2e1f: setne cl
    rcx = t136;

    // 0x180fc2e22: and cl, r10b
    rcx = t137;

    // 0x180fc2e25: mov esi, edx
    rsi = t138;

    // 0x180fc2e27: xor sil, cl
    rsi = t139;

    // 0x180fc2e2a: and sil, dl
    rsi = t140;

    // 0x180fc2e2d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7018;

    // 0x180fc2e31: sub rbx, rdx
    rbx = v7000;

    // 0x180fc2e34: mov rdi, qword ptr [rbp - 0x110]
    rdi = v7457;

    // 0x180fc2e3b: sub rbx, rdi
    rbx = v7915;

    // 0x180fc2e4b: add r13, qword ptr [rbp - 0x108]
    r13 = v3469;

    // 0x180fc2e59: add r13, qword ptr [rbp - 0x20]
    r13 = v7951;

    // 0x180fc2e5d: add r13, qword ptr [rbp - 0x28]
    r13 = v7959;

    // 0x180fc2e61: add r13, rdx
    r13 = v7967;

    // 0x180fc2e64: add r13, rdi
    r13 = v7975;

    // 0x180fc2e74: xor sil, cl
    rsi = t141;

    // 0x180fc2e77: movzx ecx, sil
    rcx = t142;

    // 0x180fc2e7b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6964;

    // 0x180fc2e89: add rdx, rax
    rdx = v7993;

    // 0x180fc2e9a: mov rax, qword ptr [rbp - 0x40]
    rax = v3521;

    // 0x180fc2eba: add rax, qword ptr [rbp - 0x148]
    rax = t143;

    // 0x180fc2ec1: add rax, rdx
    rax = t144;

    // 0x180fc2ed1: mov rcx, rsi
    rcx = v8012;

    // 0x180fc2ed4: or rcx, qword ptr [rbp - 0x10]
    rcx = v6934;

    // 0x180fc2edc: or rcx, qword ptr [rbp - 0x58]
    rcx = v3277;

    // 0x180fc2ee0: or rcx, qword ptr [rbp - 0x38]
    rcx = v8117;

    // 0x180fc2ee4: or rcx, qword ptr [rbp - 0xc8]
    rcx = v8124;

    // 0x180fc2ef6: imul rax, rcx
    rax = v8079;

    // 0x180fc2efa: add rdx, rax
    rdx = t145;

    // 0x180fc2f01: mov r11, qword ptr [rbp - 0x118]
    r11 = v7400;

    // 0x180fc2f08: lea edi, [r11 + 1]
    rdi = t146;

    // 0x180fc2f11: and edi, ebx
    rdi = t147;

    // 0x180fc2f13: mov r15, r11
    r15 = v8179;

    // 0x180fc2f16: shr r15, 0x1a
    r15 = t148;

    // 0x180fc2f1f: mov edx, r15d
    rdx = t149;

    // 0x180fc2f22: or edx, esi
    rdx = t150;

    // 0x180fc2f28: sete cl
    rcx = t151;

    // 0x180fc2f2b: add ecx, r15d
    rcx = t152;

    // 0x180fc2f2e: and ecx, 0x3f
    rcx = t153;

    // 0x180fc2f31: neg edx
    rdx = t154;

    // 0x180fc2f33: add edx, r15d
    rdx = t155;

    // 0x180fc2f36: add edx, 0x3ffffc0
    rdx = t156;

    // 0x180fc2f3c: mov r12d, ecx
    r12 = t153;

    // 0x180fc2f3f: and r12d, edx
    r12 = t157;

    // 0x180fc2f42: add ecx, edx
    rcx = t158;

    // 0x180fc2f44: mov r14d, ecx
    r14 = t158;

    // 0x180fc2f47: sub ecx, r12d
    rcx = t159;

    // 0x180fc2f4a: mov r12d, ecx
    r12 = t159;

    // 0x180fc2f4d: shl rcx, 0x1a
    rcx = t160;

    // 0x180fc2f51: or rdi, rcx
    rdi = t161;

    // 0x180fc2f54: and edx, ebx
    rdx = t162;

    // 0x180fc2f56: and r14d, ebx
    r14 = t163;

    // 0x180fc2f59: and r12d, ebx
    r12 = t164;

    // 0x180fc2f5c: mov r13, r11
    r13 = v8179;

    // 0x180fc2f5f: shr r13, 0x34
    r13 = t165;

    // 0x180fc2f63: lea eax, [r15 + rsi]
    rax = t166;

    // 0x180fc2f67: and eax, ebx
    rax = t167;

    // 0x180fc2f6d: setb cl
    rcx = t168;

    // 0x180fc2f75: seta sil
    rsi = t169;

    // 0x180fc2f7b: adc si, 0
    rsi = t170;

    // 0x180fc2f82: adc cx, r13w
    rcx = t171;

    // 0x180fc2f86: sub ecx, esi
    rcx = t172;

    // 0x180fc2f88: shl rcx, 0x34
    rcx = t173;

    // 0x180fc2f96: and rdi, rax
    rdi = t174;

    // 0x180fc2f99: mov r10, qword ptr [rbp - 0x78]
    r10 = v3495;

    // 0x180fc2f9d: sub rdi, r10
    rdi = t175;

    // 0x180fc2fa0: add rdi, rcx
    rdi = t176;

    // 0x180fc2fa3: and r15d, 0x3f
    r15 = t177;

    // 0x180fc2fa7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7632;

    // 0x180fc2fab: lea eax, [rdx + 1]
    rax = t178;

    // 0x180fc2fae: mov ecx, eax
    rcx = t178;

    // 0x180fc2fb0: and ecx, 0x1fff
    rcx = t179;

    // 0x180fc2fb6: shl ecx, 6
    rcx = t180;

    // 0x180fc2fb9: mov esi, eax
    rsi = t178;

    // 0x180fc2fbb: shl eax, 6
    rax = t181;

    // 0x180fc2fbe: and eax, 0x3f80000
    rax = t182;

    // 0x180fc2fc3: or eax, ecx
    rax = t183;

    // 0x180fc2fc5: lea r8d, [rax + r15]
    r8 = t184;

    // 0x180fc2fc9: mov r14, r8
    r14 = v8533;

    // 0x180fc2fcc: shl r14, 0x1a
    r14 = t185;

    // 0x180fc2fd0: mov r12d, r11d
    r12 = t186;

    // 0x180fc2fd3: and r12d, 0x3ffffff
    r12 = t187;

    // 0x180fc2fda: or r12, r14
    r12 = t188;

    // 0x180fc2fdd: mov r9, qword ptr [rbp - 0x10]
    r9 = v6934;

    // 0x180fc2fe5: mov r13d, edx
    r13 = t189;

    // 0x180fc2fe8: and r13d, ebx
    r13 = t190;

    // 0x180fc2feb: and esi, ebx
    rsi = t191;

    // 0x180fc2fed: mov edx, esi
    rdx = t191;

    // 0x180fc2fef: shr edx, 0x14
    rdx = t192;

    // 0x180fc2ff2: mov r14, r11
    r14 = v8179;

    // 0x180fc2ff5: shr r14, 0x3a
    r14 = t193;

    // 0x180fc2ffc: mov esi, r14d
    rsi = t194;

    // 0x180fc2fff: adc esi, 0
    rsi = t195;

    // 0x180fc3002: shl esi, 6
    rsi = t196;

    // 0x180fc3007: adc esi, edx
    rsi = t197;

    // 0x180fc3013: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3340;

    // 0x180fc3017: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6066;

    // 0x180fc3025: adc si, 0
    rsi = t198;

    // 0x180fc3029: movzx eax, si
    rax = t199;

    // 0x180fc302c: shl rax, 0x34
    rax = t200;

    // 0x180fc303a: and r12, rcx
    r12 = t201;

    // 0x180fc303d: sub r12, r10
    r12 = t202;

    // 0x180fc3040: add r12, rax
    r12 = t203;

    // 0x180fc3043: sub r12, rdi
    r12 = v8712;

    // 0x180fc304b: add r12, rdi
    r12 = v8564;

    // 0x180fc304e: add r10, r12
    r10 = v8457;

    // 0x180fc3051: mov r15, qword ptr [rbp - 0x28]
    r15 = v8014;

    // 0x180fc3055: mov rax, qword ptr [rbp - 0x38]
    rax = v7439;

    // 0x180fc3059: or r15, rax
    r15 = v8750;

    // 0x180fc3063: add r12, r10
    r12 = v8740;

    // 0x180fc3066: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8099;

    // 0x180fc306a: or rcx, rax
    rcx = v8750;

    // 0x180fc3071: mov rax, qword ptr [rbp - 0xe8]
    rax = v3508;

    // 0x180fc3082: imul r10, rax
    r10 = t204;

    // 0x180fc308a: add r10, rax
    r10 = v8799;

    // 0x180fc3097: imul rax, qword ptr [rbp - 0x158]
    rax = t205;

    // 0x180fc309f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3377;

    // 0x180fc30a6: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8825;

    // 0x180fc30ab: add rcx, rax
    rcx = t206;

    // 0x180fc30b5: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3780;

    // 0x180fc30bc: sub rdi, rdx
    rdi = t207;

    // 0x180fc30c3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7632;

    // 0x180fc30c7: shl edx, 0xf
    rdx = t208;

    // 0x180fc30ca: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3482;

    // 0x180fc30d1: lea ecx, [rdx + rsi]
    rcx = t209;

    // 0x180fc30d4: lea eax, [rdx + rsi]
    rax = t210;

    // 0x180fc30d7: add eax, 0x345927
    rax = t211;

    // 0x180fc30dc: and edx, 0x3ff8000
    rdx = t212;

    // 0x180fc30e2: and ecx, ebx
    rcx = t213;

    // 0x180fc30e4: and eax, ebx
    rax = t214;

    // 0x180fc30e6: mov r9, rsi
    r9 = v8874;

    // 0x180fc30e9: mov r8, rsi
    r8 = v8874;

    // 0x180fc30f0: shr r11, 0x2b
    r11 = t215;

    // 0x180fc30f4: shl r14d, 0xf
    r14 = t216;

    // 0x180fc30fd: seta r13b
    r13 = t217;

    // 0x180fc3101: and r11d, 0x7fff
    r11 = t218;

    // 0x180fc3108: lea esi, [r11 + r9]
    rsi = t219;

    // 0x180fc310c: add esi, r14d
    rsi = t220;

    // 0x180fc310f: lea edx, [rsi + r13]
    rdx = t221;

    // 0x180fc3113: and edx, ebx
    rdx = t222;

    // 0x180fc3117: adc esi, r13d
    rsi = t223;

    // 0x180fc311a: and ebx, esi
    rbx = t224;

    // 0x180fc311c: shl rsi, 0x1a
    rsi = t225;

    // 0x180fc3120: or rax, rsi
    rax = t226;

    // 0x180fc3123: mov rcx, r8
    rcx = v8917;

    // 0x180fc312a: or r11d, r14d
    r11 = t227;

    // 0x180fc3132: seta sil
    rsi = t228;

    // 0x180fc3136: add r9d, r13d
    r9 = t229;

    // 0x180fc3143: sete r8b
    r8 = t230;

    // 0x180fc3147: and r8d, r13d
    r8 = t231;

    // 0x180fc314a: or r8d, esi
    r8 = t232;

    // 0x180fc3152: seta sil
    rsi = t233;

    // 0x180fc3158: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2673;

    // 0x180fc315f: mov r9, qword ptr [rbp - 0x48]
    r9 = v8036;

    // 0x180fc3166: mov r9, qword ptr [rbp - 0x30]
    r9 = v8160;

    // 0x180fc3179: mov r9, qword ptr [rbp - 0xa8]
    r9 = v8831;

    // 0x180fc3187: mov r12, rdx
    r12 = v9128;

    // 0x180fc318a: adc si, cx
    rsi = t234;

    // 0x180fc318d: add esi, r8d
    rsi = t235;

    // 0x180fc319a: and rax, rcx
    rax = t236;

    // 0x180fc319d: shl rsi, 0x34
    rsi = t237;

    // 0x180fc31a1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3340;

    // 0x180fc31a5: sub rax, rcx
    rax = t238;

    // 0x180fc31a8: sub rax, rdi
    rax = v9228;

    // 0x180fc31ab: add rax, rsi
    rax = t239;

    // 0x180fc31ae: mov r10, qword ptr [rbp - 0x50]
    r10 = v6964;

    // 0x180fc31b6: add rax, rdi
    rax = v8860;

    // 0x180fc31b9: add rcx, rax
    rcx = v9226;

    // 0x180fc31c3: add rax, rcx
    rax = v9266;

    // 0x180fc31d7: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t240;

    // 0x180fc31df: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4791;

    // 0x180fc31e6: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6457;

    // 0x180fc31ed: or r8, r13
    r8 = v9311;

    // 0x180fc31f0: mov rax, r8
    rax = v9315;

    // 0x180fc31f3: mov r11, qword ptr [rbp - 0x160]
    r11 = v3721;

    // 0x180fc31fa: imul rax, r11
    rax = v9324;

    // 0x180fc31fe: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3706;

    // 0x180fc3205: sub rsi, rax
    rsi = t241;

    // 0x180fc3212: mov r14, qword ptr [rbp - 0x70]
    r14 = v2792;

    // 0x180fc3219: add rdx, rsi
    rdx = t242;

    // 0x180fc321c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4095;

    // 0x180fc3223: add rsi, rdi
    rsi = v9332;

    // 0x180fc3226: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6934;

    // 0x180fc322e: sub rdx, rsi
    rdx = v9351;

    // 0x180fc323b: add r9, rdx
    r9 = t243;

    // 0x180fc323e: sub r11, rax
    r11 = t244;

    // 0x180fc3241: sub r11, rsi
    r11 = v9393;

    // 0x180fc3244: mov rdx, r11
    rdx = v9401;

    // 0x180fc324b: sub rdx, r9
    rdx = v9409;

    // 0x180fc3252: add rax, rcx
    rax = t245;

    // 0x180fc3255: add rax, rsi
    rax = v9427;

    // 0x180fc3258: add rax, r9
    rax = v9435;

    // 0x180fc325b: add rax, rdx
    rax = v9443;

    // 0x180fc3273: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3534;

    // 0x180fc3297: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8138;

    // 0x180fc329b: imul rcx, rsi
    rcx = v9491;

    // 0x180fc329f: add rdx, rcx
    rdx = v9511;

    // 0x180fc32b7: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3547;

    // 0x180fc32be: sub rdx, rax
    rdx = t246;

    // 0x180fc32cb: add rcx, rdx
    rcx = t247;

    // 0x180fc32ce: imul rcx, rsi
    rcx = v9555;

    // 0x180fc32df: add rdx, rcx
    rdx = t248;

    // 0x180fc32ea: mov rax, qword ptr [rbp - 0x188]
    rax = v3560;

    // 0x180fc32f1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3614;

    // 0x180fc32f8: sub rax, rcx
    rax = v9596;

    // 0x180fc32fb: mov r10, qword ptr [rbp - 0x78]
    r10 = v8781;

    // 0x180fc32ff: mov r9, r10
    r9 = v9608;

    // 0x180fc3302: or r9, qword ptr [rbp - 0x58]
    r9 = v3277;

    // 0x180fc3306: imul rax, r9
    rax = v9600;

    // 0x180fc330a: add rax, rcx
    rax = v9619;

    // 0x180fc3322: mov rax, qword ptr [rbp - 0x190]
    rax = v3586;

    // 0x180fc3336: mov r11, qword ptr [rbp - 0x198]
    r11 = v3573;

    // 0x180fc335c: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3010;

    // 0x180fc3365: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7163;

    // 0x180fc3369: and ecx, dword ptr [rbp - 0xac]
    rcx = t249;

    // 0x180fc336f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2811;

    // 0x180fc3373: mov eax, dword ptr [rbp - 0xb0]
    rax = t250;

    // 0x180fc337e: mov rax, rsi
    rax = v9704;

    // 0x180fc3381: or rax, rbx
    rax = v9740;

    // 0x180fc3384: or rcx, rax
    rcx = v9742;

    // 0x180fc3390: mov rax, qword ptr [rbp - 0x170]
    rax = v4036;

    // 0x180fc339f: or rax, rcx
    rax = v9749;

    // 0x180fc33a2: or rax, r13
    rax = v9781;

    // 0x180fc33b3: add rdx, r11
    rdx = v9802;

    // 0x180fc33b6: add rax, rdi
    rax = v9644;

    // 0x180fc33b9: adc rdx, r14
    rdx = v9661;

    // 0x180fc33f4: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2824;

    // 0x180fc3411: add rdx, rcx
    rdx = v9883;

    // 0x180fc3426: add r8, rcx
    r8 = v9907;

    // 0x180fc342d: add r8, rdx
    r8 = v9897;

    // 0x180fc3438: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3599;

    // 0x180fc343f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4095;

    // 0x180fc3446: sub rax, rcx
    rax = v9946;

    // 0x180fc3449: imul rax, r9
    rax = v9950;

    // 0x180fc344d: add rax, rcx
    rax = v9958;

    // 0x180fc347b: mov r8, qword ptr [rbp - 0x108]
    r8 = v3469;

    // 0x180fc3482: lea rcx, [r8 + rax]
    rcx = v10004;

    // 0x180fc3486: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3482;

    // 0x180fc348d: mov rsi, r14
    rsi = v10008;

    // 0x180fc34a3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4791;

    // 0x180fc34aa: imul rdx, r9
    rdx = v10030;

    // 0x180fc34be: mov rsi, r14
    rsi = v10008;

    // 0x180fc34c1: sub rsi, rax
    rsi = v10062;

    // 0x180fc34c4: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8099;

    // 0x180fc34cc: mov r11, qword ptr [rbp - 0x138]
    r11 = v6789;

    // 0x180fc34d9: sub rsi, rdi
    rsi = v10088;

    // 0x180fc34ec: add rdx, rdi
    rdx = v10114;

    // 0x180fc34fc: mov r10, qword ptr [rbp - 0x28]
    r10 = v8014;

    // 0x180fc3504: add rcx, rax
    rcx = v10132;

    // 0x180fc3519: imul rax, r9
    rax = v10165;

    // 0x180fc3536: sub rcx, rdx
    rcx = v10179;

    // 0x180fc3558: add rcx, rdx
    rcx = v10225;

    // 0x180fc355b: add rcx, rsi
    rcx = v10227;

    // 0x180fc3578: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6534;

    // 0x180fc357f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6633;

    // 0x180fc359e: mov rsi, rdx
    rsi = v10293;

    // 0x180fc35ae: add rdx, rcx
    rdx = v10305;

    // 0x180fc35c3: imul rcx, r9
    rcx = v10332;

    // 0x180fc35d8: sub rcx, rdx
    rcx = v10334;

    // 0x180fc35ed: sub rcx, rsi
    rcx = v10352;

    // 0x180fc3601: add rax, rdx
    rax = v10171;

    // 0x180fc3604: add rax, rsi
    rax = v10396;

    // 0x180fc3607: add rax, rdi
    rax = v10404;

    // 0x180fc3622: pop rbp
    rbp = v2057;

    // 0x18052f707: mov rbp, rsp
    rbp = v10451;

    // 0x18052f711: mov rax, qword ptr [r12]
    rax = v9130;

    // 0x18052f71c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x18052f724: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v10313;

    // 0x18052f766: mov r10, rdx
    r10 = v10547;

    // 0x18052f7c2: add rsi, qword ptr [r12 + 0x120]
    rsi = t251;

    // 0x18052f7d1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18052f7da: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18052f7e6: mov rax, qword ptr [r12 + 0x78]
    rax = v8771;

    // 0x18052f7ef: mov rax, qword ptr [r12 + 0x80]
    rax = v8811;

    // 0x18052f7fe: mov rax, qword ptr [r12 + 0xb8]
    rax = v9286;

    // 0x18052f80a: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18052f819: mov rax, qword ptr [r12 + 0xf8]
    rax = v9515;

    // 0x18052f828: mov rax, qword ptr [r12 + 0x170]
    rax = v9927;

    // 0x18052f837: mov rax, qword ptr [r12 + 0x198]
    rax = v10146;

    // 0x18052f846: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10235;

    // 0x18052f855: mov rax, qword ptr [r12 + 0x1a8]
    rax = v10254;

    // 0x18052f872: mov r11, r9
    r11 = v10833;

    // 0x18052f875: xor r11, r10
    r11 = v10835;

    // 0x18052f87c: mov rdx, r11
    rdx = v10846;

    // 0x18052f88e: mov rdi, r11
    rdi = v10846;

    // 0x18052f8a5: mov r14, r9
    r14 = v10833;

    // 0x18052f8a8: xor r14, rbx
    r14 = v10896;

    // 0x18052f8af: mov rdx, r14
    rdx = v10907;

    // 0x18052f8b6: mov r13, r14
    r13 = v10907;

    // 0x18052f8de: mov r11, r9
    r11 = v10833;

    // 0x18052f8e1: xor r11, r10
    r11 = v10969;

    // 0x18052f8e8: mov rdx, r11
    rdx = v10980;

    // 0x18052f8ef: mov rbx, r11
    rbx = v10980;

    // 0x18052f917: mov rax, r13
    rax = v10958;

    // 0x18052f935: mov rdi, r15
    rdi = v10488;

    // 0x18052f95c: or rdx, rcx
    rdx = v11019;

    // 0x18052f974: mov r12, r9
    r12 = v10833;

    // 0x18052f977: xor r12, r15
    r12 = v11132;

    // 0x18052f97e: mov rdx, r12
    rdx = v11154;

    // 0x18052f985: mov r13, r12
    r13 = v11154;

    // 0x18052f9bc: imul rbx, rax
    rbx = v11108;

    // 0x18052f9d5: add r10, r11
    r10 = v11280;

    // 0x18052f9e2: mov r10, qword ptr [rcx + r10]
    r10 = v6326;

    // 0x18052fa0d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v10807;

    // 0x18052fa20: imul rbx, rax
    rbx = v11329;

    // 0x18052fa27: mov rcx, r9
    rcx = v10833;

    // 0x18052fa38: lea r8, [r9 + rdx]
    r8 = v11387;

    // 0x18052fa3c: mov r11, r9
    r11 = v10833;

    // 0x18052fa6b: mov rax, r10
    rax = v11298;

    // 0x18052fa6e: mov rsi, r10
    rsi = v11298;

    // 0x18052fa75: mov r8, r10
    r8 = v11298;

    // 0x18052fa7e: mov r10, r11
    r10 = v11391;

    // 0x18052fa84: mov rdi, rax
    rdi = v11472;

    // 0x18052fa8b: mov rax, r10
    rax = v11502;

    // 0x18052fabe: mov r10, r11
    r10 = v11391;

    // 0x18052fac7: sub rdi, r11
    rdi = v11510;

    // 0x18052fb16: mov r10, rdx
    r10 = v11765;

    // 0x18052fb20: mov rax, r10
    rax = v11783;

    // 0x18052fb27: mov r12, r10
    r12 = v11783;

    // 0x18052fb45: mov r14, rdx
    r14 = v11765;

    // 0x18052fb4f: mov r8, r14
    r8 = v11836;

    // 0x18052fb56: mov r10, r14
    r10 = v11836;

    // 0x18052fb7c: mov r8, rdx
    r8 = v11765;

    // 0x18052fb86: mov rax, r8
    rax = v11902;

    // 0x18052fb8d: mov r14, r8
    r14 = v11902;

    // 0x18052fbcf: mov rax, rdx
    rax = v11980;

    // 0x18052fbd6: mov r14, rdx
    r14 = v11980;

    // 0x18052fc1d: or rax, qword ptr [rbp - 0x20]
    rax = v11219;

    // 0x18052fc21: imul rax, qword ptr [rbp - 0x10]
    rax = v11445;

    // 0x18052fc29: imul rax, qword ptr [rbp - 0x18]
    rax = v12105;

    // 0x18052fc43: mov rcx, qword ptr [rcx + rbx]
    rcx = v6326;

    // 0x18052fc51: mov rax, rcx
    rax = v12147;

    // 0x18052fc54: mov r11, rcx
    r11 = v12147;

    // 0x18052fc5e: mov rsi, rax
    rsi = v12162;

    // 0x18052fc65: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10488;

    // 0x18052fc6e: mov r9, rax
    r9 = v12162;

    // 0x18052fc88: mov r8, r11
    r8 = v12153;

    // 0x18052fc8b: mov r12, r11
    r12 = v12153;

    // 0x18052fc95: mov rsi, r8
    rsi = v12226;

    // 0x18052fc9c: mov rbx, r8
    rbx = v12226;

    // 0x18052fcbe: mov rsi, r11
    rsi = v12272;

    // 0x18052fcc5: mov r10, r11
    r10 = v12272;

    // 0x18052fcd9: mov r14, rbx
    r14 = v12312;

    // 0x18052fcf0: mov r11, r12
    r11 = v12217;

    // 0x18052fcf7: mov rdi, r12
    rdi = v12217;

    // 0x18052fd01: mov rsi, rdi
    rsi = v12360;

    // 0x18052fd08: mov r8, rdi
    r8 = v12360;

    // 0x18052fd4b: mov r12, qword ptr [rbp - 0x40]
    r12 = v11348;

    // 0x18052fd4f: imul rsi, r12
    rsi = v12433;

    // 0x18052fd61: imul r12, rdi
    r12 = v12458;

    // 0x18052fd93: mov rdi, r11
    rdi = v12338;

    // 0x18052fd9d: mov rsi, rdi
    rsi = v12527;

    // 0x18052fda4: mov r11, rdi
    r11 = v12527;

    // 0x18052fdcd: mov rax, rcx
    rax = v12595;

    // 0x18052fdda: mov r14, qword ptr [rbp - 0x30]
    r14 = v11472;

    // 0x18052fdde: mov r9, r14
    r9 = v12601;

    // 0x18052fde8: mov rdx, r9
    rdx = v12612;

    // 0x18052fdef: mov rsi, r9
    rsi = v12612;

    // 0x18052fe00: mov r8, rax
    r8 = v12645;

    // 0x18052fe14: mov r11, r14
    r11 = v12601;

    // 0x18052fe1e: mov rdx, r11
    rdx = v12676;

    // 0x18052fe25: mov r10, r11
    r10 = v12676;

    // 0x18052fe4e: mov r11, r14
    r11 = v12601;

    // 0x18052fe58: mov rdx, r11
    rdx = v12749;

    // 0x18052fe5f: mov rdi, r11
    rdi = v12749;

    // 0x18052fe8e: mov rcx, r14
    rcx = v12601;

    // 0x18052fe98: mov rdx, rcx
    rdx = v12820;

    // 0x18052fe9f: mov r10, rcx
    r10 = v12820;

    // 0x18052fea2: mov r11, rcx
    r11 = v12820;

    // 0x18052fedf: sub r12, r13
    r12 = v12460;

    // 0x18052feef: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10579;

    // 0x18052fef5: mov r8, qword ptr [rbp - 0x48]
    r8 = v10488;

    // 0x18052fefc: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v12081;

    // 0x18052ff06: mov r9, rdi
    r9 = v12931;

    // 0x18052ff18: or rdx, rdi
    rdx = v12955;

    // 0x18052ff22: imul r10, rdx
    r10 = v12923;

    // 0x18052ff45: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10833;

    // 0x18052ff49: xor rsi, rax
    rsi = v13039;

    // 0x18052ff50: mov rdx, rsi
    rdx = v13050;

    // 0x18052ff57: mov r11, rsi
    r11 = v13050;

    // 0x18052ff76: mov r9, r10
    r9 = v12999;

    // 0x18052ff8a: mov rax, qword ptr [rbp - 0x58]
    rax = v10690;

    // 0x18052ff8e: mov r14, rax
    r14 = v13132;

    // 0x18052ff91: xor r14, rdi
    r14 = t252;

    // 0x18052ff94: imul r14, rdi
    r14 = t253;

    // 0x18052ff98: mov rsi, r14
    rsi = v13143;

    // 0x18052ff9b: shr rsi, 0x3c
    rsi = t254;

    // 0x18052ffa8: mov r10, r14
    r10 = v13143;

    // 0x18052ffad: shr r10, cl
    r10 = t255;

    // 0x18052ffb0: mov ecx, esi
    rcx = t256;

    // 0x18052ffb2: shr r10, cl
    r10 = t257;

    // 0x18052ffcc: mov r15, rax
    r15 = v13132;

    // 0x18052ffcf: xor r15, r11
    r15 = t258;

    // 0x18052ffd2: imul r15, r11
    r15 = t259;

    // 0x18052ffd6: mov rsi, r15
    rsi = v13215;

    // 0x18052ffd9: shr rsi, 0x3c
    rsi = t260;

    // 0x18052ffdd: mov r13, r15
    r13 = v13215;

    // 0x18052ffe2: shr r13, cl
    r13 = t261;

    // 0x18052ffe5: mov ecx, esi
    rcx = t262;

    // 0x18052ffe7: shr r13, cl
    r13 = t263;

    // 0x18052ffea: xor r10, r14
    r10 = t264;

    // 0x18052ffed: imul r10, rdi
    r10 = t265;

    // 0x18052fff1: xor r13, r15
    r13 = t266;

    // 0x18052fff4: imul r13, r11
    r13 = t267;

    // 0x18052fff8: xor r10, r13
    r10 = t268;

    // 0x180530005: mov r15, rax
    r15 = v13132;

    // 0x180530008: mov r11, rax
    r11 = v13132;

    // 0x18053000b: xor r11, rdi
    r11 = t269;

    // 0x18053000e: imul r11, rdi
    r11 = t270;

    // 0x180530012: mov rsi, r11
    rsi = v13291;

    // 0x180530015: shr rsi, 0x3c
    rsi = t271;

    // 0x180530019: mov r14, r11
    r14 = v13291;

    // 0x18053001e: shr r14, cl
    r14 = t272;

    // 0x180530021: mov ecx, esi
    rcx = t273;

    // 0x180530023: shr r14, cl
    r14 = t274;

    // 0x180530030: xor rcx, r10
    rcx = t275;

    // 0x180530033: xor r14, r11
    r14 = t276;

    // 0x180530036: imul r14, rdi
    r14 = t277;

    // 0x18053003a: xor r14, r13
    r14 = t278;

    // 0x180530047: xor rsi, r14
    rsi = t279;

    // 0x18053004a: imul rbx, qword ptr [rbp - 0x18]
    rbx = v13196;

    // 0x18053004f: mov r8, qword ptr [rbp - 0x28]
    r8 = v10547;

    // 0x18053005e: mov r14, r12
    r14 = v12913;

    // 0x180530070: or rsi, rcx
    rsi = t280;

    // 0x180530073: sete dil
    rdi = t281;

    // 0x180530081: mov rsi, r15
    rsi = v13280;

    // 0x180530084: mov r9, r15
    r9 = v13280;

    // 0x180530087: xor rsi, r11
    rsi = t282;

    // 0x18053008a: imul rsi, r11
    rsi = t283;

    // 0x18053008e: mov rax, rsi
    rax = v13427;

    // 0x180530091: shr rax, 0x3c
    rax = t284;

    // 0x180530095: mov r15, rsi
    r15 = v13427;

    // 0x18053009a: shr r15, cl
    r15 = t285;

    // 0x18053009d: mov ecx, eax
    rcx = t286;

    // 0x18053009f: shr r15, cl
    r15 = t287;

    // 0x1805300a5: xor r15, rsi
    r15 = t288;

    // 0x1805300a8: imul r15, r11
    r15 = t289;

    // 0x1805300ac: xor r15, r13
    r15 = t290;

    // 0x1805300be: sete cl
    rcx = t291;

    // 0x1805300c1: mov r11, rcx
    r11 = v13503;

    // 0x1805300ce: mov r15, r9
    r15 = v13418;

    // 0x1805300d1: xor r15, rax
    r15 = t292;

    // 0x1805300d4: imul r15, rax
    r15 = t293;

    // 0x1805300d8: mov rsi, r15
    rsi = v13518;

    // 0x1805300db: shr rsi, 0x3c
    rsi = t294;

    // 0x1805300df: mov r8, r15
    r8 = v13518;

    // 0x1805300e4: shr r8, cl
    r8 = t295;

    // 0x1805300e7: mov ecx, esi
    rcx = t296;

    // 0x1805300e9: shr r8, cl
    r8 = t297;

    // 0x1805300f3: xor r8, r15
    r8 = t298;

    // 0x1805300f6: imul r8, rax
    r8 = t299;

    // 0x1805300fa: xor r8, r13
    r8 = t300;

    // 0x180530104: add r12, r8
    r12 = t301;

    // 0x180530107: sub r12, qword ptr [rbp - 0xc8]
    r12 = t302;

    // 0x18053010e: sub r12, rbx
    r12 = t303;

    // 0x180530111: sub r12, r14
    r12 = v13606;

    // 0x18053011e: add rax, r12
    rax = t304;

    // 0x180530121: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12443;

    // 0x18053012c: add rcx, qword ptr [rbp - 0x68]
    rcx = v13634;

    // 0x180530133: add rcx, r14
    rcx = v13650;

    // 0x180530136: mov rdx, rcx
    rdx = v13658;

    // 0x18053014a: mov r8, r11
    r8 = v13554;

    // 0x180530154: add rcx, rax
    rcx = v13670;

    // 0x180530163: mov rdx, rax
    rdx = v13714;

    // 0x180530199: mov r10, r9
    r10 = v13418;

    // 0x18053019c: sub rax, r9
    rax = t305;

    // 0x18053019f: add rax, rdi
    rax = v13804;

    // 0x1805301a2: imul rax, qword ptr [rbp - 0x80]
    rax = v13812;

    // 0x1805301a7: mov r15, qword ptr [rbp - 0x78]
    r15 = v10833;

    // 0x1805301ae: mov rsi, rdx
    rsi = v13826;

    // 0x1805301b1: or rsi, rcx
    rsi = v13716;

    // 0x1805301b7: lea r9, [rdx + rsi]
    r9 = v13837;

    // 0x1805301c2: add rdx, rcx
    rdx = v13716;

    // 0x1805301db: mov rcx, r10
    rcx = v13802;

    // 0x1805301de: sub r9, r10
    r9 = t306;

    // 0x1805301e1: add r9, rsi
    r9 = v13912;

    // 0x1805301e4: sub r9, rax
    r9 = t307;

    // 0x1805301ec: add r9, rax
    r9 = v13820;

    // 0x1805301ef: add rcx, r9
    rcx = t308;

    // 0x1805301f2: mov rdx, r8
    rdx = v13682;

    // 0x1805301f5: or rdx, qword ptr [rbp - 0x20]
    rdx = v13388;

    // 0x1805301fd: mov rax, qword ptr [rbp - 0x18]
    rax = v13021;

    // 0x180530201: or rax, rdx
    rax = v13976;

    // 0x180530208: neg r9
    r9 = t309;

    // 0x18053020b: imul r9, rax
    r9 = v13996;

    // 0x18053020f: add r9, rcx
    r9 = t310;

    // 0x180530220: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10703;

    // 0x180530227: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10716;

    // 0x18053022b: sub rcx, rsi
    rcx = t311;

    // 0x18053022e: add rcx, rax
    rcx = t312;

    // 0x18053023b: add rbx, rcx
    rbx = t313;

    // 0x180530248: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10742;

    // 0x18053024c: mov rax, rdi
    rax = v14057;

    // 0x18053024f: and rax, rcx
    rax = t314;

    // 0x180530252: add rax, rax
    rax = t315;

    // 0x180530255: lea r14, [rdi + rcx]
    r14 = t316;

    // 0x180530259: mov rdx, r14
    rdx = v14076;

    // 0x18053025c: sub r14, rax
    r14 = t317;

    // 0x18053025f: mov rax, qword ptr [rbp - 0xa0]
    rax = v12645;

    // 0x180530266: or rax, qword ptr [rbp - 0x40]
    rax = v11348;

    // 0x18053026e: imul rbx, rax
    rbx = v14047;

    // 0x180530272: add rsi, rbx
    rsi = t318;

    // 0x180530279: and rdx, r11
    rdx = t319;

    // 0x18053027c: mov rax, rdi
    rax = v14057;

    // 0x18053027f: shr rax, 0x24
    rax = t320;

    // 0x180530283: mov r13, rax
    r13 = v14140;

    // 0x18053028a: shr rdi, 0x23
    rdi = t321;

    // 0x18053028e: mov r8d, edi
    r8 = t322;

    // 0x180530291: and r8d, 0xbcc9d82
    r8 = t323;

    // 0x180530298: and r14, r11
    r14 = t324;

    // 0x1805302a1: seta r10b
    r10 = t325;

    // 0x1805302a5: or r10d, r8d
    r10 = t326;

    // 0x1805302ab: adc r13d, 0
    r13 = t327;

    // 0x1805302af: sub r13d, r10d
    r13 = t328;

    // 0x1805302b2: add r13d, 0xde64ec1
    r13 = t329;

    // 0x1805302b9: shl r13, 0x24
    r13 = t330;

    // 0x1805302bd: sub r14, rsi
    r14 = t331;

    // 0x1805302ca: mov rax, r15
    rax = v13824;

    // 0x1805302cd: mov r10, r15
    r10 = v13824;

    // 0x1805302d0: xor r10, rsi
    r10 = v14260;

    // 0x1805302d7: mov rdx, r10
    rdx = v14273;

    // 0x1805302de: mov r12, r10
    r12 = v14273;

    // 0x1805302e1: mov r8b, byte ptr [rbp - 1]
    r8 = t332;

    // 0x1805302e5: mov ecx, r8d
    rcx = t333;

    // 0x1805302f0: add r14, r13
    r14 = t334;

    // 0x1805302fd: mov rdx, rax
    rdx = v14262;

    // 0x180530300: xor rdx, r15
    rdx = v14317;

    // 0x180530307: mov rax, rdx
    rax = v14328;

    // 0x18053030e: mov r13, rdx
    r13 = v14328;

    // 0x180530311: mov ecx, r8d
    rcx = t335;

    // 0x180530347: imul r14, qword ptr [rbp - 0x98]
    r14 = v14309;

    // 0x18053034f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10486;

    // 0x180530356: mov rax, r8
    rax = v14414;

    // 0x180530359: mov r10, r11
    r10 = v13793;

    // 0x180530374: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9191;

    // 0x18053037b: mov rax, qword ptr [rbp - 0x28]
    rax = v13695;

    // 0x18053038a: mov rax, qword ptr [rbp - 0x38]
    rax = v14112;

    // 0x18053038e: sub rcx, rax
    rcx = t336;

    // 0x180530391: add rcx, rdx
    rcx = t337;

    // 0x180530394: add rax, r14
    rax = t338;

    // 0x180530397: sub rcx, r14
    rcx = t339;

    // 0x18053039a: add r14, rbx
    r14 = t340;

    // 0x18053039d: imul rcx, qword ptr [rbp - 0x18]
    rcx = v14525;

    // 0x1805303a2: add rax, rcx
    rax = t341;

    // 0x1805303a5: add r14, rcx
    r14 = t342;

    // 0x1805303a8: neg r14
    r14 = t343;

    // 0x1805303b0: add r14, rax
    r14 = v14545;

    // 0x1805303c1: mov r11, qword ptr [rbp - 0x100]
    r11 = v10729;

    // 0x1805303c8: imul rax, r11
    rax = t344;

    // 0x1805303da: mov r9, r11
    r9 = v14594;

    // 0x1805303dd: imul r9, rcx
    r9 = t345;

    // 0x1805303e1: mov rax, qword ptr [rbp - 0x10]
    rax = v12217;

    // 0x1805303e5: lea rdx, [rax + r9]
    rdx = t346;

    // 0x1805303e9: imul rdx, qword ptr [rbp - 0x58]
    rdx = v14621;

    // 0x1805303ee: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11638;

    // 0x1805303fc: mov rax, qword ptr [rbp - 0xe8]
    rax = v11657;

    // 0x180530406: mov r8, rsi
    r8 = v14637;

    // 0x180530409: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v11707;

    // 0x18053043d: mov rax, qword ptr [rbp - 0x60]
    rax = v10742;

    // 0x180530441: lea r8, [r12 + rax]
    r8 = t347;

    // 0x180530445: and rax, r12
    rax = t348;

    // 0x180530448: add rax, rax
    rax = t349;

    // 0x18053044b: mov r10, rax
    r10 = v14728;

    // 0x18053044e: mov rax, r8
    rax = v14719;

    // 0x180530451: sub r8, r10
    r8 = t350;

    // 0x180530454: mov r15, r12
    r15 = v14709;

    // 0x180530457: mov r14, r12
    r14 = v14709;

    // 0x18053045e: and r12d, edi
    r12 = t351;

    // 0x180530461: sub r9, rdx
    r9 = t352;

    // 0x180530464: add rbx, r9
    rbx = t353;

    // 0x180530467: imul rbx, qword ptr [rbp - 0x80]
    rbx = v14775;

    // 0x18053046c: mov r10, rsi
    r10 = v14690;

    // 0x18053046f: add r10, r9
    r10 = t354;

    // 0x180530472: sub r10, rbx
    r10 = t355;

    // 0x180530487: and rax, rsi
    rax = t356;

    // 0x180530491: adc r14d, dword ptr [rbp - 0x68]
    r14 = t357;

    // 0x180530495: and r8, rsi
    r8 = t358;

    // 0x18053049b: sbb r14d, r12d
    r14 = t359;

    // 0x18053049e: shl r14, 0x24
    r14 = t360;

    // 0x1805304a2: add r14, r8
    r14 = t361;

    // 0x1805304a8: imul rcx, r11
    rcx = t362;

    // 0x1805304ac: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10807;

    // 0x1805304b3: sub r11, rsi
    r11 = t363;

    // 0x1805304c0: mov r13, qword ptr [rbp - 0x108]
    r13 = v10820;

    // 0x1805304d6: imul r11, r13
    r11 = v14901;

    // 0x1805304da: add r11, rsi
    r11 = t364;

    // 0x1805304e7: imul rsi, r11
    rsi = t365;

    // 0x1805304eb: sub r9, rbx
    r9 = t366;

    // 0x1805304ee: add r14, r9
    r14 = t367;

    // 0x1805304f1: add rsi, r9
    rsi = t368;

    // 0x1805304f4: sub rcx, rdx
    rcx = t369;

    // 0x1805304f7: sub rcx, rbx
    rcx = t370;

    // 0x1805304fa: add rdx, qword ptr [rbp - 0x38]
    rdx = t371;

    // 0x1805304fe: add rdx, rbx
    rdx = t372;

    // 0x180530501: sub r14, r10
    r14 = v14972;

    // 0x180530504: sub rsi, r10
    rsi = v14980;

    // 0x180530507: sub rcx, r10
    rcx = v14996;

    // 0x18053050a: add rdx, r10
    rdx = v15012;

    // 0x18053050d: mov r12, qword ptr [rbp - 0x18]
    r12 = v13021;

    // 0x180530511: imul r14, r12
    r14 = v15020;

    // 0x180530515: sub rsi, r14
    rsi = t373;

    // 0x180530518: sub rcx, r14
    rcx = t374;

    // 0x18053051b: add rdx, r14
    rdx = t375;

    // 0x18053051e: mov r10, qword ptr [rbp - 0x20]
    r10 = v13388;

    // 0x180530526: sub rcx, rsi
    rcx = v15066;

    // 0x180530529: add rdx, rsi
    rdx = v15074;

    // 0x18053052c: mov r11, qword ptr [rbp - 0x90]
    r11 = v13554;

    // 0x180530537: add rdx, rcx
    rdx = v15096;

    // 0x18053053a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9191;

    // 0x180530548: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10488;

    // 0x180530554: mov rax, qword ptr [rbp - 0x10]
    rax = v12217;

    // 0x18053055b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10755;

    // 0x180530562: sub rax, rsi
    rax = t376;

    // 0x180530565: imul rax, qword ptr [rbp - 0x80]
    rax = v15161;

    // 0x18053056a: add rsi, rax
    rsi = t377;

    // 0x18053056d: mov r9, rax
    r9 = v15169;

    // 0x180530570: mov r8, qword ptr [rbp - 0x78]
    r8 = v10833;

    // 0x180530574: mov rax, r8
    rax = v15183;

    // 0x18053057a: sub rax, rsi
    rax = t378;

    // 0x180530582: sub r8, rsi
    r8 = t378;

    // 0x180530585: add rsi, rax
    rsi = v15173;

    // 0x180530588: sub r8, rax
    r8 = v15206;

    // 0x18053058b: add rax, r9
    rax = v15181;

    // 0x18053058e: imul r8, r12
    r8 = v15222;

    // 0x180530592: add rsi, r8
    rsi = t379;

    // 0x180530595: add rax, r8
    rax = t380;

    // 0x180530598: neg rax
    rax = t381;

    // 0x1805305a0: add rax, rsi
    rax = v15242;

    // 0x1805305aa: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11348;

    // 0x1805305ae: mov rax, rbx
    rax = v15289;

    // 0x1805305b1: or rax, r10
    rax = v15291;

    // 0x1805305b4: mov r15, qword ptr [rbp - 0x98]
    r15 = v12981;

    // 0x1805305be: or rax, r11
    rax = v15302;

    // 0x1805305c1: or rax, r12
    rax = v15309;

    // 0x1805305c4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v12645;

    // 0x1805305cb: or rax, r14
    rax = v15316;

    // 0x1805305d8: imul rcx, rax
    rcx = v15332;

    // 0x1805305e9: imul rax, qword ptr [rbp - 0x118]
    rax = v10768;

    // 0x1805305f8: mov rax, rdx
    rax = v15131;

    // 0x180530602: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12081;

    // 0x180530615: or rax, qword ptr [rbp - 0x70]
    rax = v13978;

    // 0x180530619: imul rax, qword ptr [rbp - 0x130]
    rax = v10671;

    // 0x180530621: add rax, qword ptr [rbp - 0x120]
    rax = t382;

    // 0x180530639: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10781;

    // 0x18053064e: mov rax, rcx
    rax = v15435;

    // 0x18053065c: mov r10, qword ptr [rbp - 0x138]
    r10 = v10794;

    // 0x180530666: mov r9, rbx
    r9 = v15289;

    // 0x180530669: imul r9, rcx
    r9 = v15462;

    // 0x18053066d: add r9, rax
    r9 = v15472;

    // 0x180530678: imul rcx, r13
    rcx = v15462;

    // 0x18053068d: add r8, rax
    r8 = v15445;

    // 0x180530690: add rdx, r9
    rdx = v15492;

    // 0x180530693: sub rsi, r9
    rsi = v15456;

    // 0x180530696: sub r8, r9
    r8 = v15514;

    // 0x1805306ab: imul r11, rbx
    r11 = v15550;

    // 0x1805306b9: imul rbx, rax
    rbx = v15562;

    // 0x1805306ce: sub rbx, rax
    rbx = v15564;

    // 0x1805306de: imul rcx, r15
    rcx = v15592;

    // 0x1805306e9: add rdx, r15
    rdx = v15611;

    // 0x1805306ec: sub r8, r15
    r8 = v15538;

    // 0x1805306ef: sub rsi, r15
    rsi = v15530;

    // 0x1805306f2: mov r15, qword ptr [rbp - 0x20]
    r15 = v13388;

    // 0x1805306fa: add rdx, r8
    rdx = v15641;

    // 0x1805306fd: sub rsi, r8
    rsi = v15631;

    // 0x180530700: mov r13, qword ptr [rbp - 0x90]
    r13 = v13554;

    // 0x18053070b: add rsi, rdx
    rsi = v15645;

    // 0x18053071f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v10473;

    // 0x180530737: sub rsi, rdx
    rsi = v15702;

    // 0x18053073e: mov r14, r15
    r14 = v15639;

    // 0x180530741: mov r8, r10
    r8 = v15460;

    // 0x180530747: sub r8, rdx
    r8 = v15720;

    // 0x18053074a: sub r8, rsi
    r8 = v15728;

    // 0x18053074d: mov r10, r8
    r10 = v15736;

    // 0x18053075d: add rdx, r9
    rdx = v15688;

    // 0x180530760: add rdx, rsi
    rdx = v15756;

    // 0x180530774: add rsi, r8
    rsi = v15774;

    // 0x18053079d: add rsi, rdx
    rsi = v15819;

    // 0x1805307a7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14913;

    // 0x1805307b9: add rdx, rsi
    rdx = v15846;

    // 0x1805307c3: mov r15, rdi
    r15 = v15118;

    // 0x1805307c6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12464;

    // 0x1805307cd: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v13572;

    // 0x1805307d4: sub rdi, rsi
    rdi = t383;

    // 0x1805307e1: add rdx, rdi
    rdx = t384;

    // 0x1805307e7: mov rdi, rsi
    rdi = v15891;

    // 0x1805307fb: add rsi, rdx
    rsi = v15903;

    // 0x180530805: mov rsi, rbx
    rsi = v15582;

    // 0x180530818: imul rdx, r12
    rdx = v15946;

    // 0x18053081f: mov rdi, r14
    rdi = v15716;

    // 0x180530826: sub rsi, rdi
    rsi = v15958;

    // 0x180530829: mov r8, rdi
    r8 = v15968;

    // 0x18053082c: mov rdi, rsi
    rdi = v15972;

    // 0x180530840: mov rdi, r11
    rdi = v15558;

    // 0x18053084a: add rdi, rax
    rdi = v16000;

    // 0x180530853: add rdi, r8
    rdi = v16024;

    // 0x180530856: add rdi, rsi
    rdi = v16032;

    // 0x18053086a: mov r12, r15
    r12 = v15867;

    // 0x180530874: pop rbp
    rbp = v10446;

    // 0x1803bda17: mov rsp, r12
    rsp = v16066;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9143;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14008;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14573;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15110;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9178;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9286;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15270;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9451;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15348;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15414;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9623;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15667;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9962;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18005a7fb: mov rsi, rcx
    rsi = v16108;

    // 0x18005a812: mov r8, rdx
    r8 = v16110;

    // 0x18005a815: imul r8, rax
    r8 = t385;

    // 0x18005a819: mov r15, r8
    r15 = v16272;

    // 0x18005a81c: shr r15, 0x20
    r15 = t386;

    // 0x18005a820: mov rcx, r8
    rcx = v16272;

    // 0x18005a823: shr rcx, 0x3c
    rcx = t387;

    // 0x18005a827: shr r15, cl
    r15 = t388;

    // 0x18005a82a: xor r15, r8
    r15 = t389;

    // 0x18005a82d: imul r15, rax
    r15 = t390;

    // 0x18005a831: xor r15, rdx
    r15 = t391;

    // 0x18005a84f: imul rax, r15
    rax = t392;

    // 0x18005a85d: xor rdi, rdx
    rdi = t393;

    // 0x18005a860: xor rdi, rax
    rdi = t394;

    // 0x18005a86d: imul rax, r15
    rax = t395;

    // 0x18005a87b: xor rbx, rax
    rbx = t396;

    // 0x18005a8bb: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18005a8c2: shr r9, 9
    r9 = 0x0;

    // 0x18005a8c6: imul r15, r14
    r15 = t397;

    // 0x18005a8d1: sub rax, r15
    rax = t398;

    // 0x18005a8d4: mov rcx, rdi
    rcx = v16351;

    // 0x18005a8d7: mov rdx, rbx
    rdx = v16366;

    // 0x18005a8de: pop rbx
    rbx = v16128;

    // 0x18005a8df: pop rdi
    rdi = v16094;

    // 0x18005a8e0: pop rsi
    rsi = v16136;

    // 0x18005a8e1: pop r12
    r12 = v16130;

    // 0x18005a8e3: pop r13
    r13 = v16140;

    // 0x18005a8e5: pop r14
    r14 = v16120;

    // 0x18005a8e7: pop r15
    r15 = v16116;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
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
    *(uint8_t*)0x7fff001fee7f = t406;
    *(uint8_t*)0x7fff001fee7e = t407;
    *(uint8_t*)0x7fff001fee7d = t408;
    *(uint8_t*)0x7fff001fee7c = t409;
    *(uint8_t*)0x7fff001fee7b = t410;
    *(uint8_t*)0x7fff001fee7a = t411;
    *(uint8_t*)0x7fff001fee79 = t412;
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
    *(uint8_t*)0x7fff001fee27 = t413;
    *(uint8_t*)0x7fff001fee26 = t414;
    *(uint8_t*)0x7fff001fee25 = t415;
    *(uint8_t*)0x7fff001fee24 = t416;
    *(uint8_t*)0x7fff001fee23 = t417;
    *(uint8_t*)0x7fff001fee22 = t418;
    *(uint8_t*)0x7fff001fee21 = t419;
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
    *(uint8_t*)0x7fff001feebf = t420;
    *(uint8_t*)0x7fff001feebe = t421;
    *(uint8_t*)0x7fff001feebd = t422;
    *(uint8_t*)0x7fff001feebc = t423;
    *(uint8_t*)0x7fff001feebb = t424;
    *(uint8_t*)0x7fff001feeba = t425;
    *(uint8_t*)0x7fff001feeb9 = t426;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t427;
    *(uint8_t*)0x7fff001feec6 = t428;
    *(uint8_t*)0x7fff001feec5 = t429;
    *(uint8_t*)0x7fff001feec4 = t430;
    *(uint8_t*)0x7fff001feec3 = t431;
    *(uint8_t*)0x7fff001feec2 = t432;
    *(uint8_t*)0x7fff001feec1 = t433;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t434;
    *(uint8_t*)0x7fff001feee6 = t435;
    *(uint8_t*)0x7fff001feee5 = t436;
    *(uint8_t*)0x7fff001feee4 = t437;
    *(uint8_t*)0x7fff001feee3 = t438;
    *(uint8_t*)0x7fff001feee2 = t439;
    *(uint8_t*)0x7fff001feee1 = t440;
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
    *(uint8_t*)0x7fff001feeff = t441;
    *(uint8_t*)0x7fff001feefe = t442;
    *(uint8_t*)0x7fff001feefd = t443;
    *(uint8_t*)0x7fff001feefc = t444;
    *(uint8_t*)0x7fff001feefb = t445;
    *(uint8_t*)0x7fff001feefa = t446;
    *(uint8_t*)0x7fff001feef9 = t447;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t448;
    *(uint8_t*)0x7fff001fef0e = t449;
    *(uint8_t*)0x7fff001fef0d = t450;
    *(uint8_t*)0x7fff001fef0c = t451;
    *(uint8_t*)0x7fff001fef0b = t452;
    *(uint8_t*)0x7fff001fef0a = t453;
    *(uint8_t*)0x7fff001fef09 = t454;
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
    *(uint8_t*)0x7fff001fef37 = t455;
    *(uint8_t*)0x7fff001fef36 = t456;
    *(uint8_t*)0x7fff001fef35 = t457;
    *(uint8_t*)0x7fff001fef34 = t458;
    *(uint8_t*)0x7fff001fef33 = t459;
    *(uint8_t*)0x7fff001fef32 = t460;
    *(uint8_t*)0x7fff001fef31 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef7f = t469;
    *(uint8_t*)0x7fff001fef7e = t470;
    *(uint8_t*)0x7fff001fef7d = t471;
    *(uint8_t*)0x7fff001fef7c = t472;
    *(uint8_t*)0x7fff001fef7b = t473;
    *(uint8_t*)0x7fff001fef7a = t474;
    *(uint8_t*)0x7fff001fef79 = t475;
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
    *(uint8_t*)0x7fff001fefbf = t476;
    *(uint8_t*)0x7fff001fefbe = t477;
    *(uint8_t*)0x7fff001fefbd = t478;
    *(uint8_t*)0x7fff001fefbc = t479;
    *(uint8_t*)0x7fff001fefbb = t480;
    *(uint8_t*)0x7fff001fefba = t481;
    *(uint8_t*)0x7fff001fefb9 = t482;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039cbd0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815f6321: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815f6332: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180fc1d1f: push rbp
    *(uint8_t*)0x7fff001fee37 = t476;
    *(uint8_t*)0x7fff001fee36 = t477;
    *(uint8_t*)0x7fff001fee35 = t478;
    *(uint8_t*)0x7fff001fee34 = t479;
    *(uint8_t*)0x7fff001fee33 = t480;
    *(uint8_t*)0x7fff001fee32 = t481;
    *(uint8_t*)0x7fff001fee31 = t482;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fc1d3e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe61abc38df21579e;

    // 0x180fc1d44: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2811;

    // 0x180fc1d50: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2824;

    // 0x180fc1df0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc1df7: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3010;

    // 0x180fc1e0e: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2921;

    // 0x180fc1e3f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2991;

    // 0x180fc1e4d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc1e9a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc1ea1: mov dword ptr [rbp - 0xbc], esi
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x180fc1ed1: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x180fc1ee7: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3277;

    // 0x180fc1ef6: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t483;
    *(uint8_t*)0x7fff001fecee = t484;
    *(uint8_t*)0x7fff001feced = t485;
    *(uint8_t*)0x7fff001fecec = t486;
    *(uint8_t*)0x7fff001feceb = t487;
    *(uint8_t*)0x7fff001fecea = t488;
    *(uint8_t*)0x7fff001fece9 = t489;
    *(uint64_t*)0x7fff001fece8 = v2902;

    // 0x180fc1f13: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t490;
    *(uint8_t*)0x7fff001fedd6 = t491;
    *(uint8_t*)0x7fff001fedd5 = t492;
    *(uint8_t*)0x7fff001fedd4 = t493;
    *(uint8_t*)0x7fff001fedd3 = t494;
    *(uint8_t*)0x7fff001fedd2 = t495;
    *(uint8_t*)0x7fff001fedd1 = t496;
    *(uint64_t*)0x7fff001fedd0 = v3340;

    // 0x180fc1f1a: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t497;
    *(uint8_t*)0x7fff001fecde = t498;
    *(uint8_t*)0x7fff001fecdd = t499;
    *(uint8_t*)0x7fff001fecdc = t500;
    *(uint8_t*)0x7fff001fecdb = t501;
    *(uint8_t*)0x7fff001fecda = t502;
    *(uint8_t*)0x7fff001fecd9 = t503;
    *(uint64_t*)0x7fff001fecd8 = v3353;

    // 0x180fc1f37: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t504;
    *(uint8_t*)0x7fff001fed8e = t505;
    *(uint8_t*)0x7fff001fed8d = t506;
    *(uint8_t*)0x7fff001fed8c = t507;
    *(uint8_t*)0x7fff001fed8b = t508;
    *(uint8_t*)0x7fff001fed8a = t509;
    *(uint8_t*)0x7fff001fed89 = t510;
    *(uint64_t*)0x7fff001fed88 = v3377;

    // 0x180fc1f8f: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3469;

    // 0x180fc1f9b: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3482;

    // 0x180fc1fa7: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v3495;

    // 0x180fc1fb3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t518;
    *(uint8_t*)0x7fff001fed4e = t519;
    *(uint8_t*)0x7fff001fed4d = t520;
    *(uint8_t*)0x7fff001fed4c = t521;
    *(uint8_t*)0x7fff001fed4b = t522;
    *(uint8_t*)0x7fff001fed4a = t523;
    *(uint8_t*)0x7fff001fed49 = t524;
    *(uint64_t*)0x7fff001fed48 = v3508;

    // 0x180fc1fc2: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3521;

    // 0x180fc1fce: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v3534;

    // 0x180fc1fdd: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t525;
    *(uint8_t*)0x7fff001fecb6 = t526;
    *(uint8_t*)0x7fff001fecb5 = t527;
    *(uint8_t*)0x7fff001fecb4 = t528;
    *(uint8_t*)0x7fff001fecb3 = t529;
    *(uint8_t*)0x7fff001fecb2 = t530;
    *(uint8_t*)0x7fff001fecb1 = t531;
    *(uint64_t*)0x7fff001fecb0 = v3547;

    // 0x180fc1fec: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t532;
    *(uint8_t*)0x7fff001fecae = t533;
    *(uint8_t*)0x7fff001fecad = t534;
    *(uint8_t*)0x7fff001fecac = t535;
    *(uint8_t*)0x7fff001fecab = t536;
    *(uint8_t*)0x7fff001fecaa = t537;
    *(uint8_t*)0x7fff001feca9 = t538;
    *(uint64_t*)0x7fff001feca8 = v3560;

    // 0x180fc1ffb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3573;

    // 0x180fc200a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3586;

    // 0x180fc2019: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t539;
    *(uint8_t*)0x7fff001fec96 = t540;
    *(uint8_t*)0x7fff001fec95 = t541;
    *(uint8_t*)0x7fff001fec94 = t542;
    *(uint8_t*)0x7fff001fec93 = t543;
    *(uint8_t*)0x7fff001fec92 = t544;
    *(uint8_t*)0x7fff001fec91 = t545;
    *(uint64_t*)0x7fff001fec90 = v3599;

    // 0x180fc2074: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t546;
    *(uint8_t*)0x7fff001fed3e = t547;
    *(uint8_t*)0x7fff001fed3d = t548;
    *(uint8_t*)0x7fff001fed3c = t549;
    *(uint8_t*)0x7fff001fed3b = t550;
    *(uint8_t*)0x7fff001fed3a = t551;
    *(uint8_t*)0x7fff001fed39 = t552;
    *(uint64_t*)0x7fff001fed38 = v3686;

    // 0x180fc2089: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t553;
    *(uint8_t*)0x7fff001fecce = t554;
    *(uint8_t*)0x7fff001feccd = t555;
    *(uint8_t*)0x7fff001feccc = t556;
    *(uint8_t*)0x7fff001feccb = t557;
    *(uint8_t*)0x7fff001fecca = t558;
    *(uint8_t*)0x7fff001fecc9 = t559;
    *(uint64_t*)0x7fff001fecc8 = v3706;

    // 0x180fc2093: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t560;
    *(uint8_t*)0x7fff001fecd6 = t561;
    *(uint8_t*)0x7fff001fecd5 = t562;
    *(uint8_t*)0x7fff001fecd4 = t563;
    *(uint8_t*)0x7fff001fecd3 = t564;
    *(uint8_t*)0x7fff001fecd2 = t565;
    *(uint8_t*)0x7fff001fecd1 = t566;
    *(uint64_t*)0x7fff001fecd0 = v3721;

    // 0x180fc20a1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3740;

    // 0x180fc20ab: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3614;

    // 0x180fc20e0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf7e030b81866bed5;

    // 0x180fc20e8: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180fc20fb: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3780;

    // 0x180fc212c: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3682;

    // 0x180fc213c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x17b9d137d36f860;

    // 0x180fc2145: mov dword ptr [rbp - 0xb4], ecx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180fc218d: cmp r11, rax
    *(bytes<0>*)<sym> = 0x257db526a362b0c7;

    // 0x180fc2198: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4036;

    // 0x180fc21a1: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4049;

    // 0x180fc21d9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4108;

    // 0x180fc2205: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4095;

    // 0x180fc2219: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc2223: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc2236: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x180fc2255: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc226c: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc2276: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc231f: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4447;

    // 0x180fc235c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4553;

    // 0x180fc23b3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fc23c1: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4758;

    // 0x180fc242f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t567;
    *(uint8_t*)0x7fff001fec86 = t568;
    *(uint8_t*)0x7fff001fec85 = t569;
    *(uint8_t*)0x7fff001fec84 = t570;
    *(uint8_t*)0x7fff001fec83 = t571;
    *(uint8_t*)0x7fff001fec82 = t572;
    *(uint8_t*)0x7fff001fec81 = t573;
    *(uint64_t*)0x7fff001fec80 = v4874;

    // 0x180fc248f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t574;
    *(uint8_t*)0x7fff001fec86 = t575;
    *(uint8_t*)0x7fff001fec85 = t576;
    *(uint8_t*)0x7fff001fec84 = t577;
    *(uint8_t*)0x7fff001fec83 = t578;
    *(uint8_t*)0x7fff001fec82 = t579;
    *(uint8_t*)0x7fff001fec81 = t580;
    *(uint64_t*)0x7fff001fec80 = v4982;

    // 0x180fc24ef: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t581;
    *(uint8_t*)0x7fff001fec86 = t582;
    *(uint8_t*)0x7fff001fec85 = t583;
    *(uint8_t*)0x7fff001fec84 = t584;
    *(uint8_t*)0x7fff001fec83 = t585;
    *(uint8_t*)0x7fff001fec82 = t586;
    *(uint8_t*)0x7fff001fec81 = t587;
    *(uint64_t*)0x7fff001fec80 = v5090;

    // 0x180fc254f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t588;
    *(uint8_t*)0x7fff001fec86 = t589;
    *(uint8_t*)0x7fff001fec85 = t590;
    *(uint8_t*)0x7fff001fec84 = t591;
    *(uint8_t*)0x7fff001fec83 = t592;
    *(uint8_t*)0x7fff001fec82 = t593;
    *(uint8_t*)0x7fff001fec81 = t594;
    *(uint64_t*)0x7fff001fec80 = v5198;

    // 0x180fc25af: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t595;
    *(uint8_t*)0x7fff001fec86 = t596;
    *(uint8_t*)0x7fff001fec85 = t597;
    *(uint8_t*)0x7fff001fec84 = t598;
    *(uint8_t*)0x7fff001fec83 = t599;
    *(uint8_t*)0x7fff001fec82 = t600;
    *(uint8_t*)0x7fff001fec81 = t601;
    *(uint64_t*)0x7fff001fec80 = v5306;

    // 0x180fc260f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t602;
    *(uint8_t*)0x7fff001fec86 = t603;
    *(uint8_t*)0x7fff001fec85 = t604;
    *(uint8_t*)0x7fff001fec84 = t605;
    *(uint8_t*)0x7fff001fec83 = t606;
    *(uint8_t*)0x7fff001fec82 = t607;
    *(uint8_t*)0x7fff001fec81 = t608;
    *(uint64_t*)0x7fff001fec80 = v5414;

    // 0x180fc2672: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t609;
    *(uint8_t*)0x7fff001fec86 = t610;
    *(uint8_t*)0x7fff001fec85 = t611;
    *(uint8_t*)0x7fff001fec84 = t612;
    *(uint8_t*)0x7fff001fec83 = t613;
    *(uint8_t*)0x7fff001fec82 = t614;
    *(uint8_t*)0x7fff001fec81 = t615;
    *(uint64_t*)0x7fff001fec80 = v5524;

    // 0x180fc26d5: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t616;
    *(uint8_t*)0x7fff001fec86 = t617;
    *(uint8_t*)0x7fff001fec85 = t618;
    *(uint8_t*)0x7fff001fec84 = t619;
    *(uint8_t*)0x7fff001fec83 = t620;
    *(uint8_t*)0x7fff001fec82 = t621;
    *(uint8_t*)0x7fff001fec81 = t622;
    *(uint64_t*)0x7fff001fec80 = v5634;

    // 0x180fc2763: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v5807;

    // 0x180fc2781: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5837;

    // 0x180fc27a7: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v4791;

    // 0x180fc27c7: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v5932;

    // 0x180fc2835: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v6066;

    // 0x180fc2903: xor qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t623;
    *(uint8_t*)0x7fff001fedfe = t624;
    *(uint8_t*)0x7fff001fedfd = t625;
    *(uint8_t*)0x7fff001fedfc = t626;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = t44;

    // 0x180fc290d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x1;
    *(uint8_t*)0x7fff001fecf6 = 0xc7;
    *(uint8_t*)0x7fff001fecf5 = 0xf5;
    *(uint8_t*)0x7fff001fecf4 = 0x70;
    *(uint8_t*)0x7fff001fecf3 = 0x84;
    *(uint8_t*)0x7fff001fecf2 = 0x1c;
    *(uint8_t*)0x7fff001fecf1 = 0x4c;
    *(uint64_t*)0x7fff001fecf0 = v6326;

    // 0x180fc295b: mov qword ptr [rax + r8], r11
    *(uint8_t*)0x7fff001fec87 = t630;
    *(uint8_t*)0x7fff001fec86 = t631;
    *(uint8_t*)0x7fff001fec85 = t632;
    *(uint8_t*)0x7fff001fec84 = t633;
    *(uint8_t*)0x7fff001fec83 = t634;
    *(uint8_t*)0x7fff001fec82 = t635;
    *(uint8_t*)0x7fff001fec81 = t636;
    *(uint64_t*)0x7fff001fec80 = v6301;

    // 0x180fc2973: cmp r12, rax
    *(bytes<0>*)<sym> = 0xee57e7e309a50421;

    // 0x180fc2984: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6457;

    // 0x180fc29c6: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6534;

    // 0x180fc2a1c: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6633;

    // 0x180fc2a2b: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v6651;

    // 0x180fc2a3c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6666;

    // 0x180fc2a83: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v6699;

    // 0x180fc2aa2: mov qword ptr [rbp - 0x138], rbx
    *(uint64_t*)0x7fff001fecf8 = v6789;

    // 0x180fc2ad1: mov ecx, esi
    *(bytes<0>*)<sym> = t637;

    // 0x180fc2b00: mov ecx, esi
    *(bytes<0>*)<sym> = t638;

    // 0x180fc2b1c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6934;

    // 0x180fc2b24: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6947;

    // 0x180fc2b2e: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6964;

    // 0x180fc2b50: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7018;

    // 0x180fc2b64: cmp r9, rax
    *(bytes<0>*)<sym> = t639;

    // 0x180fc2b6b: mov dword ptr [rbp - 0xb0], r10d
    *(uint32_t*)0x7fff001fed80 = t640;

    // 0x180fc2b96: mov ecx, esi
    *(bytes<0>*)<sym> = t641;

    // 0x180fc2bad: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0x7fff001fec87 = t642;
    *(uint8_t*)0x7fff001fec86 = t643;
    *(uint8_t*)0x7fff001fec85 = t644;
    *(uint8_t*)0x7fff001fec84 = t645;
    *(uint8_t*)0x7fff001fec83 = t646;
    *(uint8_t*)0x7fff001fec82 = t647;
    *(uint8_t*)0x7fff001fec81 = t648;
    *(uint64_t*)0x7fff001fec80 = v7113;

    // 0x180fc2bc7: cmp r9, rax
    *(bytes<0>*)<sym> = t649;

    // 0x180fc2bd0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7163;

    // 0x180fc2bfb: mov ecx, esi
    *(bytes<0>*)<sym> = t650;

    // 0x180fc2c07: mov eax, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x180fc2c1f: cmp r8, rcx
    *(bytes<0>*)<sym> = t651;

    // 0x180fc2c26: mov r10d, esi
    *(bytes<0>*)<sym> = t652;

    // 0x180fc2c29: mov dword ptr [rbp - 0xac], esi
    *(uint8_t*)0x7fff001fed84 = t653;
    *(uint32_t*)0x7fff001fed84 = t652;

    // 0x180fc2c53: mov ecx, esi
    *(bytes<0>*)<sym> = t654;

    // 0x180fc2ca4: mov esi, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x180fc2ca7: and esi, ecx
    *(bytes<0>*)<sym> = t656;

    // 0x180fc2ca9: lea edi, [r8 + 0x3fff9]
    *(bytes<0>*)<sym> = t657;

    // 0x180fc2cb0: and edi, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x180fc2cb8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7439;

    // 0x180fc2cc0: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v7457;

    // 0x180fc2cc7: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t659;
    *(uint8_t*)0x7fff001fed1e = t660;
    *(uint8_t*)0x7fff001fed1d = t661;
    *(uint8_t*)0x7fff001fed1c = t662;
    *(uint8_t*)0x7fff001fed1b = t663;
    *(uint8_t*)0x7fff001fed1a = t664;
    *(uint8_t*)0x7fff001fed19 = t665;
    *(uint64_t*)0x7fff001fed18 = v7400;

    // 0x180fc2cd5: cmp edi, esi
    *(bytes<0>*)<sym> = t666;

    // 0x180fc2cf4: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fec87 = t667;
    *(uint8_t*)0x7fff001fec86 = t668;
    *(uint8_t*)0x7fff001fec85 = t669;
    *(uint8_t*)0x7fff001fec84 = t670;
    *(uint8_t*)0x7fff001fec83 = t671;
    *(uint8_t*)0x7fff001fec82 = t672;
    *(uint8_t*)0x7fff001fec81 = t673;
    *(uint64_t*)0x7fff001fec80 = v7510;

    // 0x180fc2cf8: dec r14d
    *(bytes<0>*)<sym> = t674;

    // 0x180fc2cfb: shr r14d, 0xd
    *(bytes<0>*)<sym> = t675;

    // 0x180fc2cff: and r14d, 1
    *(bytes<0>*)<sym> = t676;

    // 0x180fc2d07: mov r10d, edx
    *(bytes<0>*)<sym> = t677;

    // 0x180fc2d32: mov ecx, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x180fc2d38: mov ecx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x180fc2d61: mov ecx, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x180fc2d67: mov ecx, r12d
    *(bytes<0>*)<sym> = t680;

    // 0x180fc2d92: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t681;
    *(uint8_t*)0x7fff001fee1e = t682;
    *(uint8_t*)0x7fff001fee1d = t683;
    *(uint8_t*)0x7fff001fee1c = t684;
    *(uint8_t*)0x7fff001fee1b = t685;
    *(uint8_t*)0x7fff001fee1a = t686;
    *(uint8_t*)0x7fff001fee19 = t687;
    *(uint64_t*)0x7fff001fee18 = v7632;

    // 0x180fc2daa: mov ecx, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x180fc2db0: mov ecx, esi
    *(bytes<0>*)<sym> = t688;

    // 0x180fc2df7: mov ecx, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x180fc2dfd: mov ecx, esi
    *(bytes<0>*)<sym> = t689;

    // 0x180fc2e25: mov esi, edx
    *(bytes<0>*)<sym> = t677;

    // 0x180fc2e77: movzx ecx, sil
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x180fc2e81: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8014;

    // 0x180fc2e8c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8036;

    // 0x180fc2ed8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8099;

    // 0x180fc2ef2: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8138;

    // 0x180fc2efd: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t692;
    *(uint8_t*)0x7fff001fee06 = t693;
    *(uint8_t*)0x7fff001fee05 = t694;
    *(uint8_t*)0x7fff001fee04 = t695;
    *(uint8_t*)0x7fff001fee03 = t696;
    *(uint8_t*)0x7fff001fee02 = t697;
    *(uint8_t*)0x7fff001fee01 = t698;
    *(uint64_t*)0x7fff001fee00 = v8160;

    // 0x180fc2f08: lea edi, [r11 + 1]
    *(bytes<0>*)<sym> = t699;

    // 0x180fc2f11: and edi, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x180fc2f1f: mov edx, r15d
    *(bytes<0>*)<sym> = t701;

    // 0x180fc2f22: or edx, esi
    *(bytes<0>*)<sym> = t702;

    // 0x180fc2f26: test edi, edi
    *(bytes<0>*)<sym> = v8186;

    // 0x180fc2f2b: add ecx, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x180fc2f2e: and ecx, 0x3f
    *(bytes<0>*)<sym> = t704;

    // 0x180fc2f31: neg edx
    *(bytes<0>*)<sym> = t705;

    // 0x180fc2f33: add edx, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x180fc2f36: add edx, 0x3ffffc0
    *(bytes<0>*)<sym> = t707;

    // 0x180fc2f3f: and r12d, edx
    *(bytes<0>*)<sym> = t708;

    // 0x180fc2f42: add ecx, edx
    *(bytes<0>*)<sym> = t709;

    // 0x180fc2f47: sub ecx, r12d
    *(bytes<0>*)<sym> = t710;

    // 0x180fc2f54: and edx, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x180fc2f56: and r14d, ebx
    *(bytes<0>*)<sym> = t712;

    // 0x180fc2f59: and r12d, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x180fc2f63: lea eax, [r15 + rsi]
    *(bytes<0>*)<sym> = t714;

    // 0x180fc2f67: and eax, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x180fc2f6b: cmp eax, esi
    *(bytes<0>*)<sym> = t716;

    // 0x180fc2f72: cmp r12d, r14d
    *(bytes<0>*)<sym> = t717;

    // 0x180fc2f79: cmp eax, edx
    *(bytes<0>*)<sym> = t718;

    // 0x180fc2f7f: cmp r14d, edx
    *(bytes<0>*)<sym> = t719;

    // 0x180fc2f86: sub ecx, esi
    *(bytes<0>*)<sym> = t720;

    // 0x180fc2fa3: and r15d, 0x3f
    *(bytes<0>*)<sym> = t721;

    // 0x180fc2fab: lea eax, [rdx + 1]
    *(bytes<0>*)<sym> = t722;

    // 0x180fc2fb0: and ecx, 0x1fff
    *(bytes<0>*)<sym> = t723;

    // 0x180fc2fb6: shl ecx, 6
    *(bytes<0>*)<sym> = t724;

    // 0x180fc2fbb: shl eax, 6
    *(bytes<0>*)<sym> = t725;

    // 0x180fc2fbe: and eax, 0x3f80000
    *(bytes<0>*)<sym> = t726;

    // 0x180fc2fc3: or eax, ecx
    *(bytes<0>*)<sym> = t727;

    // 0x180fc2fc5: lea r8d, [rax + r15]
    *(bytes<0>*)<sym> = t728;

    // 0x180fc2fd0: mov r12d, r11d
    *(bytes<0>*)<sym> = t729;

    // 0x180fc2fd3: and r12d, 0x3ffffff
    *(bytes<0>*)<sym> = t730;

    // 0x180fc2fe5: mov r13d, edx
    *(bytes<0>*)<sym> = t731;

    // 0x180fc2fe8: and r13d, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x180fc2feb: and esi, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x180fc2fef: shr edx, 0x14
    *(bytes<0>*)<sym> = t734;

    // 0x180fc2ff9: cmp esi, r13d
    *(bytes<0>*)<sym> = t735;

    // 0x180fc2ffc: mov esi, r14d
    *(bytes<0>*)<sym> = t736;

    // 0x180fc2fff: adc esi, 0
    *(bytes<0>*)<sym> = t737;

    // 0x180fc3002: shl esi, 6
    *(bytes<0>*)<sym> = t738;

    // 0x180fc3005: cmp eax, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x180fc3007: adc esi, edx
    *(bytes<0>*)<sym> = t740;

    // 0x180fc301e: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fec87 = t741;
    *(uint8_t*)0x7fff001fec86 = t742;
    *(uint8_t*)0x7fff001fec85 = t743;
    *(uint8_t*)0x7fff001fec84 = t744;
    *(uint8_t*)0x7fff001fec83 = t745;
    *(uint8_t*)0x7fff001fec82 = t746;
    *(uint8_t*)0x7fff001fec81 = t747;
    *(uint64_t*)0x7fff001fec80 = v8653;

    // 0x180fc3022: cmp r8d, r15d
    *(bytes<0>*)<sym> = t748;

    // 0x180fc3029: movzx eax, si
    *(bytes<0>*)<sym> = t749;
    *(bytes<0>*)<sym> = t750;

    // 0x180fc306d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8781;

    // 0x180fc30ae: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t751;
    *(uint8_t*)0x7fff001fed8e = t752;
    *(uint8_t*)0x7fff001fed8d = t753;
    *(uint8_t*)0x7fff001fed8c = t754;
    *(uint8_t*)0x7fff001fed8b = t755;
    *(uint8_t*)0x7fff001fed8a = t756;
    *(uint8_t*)0x7fff001fed89 = t757;
    *(uint64_t*)0x7fff001fed88 = v8831;

    // 0x180fc30c7: shl edx, 0xf
    *(bytes<0>*)<sym> = t758;

    // 0x180fc30d1: lea ecx, [rdx + rsi]
    *(bytes<0>*)<sym> = t759;

    // 0x180fc30d4: lea eax, [rdx + rsi]
    *(bytes<0>*)<sym> = t759;

    // 0x180fc30d7: add eax, 0x345927
    *(bytes<0>*)<sym> = t760;

    // 0x180fc30dc: and edx, 0x3ff8000
    *(bytes<0>*)<sym> = t761;

    // 0x180fc30e2: and ecx, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x180fc30e4: and eax, ebx
    *(bytes<0>*)<sym> = t763;

    // 0x180fc30f4: shl r14d, 0xf
    *(bytes<0>*)<sym> = t764;

    // 0x180fc30fb: cmp edx, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x180fc3101: and r11d, 0x7fff
    *(bytes<0>*)<sym> = t766;

    // 0x180fc3108: lea esi, [r11 + r9]
    *(bytes<0>*)<sym> = t767;

    // 0x180fc310c: add esi, r14d
    *(bytes<0>*)<sym> = t768;

    // 0x180fc310f: lea edx, [rsi + r13]
    *(bytes<0>*)<sym> = t769;

    // 0x180fc3113: and edx, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x180fc3115: cmp eax, ecx
    *(bytes<0>*)<sym> = t771;

    // 0x180fc3117: adc esi, r13d
    *(bytes<0>*)<sym> = t772;

    // 0x180fc311a: and ebx, esi
    *(bytes<0>*)<sym> = t773;

    // 0x180fc312a: or r11d, r14d
    *(bytes<0>*)<sym> = t774;

    // 0x180fc312f: cmp r11d, edx
    *(bytes<0>*)<sym> = t775;

    // 0x180fc3136: add r9d, r13d
    *(bytes<0>*)<sym> = t776;

    // 0x180fc313c: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t777;

    // 0x180fc3147: and r8d, r13d
    *(bytes<0>*)<sym> = t778;

    // 0x180fc314a: or r8d, esi
    *(bytes<0>*)<sym> = t779;

    // 0x180fc314f: cmp r14d, r11d
    *(bytes<0>*)<sym> = t780;

    // 0x180fc3156: cmp ebx, edx
    *(bytes<0>*)<sym> = t781;

    // 0x180fc3163: mov qword ptr [rdx], r9
    *(uint64_t*)0x7fff001fee40 = v9130;

    // 0x180fc316a: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t782;
    *(uint8_t*)0x7fff001fee4e = t783;
    *(uint8_t*)0x7fff001fee4d = t784;
    *(uint8_t*)0x7fff001fee4c = t785;
    *(uint8_t*)0x7fff001fee4b = t786;
    *(uint8_t*)0x7fff001fee4a = t787;
    *(uint8_t*)0x7fff001fee49 = t788;
    *(uint64_t*)0x7fff001fee48 = v9143;

    // 0x180fc316e: mov qword ptr [rdx + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t789;
    *(uint8_t*)0x7fff001feebe = t790;
    *(uint8_t*)0x7fff001feebd = t791;
    *(uint8_t*)0x7fff001feebc = t792;
    *(uint8_t*)0x7fff001feebb = t793;
    *(uint8_t*)0x7fff001feeba = t794;
    *(uint8_t*)0x7fff001feeb9 = t795;
    *(uint64_t*)0x7fff001feeb8 = v8771;

    // 0x180fc3172: mov qword ptr [rdx + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t796;
    *(uint8_t*)0x7fff001feec6 = t797;
    *(uint8_t*)0x7fff001feec5 = t798;
    *(uint8_t*)0x7fff001feec4 = t799;
    *(uint8_t*)0x7fff001feec3 = t800;
    *(uint8_t*)0x7fff001feec2 = t801;
    *(uint8_t*)0x7fff001feec1 = t802;
    *(uint64_t*)0x7fff001feec0 = v8811;

    // 0x180fc3180: mov qword ptr [rdx + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t803;
    *(uint8_t*)0x7fff001feee6 = t804;
    *(uint8_t*)0x7fff001feee5 = t805;
    *(uint8_t*)0x7fff001feee4 = t806;
    *(uint8_t*)0x7fff001feee3 = t807;
    *(uint8_t*)0x7fff001feee2 = t808;
    *(uint8_t*)0x7fff001feee1 = t809;
    *(uint64_t*)0x7fff001feee0 = v9178;

    // 0x180fc318d: add esi, r8d
    *(bytes<0>*)<sym> = t810;

    // 0x180fc31c6: mov qword ptr [rdx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t811;
    *(uint8_t*)0x7fff001feefe = t812;
    *(uint8_t*)0x7fff001feefd = t813;
    *(uint8_t*)0x7fff001feefc = t814;
    *(uint8_t*)0x7fff001feefb = t815;
    *(uint8_t*)0x7fff001feefa = t816;
    *(uint8_t*)0x7fff001feef9 = t817;
    *(uint64_t*)0x7fff001feef8 = v9286;

    // 0x180fc325e: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t818;
    *(uint8_t*)0x7fff001fef36 = t819;
    *(uint8_t*)0x7fff001fef35 = t820;
    *(uint8_t*)0x7fff001fef34 = t821;
    *(uint8_t*)0x7fff001fef33 = t822;
    *(uint8_t*)0x7fff001fef32 = t823;
    *(uint8_t*)0x7fff001fef31 = t824;
    *(uint64_t*)0x7fff001fef30 = v9451;

    // 0x180fc32a2: mov qword ptr [r12 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v9515;

    // 0x180fc32e2: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t825;
    *(uint8_t*)0x7fff001fef66 = t826;
    *(uint8_t*)0x7fff001fef65 = t827;
    *(uint8_t*)0x7fff001fef64 = t828;
    *(uint8_t*)0x7fff001fef63 = t829;
    *(uint8_t*)0x7fff001fef62 = t830;
    *(uint8_t*)0x7fff001fef61 = t831;
    *(uint64_t*)0x7fff001fef60 = v9577;

    // 0x180fc330d: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t832;
    *(uint8_t*)0x7fff001fef7e = t833;
    *(uint8_t*)0x7fff001fef7d = t834;
    *(uint8_t*)0x7fff001fef7c = t835;
    *(uint8_t*)0x7fff001fef7b = t836;
    *(uint8_t*)0x7fff001fef7a = t837;
    *(uint8_t*)0x7fff001fef79 = t838;
    *(uint64_t*)0x7fff001fef78 = v9623;

    // 0x180fc3369: and ecx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t839;

    // 0x180fc3373: mov eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t640;

    // 0x180fc33d6: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v9847;

    // 0x180fc33de: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v9837;

    // 0x180fc3430: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v9927;

    // 0x180fc3450: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t840;
    *(uint8_t*)0x7fff001fefbe = t841;
    *(uint8_t*)0x7fff001fefbd = t842;
    *(uint8_t*)0x7fff001fefbc = t843;
    *(uint8_t*)0x7fff001fefbb = t844;
    *(uint8_t*)0x7fff001fefba = t845;
    *(uint8_t*)0x7fff001fefb9 = t846;
    *(uint64_t*)0x7fff001fefb8 = v9962;

    // 0x180fc3507: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10146;

    // 0x180fc355e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10235;

    // 0x180fc3570: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10254;

    // 0x180fc35b1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v10313;

    // 0x18052f706: push rbp
    *(uint8_t*)0x7fff001fee37 = t847;
    *(uint8_t*)0x7fff001fee36 = t848;
    *(uint8_t*)0x7fff001fee35 = t849;
    *(uint8_t*)0x7fff001fee34 = t850;
    *(uint8_t*)0x7fff001fee33 = t851;
    *(uint8_t*)0x7fff001fee32 = t852;
    *(uint8_t*)0x7fff001fee31 = t853;
    *(uint64_t*)0x7fff001fee30 = v10446;

    // 0x18052f715: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xf5;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0xd0;
    *(uint8_t*)0x7fff001fed74 = 0x3d;
    *(uint8_t*)0x7fff001fed73 = 0x9f;
    *(uint8_t*)0x7fff001fed72 = 0x58;
    *(uint8_t*)0x7fff001fed71 = 0x56;
    *(uint64_t*)0x7fff001fed70 = v10473;

    // 0x18052f743: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v10501;

    // 0x18052f760: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb93b08431f845836;

    // 0x18052f769: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10547;

    // 0x18052f779: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x10c1ef4dc5ec3f4c;

    // 0x18052f77f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10579;

    // 0x18052f791: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x10c1ef4dc5ec3f4b;

    // 0x18052f797: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18052f7ad: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf1;
    *(uint64_t*)0x7fff001fed10 = v10627;

    // 0x18052f7b7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10646;

    // 0x18052f7ca: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t854;
    *(uint8_t*)0x7fff001fed06 = t855;
    *(uint8_t*)0x7fff001fed05 = t856;
    *(uint8_t*)0x7fff001fed04 = t857;
    *(uint8_t*)0x7fff001fed03 = t858;
    *(uint8_t*)0x7fff001fed02 = t859;
    *(uint8_t*)0x7fff001fed01 = t860;
    *(uint64_t*)0x7fff001fed00 = v10671;

    // 0x18052f7d6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t861;
    *(uint8_t*)0x7fff001fedde = t862;
    *(uint8_t*)0x7fff001feddd = t863;
    *(uint8_t*)0x7fff001feddc = t864;
    *(uint8_t*)0x7fff001feddb = t865;
    *(uint8_t*)0x7fff001fedda = t866;
    *(uint8_t*)0x7fff001fedd9 = t867;
    *(uint64_t*)0x7fff001fedd8 = v10690;

    // 0x18052f7df: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v10703;

    // 0x18052f7eb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t868;
    *(uint8_t*)0x7fff001fedfe = t869;
    *(uint8_t*)0x7fff001fedfd = t870;
    *(uint8_t*)0x7fff001fedfc = t871;
    *(uint8_t*)0x7fff001fedfb = t872;
    *(uint8_t*)0x7fff001fedfa = t873;
    *(uint8_t*)0x7fff001fedf9 = t874;
    *(uint64_t*)0x7fff001fedf8 = v10716;

    // 0x18052f7f7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t875;
    *(uint8_t*)0x7fff001fed36 = t876;
    *(uint8_t*)0x7fff001fed35 = t877;
    *(uint8_t*)0x7fff001fed34 = t878;
    *(uint8_t*)0x7fff001fed33 = t879;
    *(uint8_t*)0x7fff001fed32 = t880;
    *(uint8_t*)0x7fff001fed31 = t881;
    *(uint64_t*)0x7fff001fed30 = v10729;

    // 0x18052f806: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t882;
    *(uint8_t*)0x7fff001fedd6 = t883;
    *(uint8_t*)0x7fff001fedd5 = t884;
    *(uint8_t*)0x7fff001fedd4 = t885;
    *(uint8_t*)0x7fff001fedd3 = t886;
    *(uint8_t*)0x7fff001fedd2 = t887;
    *(uint8_t*)0x7fff001fedd1 = t888;
    *(uint64_t*)0x7fff001fedd0 = v10742;

    // 0x18052f812: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t889;
    *(uint8_t*)0x7fff001fed26 = t890;
    *(uint8_t*)0x7fff001fed25 = t891;
    *(uint8_t*)0x7fff001fed24 = t892;
    *(uint8_t*)0x7fff001fed23 = t893;
    *(uint8_t*)0x7fff001fed22 = t894;
    *(uint8_t*)0x7fff001fed21 = t895;
    *(uint64_t*)0x7fff001fed20 = v10755;

    // 0x18052f821: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v10768;

    // 0x18052f830: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10781;

    // 0x18052f83f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x36;
    *(uint8_t*)0x7fff001fecfe = 0xf1;
    *(uint8_t*)0x7fff001fecfd = 0x57;
    *(uint8_t*)0x7fff001fecfc = 0x19;
    *(uint8_t*)0x7fff001fecfb = 0xa2;
    *(uint8_t*)0x7fff001fecfa = 0xca;
    *(uint8_t*)0x7fff001fecf9 = 0x73;
    *(uint64_t*)0x7fff001fecf8 = v10794;

    // 0x18052f84e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xea;
    *(uint8_t*)0x7fff001fedae = 0x3d;
    *(uint8_t*)0x7fff001fedad = 0xd7;
    *(uint8_t*)0x7fff001fedac = 0x8b;
    *(uint8_t*)0x7fff001fedab = 0x84;
    *(uint8_t*)0x7fff001fedaa = 0x36;
    *(uint8_t*)0x7fff001feda9 = 0xfe;
    *(uint64_t*)0x7fff001feda8 = v10807;

    // 0x18052f85d: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xa6;
    *(uint8_t*)0x7fff001fed2e = 0xa;
    *(uint8_t*)0x7fff001fed2d = 0x9c;
    *(uint8_t*)0x7fff001fed2c = 0xc6;
    *(uint8_t*)0x7fff001fed2b = 0x27;
    *(uint8_t*)0x7fff001fed2a = 0x47;
    *(uint8_t*)0x7fff001fed29 = 0x5;
    *(uint64_t*)0x7fff001fed28 = v10820;

    // 0x18052f8f4: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x18052f91a: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v10958;

    // 0x18052f938: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x75;
    *(uint8_t*)0x7fff001fedee = 0x9b;
    *(uint8_t*)0x7fff001feded = 0x72;
    *(uint8_t*)0x7fff001fedec = 0xd9;
    *(uint8_t*)0x7fff001fedeb = 0xd5;
    *(uint8_t*)0x7fff001fedea = 0x2b;
    *(uint8_t*)0x7fff001fede9 = 0x79;
    *(uint64_t*)0x7fff001fede8 = v10488;

    // 0x18052f96d: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v9191;

    // 0x18052f9a6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18052f9b4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11219;

    // 0x18052f9c8: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v10486;

    // 0x18052fa1c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11348;

    // 0x18052fa3f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10833;

    // 0x18052fa50: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18052fa64: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11445;

    // 0x18052fa87: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11472;

    // 0x18052fa91: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18052fa99: cmp r8, 1
    *(bytes<0>*)<sym> = 0xf7be3b384;

    // 0x18052faac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1000;

    // 0x18052faca: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x1;
    *(uint8_t*)0x7fff001fed56 = 0xc7;
    *(uint8_t*)0x7fff001fed55 = 0xf5;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0x84;
    *(uint8_t*)0x7fff001fed52 = 0x1c;
    *(uint8_t*)0x7fff001fed51 = 0x4c;
    *(uint64_t*)0x7fff001fed50 = v11638;

    // 0x18052fad4: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x84;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x4c;
    *(uint64_t*)0x7fff001fed48 = v11657;

    // 0x18052fadb: cmp rdi, r10
    *(bytes<0>*)<sym> = v11657;

    // 0x18052fae1: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18052faea: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1c;
    *(uint8_t*)0x7fff001fed59 = 0x7f;
    *(uint64_t*)0x7fff001fed58 = v11707;

    // 0x18052fc16: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12081;

    // 0x18052fcf3: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x1;
    *(uint8_t*)0x7fff001fee26 = 0xc7;
    *(uint8_t*)0x7fff001fee25 = 0xf5;
    *(uint8_t*)0x7fff001fee24 = 0x70;
    *(uint8_t*)0x7fff001fee23 = 0x84;
    *(uint8_t*)0x7fff001fee22 = 0x1c;
    *(uint8_t*)0x7fff001fee21 = 0x4c;
    *(uint64_t*)0x7fff001fee20 = v12217;

    // 0x18052fd53: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v12443;

    // 0x18052fd68: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x58;
    *(uint8_t*)0x7fff001fed3e = 0x6f;
    *(uint8_t*)0x7fff001fed3d = 0x99;
    *(uint8_t*)0x7fff001fed3c = 0xbb;
    *(uint8_t*)0x7fff001fed3b = 0x7e;
    *(uint8_t*)0x7fff001fed3a = 0xf0;
    *(uint8_t*)0x7fff001fed39 = 0xd4;
    *(uint64_t*)0x7fff001fed38 = v12464;

    // 0x18052fdc7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x295ab975f54dc43;

    // 0x18052fe03: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12645;

    // 0x18052fedb: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v12898;

    // 0x18052ff0c: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12955;

    // 0x18052ff14: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12968;

    // 0x18052ff1b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12981;

    // 0x18052ff37: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13021;

    // 0x18052ff79: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xdc;
    *(uint8_t*)0x7fff001fed6d = 0x8d;
    *(uint8_t*)0x7fff001fed6c = 0x88;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x6c;
    *(uint8_t*)0x7fff001fed69 = 0x7b;
    *(uint64_t*)0x7fff001fed68 = v12999;

    // 0x18052ffb0: mov ecx, esi
    *(bytes<0>*)<sym> = t896;

    // 0x18052ffe5: mov ecx, esi
    *(bytes<0>*)<sym> = t897;

    // 0x180530021: mov ecx, esi
    *(bytes<0>*)<sym> = t898;

    // 0x180530068: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13388;

    // 0x18053009d: mov ecx, eax
    *(bytes<0>*)<sym> = t899;

    // 0x1805300bb: cmp r15, rax
    *(bytes<0>*)<sym> = t900;

    // 0x1805300e7: mov ecx, esi
    *(bytes<0>*)<sym> = t901;

    // 0x1805300fd: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t902;
    *(uint8_t*)0x7fff001fed66 = t903;
    *(uint8_t*)0x7fff001fed65 = t904;
    *(uint8_t*)0x7fff001fed64 = t905;
    *(uint8_t*)0x7fff001fed63 = t906;
    *(uint8_t*)0x7fff001fed62 = t907;
    *(uint8_t*)0x7fff001fed61 = t908;
    *(uint64_t*)0x7fff001fed60 = v13572;

    // 0x18053014d: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13554;

    // 0x180530157: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xb;
    *(uint8_t*)0x7fff001fee0e = 0x53;
    *(uint8_t*)0x7fff001fee0d = 0xdc;
    *(uint8_t*)0x7fff001fee0c = 0x70;
    *(uint8_t*)0x7fff001fee0b = 0x3;
    *(uint8_t*)0x7fff001fee0a = 0x92;
    *(uint8_t*)0x7fff001fee09 = 0x20;
    *(uint64_t*)0x7fff001fee08 = v13695;

    // 0x180530172: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180530182: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x841c4dff;

    // 0x1805301c7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805301ce: cmp rdx, r9
    *(bytes<0>*)<sym> = v13855;

    // 0x1805301f9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13958;

    // 0x180530204: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13978;

    // 0x18053026a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14090;

    // 0x180530275: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t909;
    *(uint8_t*)0x7fff001fedfe = t910;
    *(uint8_t*)0x7fff001fedfd = t911;
    *(uint8_t*)0x7fff001fedfc = t912;
    *(uint8_t*)0x7fff001fedfb = t913;
    *(uint8_t*)0x7fff001fedfa = t914;
    *(uint8_t*)0x7fff001fedf9 = t915;
    *(uint64_t*)0x7fff001fedf8 = v14112;

    // 0x180530286: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t916;
    *(uint8_t*)0x7fff001fedce = t917;
    *(uint8_t*)0x7fff001fedcd = t918;
    *(uint8_t*)0x7fff001fedcc = t919;
    *(uint8_t*)0x7fff001fedcb = t920;
    *(uint8_t*)0x7fff001fedca = t921;
    *(uint8_t*)0x7fff001fedc9 = t922;
    *(uint64_t*)0x7fff001fedc8 = v14140;

    // 0x18053028e: mov r8d, edi
    *(bytes<0>*)<sym> = t923;

    // 0x180530291: and r8d, 0xbcc9d82
    *(bytes<0>*)<sym> = t924;

    // 0x18053029e: cmp r14, rdx
    *(bytes<0>*)<sym> = t925;

    // 0x1805302a5: or r10d, r8d
    *(bytes<0>*)<sym> = t926;

    // 0x1805302a8: cmp rdx, rcx
    *(bytes<0>*)<sym> = t927;

    // 0x1805302ab: adc r13d, 0
    *(bytes<0>*)<sym> = t928;

    // 0x1805302af: sub r13d, r10d
    *(bytes<0>*)<sym> = t929;

    // 0x1805302b2: add r13d, 0xde64ec1
    *(bytes<0>*)<sym> = t930;

    // 0x1805302e5: mov ecx, r8d
    *(bytes<0>*)<sym> = t931;

    // 0x180530311: mov ecx, r8d
    *(bytes<0>*)<sym> = t931;

    // 0x18053036e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x180;

    // 0x18053037f: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = 0xb;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0x3;
    *(uint8_t*)0x7fff001fee42 = 0x92;
    *(uint8_t*)0x7fff001fee41 = 0x20;
    *(uint64_t*)0x7fff001fee40 = v14468;

    // 0x180530382: mov qword ptr [r11 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t932;
    *(uint8_t*)0x7fff001fee7e = t933;
    *(uint8_t*)0x7fff001fee7d = t934;
    *(uint8_t*)0x7fff001fee7c = t935;
    *(uint8_t*)0x7fff001fee7b = t936;
    *(uint8_t*)0x7fff001fee7a = t937;
    *(uint8_t*)0x7fff001fee79 = t938;
    *(uint64_t*)0x7fff001fee78 = v14008;

    // 0x1805303b3: mov qword ptr [r11 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t939;
    *(uint8_t*)0x7fff001feebe = t940;
    *(uint8_t*)0x7fff001feebd = t941;
    *(uint8_t*)0x7fff001feebc = t942;
    *(uint8_t*)0x7fff001feebb = t943;
    *(uint8_t*)0x7fff001feeba = t944;
    *(uint8_t*)0x7fff001feeb9 = t945;
    *(uint64_t*)0x7fff001feeb8 = v14573;

    // 0x1805303cc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t946;
    *(uint8_t*)0x7fff001fedfe = t947;
    *(uint8_t*)0x7fff001fedfd = t948;
    *(uint8_t*)0x7fff001fedfc = t949;
    *(uint8_t*)0x7fff001fedfb = t950;
    *(uint8_t*)0x7fff001fedfa = t951;
    *(uint8_t*)0x7fff001fedf9 = t952;
    *(uint64_t*)0x7fff001fedf8 = v14596;

    // 0x180530403: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x27;

    // 0x18053045e: and r12d, edi
    *(bytes<0>*)<sym> = t953;

    // 0x18053048e: cmp rax, r15
    *(bytes<0>*)<sym> = t954;

    // 0x180530491: adc r14d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t955;

    // 0x180530498: cmp rax, r8
    *(bytes<0>*)<sym> = t956;

    // 0x18053049b: sbb r14d, r12d
    *(bytes<0>*)<sym> = t957;

    // 0x1805304ca: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x82;
    *(uint8_t*)0x7fff001fedd6 = 0x55;
    *(uint8_t*)0x7fff001fedd5 = 0x15;
    *(uint8_t*)0x7fff001fedd4 = 0x6e;
    *(uint8_t*)0x7fff001fedd3 = 0x8a;
    *(uint8_t*)0x7fff001fedd2 = 0xb1;
    *(uint8_t*)0x7fff001fedd1 = 0x8d;
    *(uint64_t*)0x7fff001fedd0 = v14913;

    // 0x180530541: mov qword ptr [rdi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t958;
    *(uint8_t*)0x7fff001feec6 = t959;
    *(uint8_t*)0x7fff001feec5 = t960;
    *(uint8_t*)0x7fff001feec4 = t961;
    *(uint8_t*)0x7fff001feec3 = t962;
    *(uint8_t*)0x7fff001feec2 = t963;
    *(uint8_t*)0x7fff001feec1 = t964;
    *(uint64_t*)0x7fff001feec0 = v15110;

    // 0x1805305a3: mov qword ptr [rdi + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t965;
    *(uint8_t*)0x7fff001fef0e = t966;
    *(uint8_t*)0x7fff001fef0d = t967;
    *(uint8_t*)0x7fff001fef0c = t968;
    *(uint8_t*)0x7fff001fef0b = t969;
    *(uint8_t*)0x7fff001fef0a = t970;
    *(uint8_t*)0x7fff001fef09 = t971;
    *(uint64_t*)0x7fff001fef08 = v15270;

    // 0x1805305f1: mov qword ptr [rdi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v15348;

    // 0x180530628: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t972;
    *(uint8_t*)0x7fff001fef66 = t973;
    *(uint8_t*)0x7fff001fef65 = t974;
    *(uint8_t*)0x7fff001fef64 = t975;
    *(uint8_t*)0x7fff001fef63 = t976;
    *(uint8_t*)0x7fff001fef62 = t977;
    *(uint8_t*)0x7fff001fef61 = t978;
    *(uint64_t*)0x7fff001fef60 = v15414;

    // 0x18053070e: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15667;

    // 0x180530777: mov qword ptr [rdi + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v15786;

    // 0x1805307a0: mov qword ptr [rdi + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v15821;

    // 0x1805307bc: mov qword ptr [rdi + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v15848;

    // 0x1805307fe: mov qword ptr [r15 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v15915;

    // 0x1803bda1a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803bda1f;

    // 0x1803bda27: call 0x18005a7ec
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803bda2c;

    // 0x18005a7ec: push r15
    *(uint8_t*)0x7fff001feff7 = t979;
    *(uint8_t*)0x7fff001feff6 = t980;
    *(uint8_t*)0x7fff001feff5 = t981;
    *(uint8_t*)0x7fff001feff4 = t982;
    *(uint8_t*)0x7fff001feff3 = t983;
    *(uint8_t*)0x7fff001feff2 = t984;
    *(uint8_t*)0x7fff001feff1 = t985;
    *(uint64_t*)0x7fff001feff0 = v16116;

    // 0x18005a7ee: push r14
    *(uint8_t*)0x7fff001fefef = t986;
    *(uint8_t*)0x7fff001fefee = t987;
    *(uint8_t*)0x7fff001fefed = t988;
    *(uint8_t*)0x7fff001fefec = t989;
    *(uint8_t*)0x7fff001fefeb = t990;
    *(uint8_t*)0x7fff001fefea = t991;
    *(uint8_t*)0x7fff001fefe9 = t992;
    *(uint64_t*)0x7fff001fefe8 = v16120;

    // 0x18005a7f0: push r13
    *(uint8_t*)0x7fff001fefe7 = t993;
    *(uint8_t*)0x7fff001fefe6 = t994;
    *(uint8_t*)0x7fff001fefe5 = t995;
    *(uint8_t*)0x7fff001fefe4 = t996;
    *(uint8_t*)0x7fff001fefe3 = t997;
    *(uint8_t*)0x7fff001fefe2 = t998;
    *(uint8_t*)0x7fff001fefe1 = t999;
    *(uint64_t*)0x7fff001fefe0 = v16140;

    // 0x18005a7f2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16130;

    // 0x18005a7f4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1000;
    *(uint8_t*)0x7fff001fefd6 = t1001;
    *(uint8_t*)0x7fff001fefd5 = t1002;
    *(uint8_t*)0x7fff001fefd4 = t1003;
    *(uint8_t*)0x7fff001fefd3 = t1004;
    *(uint8_t*)0x7fff001fefd2 = t1005;
    *(uint8_t*)0x7fff001fefd1 = t1006;
    *(uint64_t*)0x7fff001fefd0 = v16136;

    // 0x18005a7f5: push rdi
    *(uint8_t*)0x7fff001fefcf = t1007;
    *(uint8_t*)0x7fff001fefce = t1008;
    *(uint8_t*)0x7fff001fefcd = t1009;
    *(uint8_t*)0x7fff001fefcc = t1010;
    *(uint8_t*)0x7fff001fefcb = t1011;
    *(uint8_t*)0x7fff001fefca = t1012;
    *(uint8_t*)0x7fff001fefc9 = t1013;
    *(uint64_t*)0x7fff001fefc8 = v16094;

    // 0x18005a7f6: push rbx
    *(uint8_t*)0x7fff001fefc7 = t1014;
    *(uint8_t*)0x7fff001fefc6 = t1015;
    *(uint8_t*)0x7fff001fefc5 = t1016;
    *(uint8_t*)0x7fff001fefc4 = t1017;
    *(uint8_t*)0x7fff001fefc3 = t1018;
    *(uint8_t*)0x7fff001fefc2 = t1019;
    *(uint8_t*)0x7fff001fefc1 = t1020;
    *(uint64_t*)0x7fff001fefc0 = v16128;

    // 0x18005a83b: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18005a87e: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0xf9774a7fb0a93a58: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1021;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1021;

    // 0xf9774a7fb0a93a5a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1022;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1022;

    // 0xf9774a7fb0a93a5c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1023;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1023;

    // 0xf9774a7fb0a93a5e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1024;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1024;

    // 0xf9774a7fb0a93a60: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1025;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1025;

    // 0xf9774a7fb0a93a62: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1026;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1026;

    // 0xf9774a7fb0a93a64: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1027;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1027;

    // 0xf9774a7fb0a93a66: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1028;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1028;

    // 0xf9774a7fb0a93a68: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1029;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1029;

    // 0xf9774a7fb0a93a6a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1030;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1030;

    // 0xf9774a7fb0a93a6c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1031;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1031;

    // 0xf9774a7fb0a93a6e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1032;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1032;

    // 0xf9774a7fb0a93a70: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1033;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1033;

    // 0xf9774a7fb0a93a72: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1034;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1034;

    // 0xf9774a7fb0a93a74: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1035;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1035;

    // 0xf9774a7fb0a93a76: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1036;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1036;

    // 0xf9774a7fb0a93a78: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1037;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1037;

    // 0xf9774a7fb0a93a7a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1038;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1038;

    // 0xf9774a7fb0a93a7c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1039;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1039;

    // 0xf9774a7fb0a93a7e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1040;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1040;

    // 0xf9774a7fb0a93a80: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1041;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1041;

    // 0xf9774a7fb0a93a82: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1042;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1042;

    // 0xf9774a7fb0a93a84: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1043;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1043;

    // 0xf9774a7fb0a93a86: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1044;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1044;

    // 0xf9774a7fb0a93a88: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1045;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1045;

    // 0xf9774a7fb0a93a8a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1046;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1046;

    // 0xf9774a7fb0a93a8c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1047;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1047;

    // 0xf9774a7fb0a93a8e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1048;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1048;

    // 0xf9774a7fb0a93a90: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1049;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1049;

    // 0xf9774a7fb0a93a92: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1050;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1050;

    // 0xf9774a7fb0a93a94: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1051;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1051;

    // 0xf9774a7fb0a93a96: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1052;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1052;

    // 0xf9774a7fb0a93a98: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1053;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1053;

    // 0xf9774a7fb0a93a9a: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1054;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1054;

    // 0xf9774a7fb0a93a9c: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1055;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1055;

    // 0xf9774a7fb0a93a9e: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1056;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1056;

    // 0xf9774a7fb0a93aa0: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1057;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1057;

    // 0xf9774a7fb0a93aa2: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1058;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1058;

    // 0xf9774a7fb0a93aa4: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1059;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1059;

    // 0xf9774a7fb0a93aa6: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1060;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1060;

    // 0xf9774a7fb0a93aa8: add byte ptr [rax], al
    *(uint8_t*)0xf9774a7fb0a93a58 = t1061;
    *(uint8_t*)0xf9774a7fb0a93a58 = t1061;
```
