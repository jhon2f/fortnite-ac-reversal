# Devirtualized pseudocode — chain driver_1403f24ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f24ef` |
| seed | `0xdb0e4779277275df` |
| insns_emulated | `4000` |
| expected_insns | `1892` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255c4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1796 |
| raw mem_writes | 5880 |
| stmts after lifting | 3738 |
| constant-only writes before fold | 1947 |
| constant-only writes after fold  | 1947 |
| byte-stores coalesced | 186 |
| stmts killed by DCE | 1296 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.99 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255c6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v2968)
    t3 = concat(extract<63:8>(v2969), 0x1)
    t4 = (v5734 ^ v5730)
    t5 = (v5736 * v5730)
    t6 = (v5747 >> 0x3c)
    t7 = (v5756 >> 0x20)
    t8 = (v5758 >> (zext<64>(extract<7:0>(v5749)) & 0x3f))
    t9 = (v5774 ^ v5772)
   t10 = (v5778 * v5772)
   t11 = (v5789 >> 0x3c)
   t12 = (v5798 >> 0x20)
   t13 = (v5800 >> (zext<64>(extract<7:0>(v5791)) & 0x3f))
   t14 = (v5765 ^ v5743)
   t15 = (v5814 * v5730)
   t16 = (v5807 ^ v5785)
   t17 = (v5825 * v5772)
   t18 = (v5832 ^ v5821)
   t19 = (v5889 ^ v5882)
   t20 = (v5904 ^ v5902)
   t21 = (v5906 * v5902)
   t22 = (v5917 >> 0x3c)
   t23 = (v5926 >> 0x20)
   t24 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
   t25 = (v5935 ^ v5913)
   t26 = (v5942 * v5902)
   t27 = (v5949 ^ v5821)
   t28 = (v5960 ^ v5953)
   t29 = (v5891 | v5962)
   t30 = concat(extract<63:8>(v5980), ((v5985 == 1) ? 0x1 : 0x0))
   t31 = concat(extract<63:8>(v5980), 0x0)
   t32 = (v5998 ^ v5996)
   t33 = (v6000 * v5996)
   t34 = (v6011 >> 0x3c)
   t35 = (v6020 >> 0x20)
   t36 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
   t37 = (v6029 ^ v6007)
   t38 = (v6036 * v5996)
   t39 = (v6043 ^ v5821)
   t40 = (v6054 ^ v6047)
   t41 = concat(0x0, ((v6068 == 1) ? 0x1 : 0x0))
   t42 = (v6087 ^ v6085)
   t43 = (v6089 * v6085)
   t44 = (v6100 >> 0x3c)
   t45 = (v6109 >> 0x20)
   t46 = (v6111 >> (zext<64>(extract<7:0>(v6102)) & 0x3f))
   t47 = (v6118 ^ v6096)
   t48 = (v6136 * v6085)
   t49 = (v6143 ^ v5821)
   t50 = (v6223 + v6175)
   t51 = (v6429 - v6420)
   t52 = (v6431 + v6439)
   t53 = (v6420 + v6526)
   t54 = (v6519 - v6530)
   t55 = (v6538 + v6439)
   t56 = (v6441 - v6526)
   t57 = (v6582 + v6574)
   t58 = (v6622 - v6624)
   t59 = (v6661 + v6624)
   t60 = zext<?>(v7134)
   t61 = zext<?>(v7142)
   t62 = zext<?>(v7147)
   t63 = zext<?>(v7167)
   t64 = zext<?>(v7175)
   t65 = (v7201 >> 0x1e)
   t66 = zext<?>(v7210)
   t67 = zext<?>(v7213)
   t68 = concat(0x0, (((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0))
   t69 = concat(0x0, (((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v7272)
   t71 = zext<?>(v7283)
   t72 = zext<?>(v7291)
   t73 = zext<?>(v7300)
   t74 = zext<?>(v7309)
   t75 = (v7301 << 0x1e)
   t76 = (v7176 | v7317)
   t77 = (v7132 >> 0x3c)
   t78 = concat(0x0, (0x9 | extract<7:0>(v7338)))
   t79 = concat(0x3fe12a, (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v7364)
   t81 = concat(extract<63:8>(v7365), ((v7378 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, ((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7378 == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7378 == 1) ? 0x1 : 0x0)) | (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0)))
   t84 = concat(extract<63:8>(v7310), (((~(v7398) & ~(v7402)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v7406)
   t86 = zext<?>(v7415)
   t87 = concat(extract<63:8>(v7284), ((v7429 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (0x9 + extract<7:0>(v7338)))
   t89 = concat(0x0, ((0x9 + extract<7:0>(v7338)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7378 == 1) ? 0x1 : 0x0)) | (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0))))
   t90 = concat(0x0, ((((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0) & ((v7429 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, (((((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0) & ((v7429 == 1) ? 0x1 : 0x0)) | (((~(v7398) & ~(v7402)) == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0) & ((v7429 == 1) ? 0x1 : 0x0)) | (((~(v7398) & ~(v7402)) == 1) ? 0x1 : 0x0)) + (0x9 | extract<7:0>(v7338))))
   t93 = concat(0x0, (((0x9 + extract<7:0>(v7338)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7378 == 1) ? 0x1 : 0x0)) | (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0))) - ((((((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0) & ((v7429 == 1) ? 0x1 : 0x0)) | (((~(v7398) & ~(v7402)) == 1) ? 0x1 : 0x0)) + (0x9 | extract<7:0>(v7338)))))
   t94 = (v7479 & v7324)
   t95 = zext<?>(v7489)
   t96 = (v7490 << 0x3c)
   t97 = (v7481 | v7492)
   t98 = (v7506 - v7499)
   t99 = (v7518 + v7499)
  t100 = (v7640 - v7633)
  t101 = (v7650 + v7642)
  t102 = (v7662 + v7670)
  t103 = (v7688 - v7690)
  t104 = (v7684 - v7704)
  t105 = (v7714 + v7706)
  t106 = (v7724 - v7690)
  t107 = -(v7704)
  t108 = (v7873 - v7864)
  t109 = (v7883 + v7875)
  t110 = (v7899 + v7893)
  t111 = (v7915 - v7917)
  t112 = (v7927 | v5962)
  t113 = concat(extract<63:8>(v7674), ((v7934 == 0) ? 0x1 : 0x0))
  t114 = concat(extract<63:8>(v8001), ((v5896 == 0) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v8001), (((v5896 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(extract<63:8>(v8001), ((((v5896 == 0) ? 0x1 : 0x0) | 0x1) | ((v7934 == 0) ? 0x1 : 0x0)))
  t117 = zext<?>(v8077)
  t118 = concat(extract<63:8>(v8080), (v8076 & v6468))
  t119 = zext<?>(v8090)
  t120 = (v8093 * v7919)
  t121 = (v8100 + v7917)
  t122 = zext<?>(v8192)
  t123 = (v8149 * v8200)
  t124 = (v8211 + v3899)
  t125 = (v3918 + zext<?>(v8217))
  t126 = (v8262 - v8112)
  t127 = (v8255 - v8280)
  t128 = (v8298 + v8288)
  t129 = (v8330 - v8314)
  t130 = (v8439 + v8431)
  t131 = (v10051 ^ v10047)
  t132 = (v10053 * v10047)
  t133 = (v10064 >> 0x3c)
  t134 = (v10073 >> 0x20)
  t135 = (v10075 >> (zext<64>(extract<7:0>(v10066)) & 0x3f))
  t136 = (v10091 ^ v10089)
  t137 = (v10093 * v10089)
  t138 = (v10104 >> 0x3c)
  t139 = (v10113 >> 0x20)
  t140 = (v10115 >> (zext<64>(extract<7:0>(v10106)) & 0x3f))
  t141 = (v10082 ^ v10060)
  t142 = (v10129 * v10047)
  t143 = (v10122 ^ v10100)
  t144 = (v10140 * v10089)
  t145 = (v10136 ^ v10147)
  t146 = (v10158 + v10151)
  t147 = (v10170 ^ v10168)
  t148 = (v10172 * v10168)
  t149 = (v10183 >> 0x3c)
  t150 = (v10192 >> 0x20)
  t151 = (v10194 >> (zext<64>(extract<7:0>(v10185)) & 0x3f))
  t152 = (v10201 ^ v10179)
  t153 = (v10208 * v10168)
  t154 = (v10215 ^ v10147)
  t155 = (v10226 ^ v10219)
  t156 = (v10237 ^ v10235)
  t157 = (v10239 * v10235)
  t158 = (v10250 >> 0x3c)
  t159 = (v10259 >> 0x20)
  t160 = (v10261 >> (zext<64>(extract<7:0>(v10252)) & 0x3f))
  t161 = (v10268 ^ v10246)
  t162 = (v10275 * v10235)
  t163 = (v10282 ^ v10147)
  t164 = (v10293 ^ v10286)
  t165 = (v10295 | v10228)
  t166 = concat(0x0, ((v10314 == 1) ? 0x1 : 0x0))
  t167 = (v10320 ^ v10318)
  t168 = (v10322 * v10318)
  t169 = (v10333 >> 0x3c)
  t170 = (v10342 >> 0x20)
  t171 = (v10344 >> (zext<64>(extract<7:0>(v10335)) & 0x3f))
  t172 = (v10351 ^ v10329)
  t173 = (v10358 * v10318)
  t174 = (v10365 ^ v10147)
  t175 = concat(0x0, ((v10391 == 1) ? 0x1 : 0x0))
  t176 = (v10401 ^ v10397)
  t177 = (v10403 * v10397)
  t178 = (v10414 >> 0x3c)
  t179 = (v10423 >> 0x20)
  t180 = (v10425 >> (zext<64>(extract<7:0>(v10416)) & 0x3f))
  t181 = zext<?>(v10439)
  t182 = (v10432 ^ v10410)
  t183 = (v10458 * v10397)
  t184 = (v10471 ^ v10469)
  t185 = (v10473 * v10469)
  t186 = (v10484 >> 0x3c)
  t187 = (v10493 >> 0x20)
  t188 = (v10495 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
  t189 = (v10502 ^ v10480)
  t190 = (v10509 * v10469)
  t191 = (v10516 ^ v10465)
  t192 = (v10529 ^ v10527)
  t193 = (v10531 * v10527)
  t194 = (v10542 >> 0x3c)
  t195 = (v10551 >> 0x20)
  t196 = (v10553 >> (zext<64>(extract<7:0>(v10544)) & 0x3f))
  t197 = (v10567 ^ v10520)
  t198 = (v10560 ^ v10538)
  t199 = (v10576 * v10527)
  t200 = (v10583 ^ v10465)
  t201 = (v10594 ^ v10587)
  t202 = (v10160 * v10440)
  t203 = (v10629 - v10603)
  t204 = (v10596 | v10569)
  t205 = concat(extract<63:8>(v10656), ((v10661 == 1) ? 0x1 : 0x0))
  t206 = (v10667 ^ v10665)
  t207 = (v10671 * v10665)
  t208 = (v10682 >> 0x3c)
  t209 = (v10691 >> 0x20)
  t210 = (v10693 >> (zext<64>(extract<7:0>(v10684)) & 0x3f))
  t211 = concat(extract<63:8>(v10656), (((v10661 == 1) ? 0x1 : 0x0) & 0x1))
  t212 = (v10700 ^ v10678)
  t213 = (v10714 * v10665)
  t214 = (v10721 ^ v10465)
  t215 = concat(0x0, ((v10747 == 1) ? 0x1 : 0x0))
  t216 = (v10753 ^ v10751)
  t217 = (v10755 * v10751)
  t218 = (v10766 >> 0x3c)
  t219 = (v10775 >> 0x20)
  t220 = (v10777 >> (zext<64>(extract<7:0>(v10768)) & 0x3f))
  t221 = zext<?>(v10792)
  t222 = zext<?>(v10795)
  t223 = (v10784 ^ v10762)
  t224 = (v10814 * v10751)
  t225 = (v10821 ^ v10465)
  t226 = (v10652 + v10603)
  t227 = (v10851 - v10843)
  t228 = (v10861 + v10853)
  t229 = (v10863 * v10796)
  t230 = (v10871 + v10843)
  t231 = (v10885 ^ v10883)
  t232 = (v10887 * v10883)
  t233 = (v10898 >> 0x3c)
  t234 = (v10907 >> 0x20)
  t235 = (v10909 >> (zext<64>(extract<7:0>(v10900)) & 0x3f))
  t236 = (v10925 ^ v10923)
  t237 = (v10927 * v10923)
  t238 = (v10938 >> 0x3c)
  t239 = (v10947 >> 0x20)
  t240 = (v10949 >> (zext<64>(extract<7:0>(v10940)) & 0x3f))
  t241 = (v10916 ^ v10894)
  t242 = (v10963 * v10883)
  t243 = (v10956 ^ v10934)
  t244 = (v10974 * v10923)
  t245 = (v10970 ^ v10981)
  t246 = (v10992 ^ v10985)
  t247 = (v11003 ^ v11001)
  t248 = (v11005 * v11001)
  t249 = (v11016 >> 0x3c)
  t250 = (v11025 >> 0x20)
  t251 = (v11027 >> (zext<64>(extract<7:0>(v11018)) & 0x3f))
  t252 = (v11034 ^ v11012)
  t253 = (v11041 * v11001)
  t254 = (v11048 ^ v10981)
  t255 = (v11059 ^ v11052)
  t256 = (v11070 ^ v11068)
  t257 = (v11072 * v11068)
  t258 = (v11083 >> 0x3c)
  t259 = (v11092 >> 0x20)
  t260 = (v11094 >> (zext<64>(extract<7:0>(v11085)) & 0x3f))
  t261 = (v11061 | v10994)
  t262 = (v11101 ^ v11079)
  t263 = (v11115 * v11068)
  t264 = (v11122 ^ v10981)
  t265 = (v11133 ^ v11126)
  t266 = (v11155 - v10875)
  t267 = (v11135 | v11108)
  t268 = concat(0x0, ((v11194 == 1) ? 0x1 : 0x0))
  t269 = (v11200 ^ v11198)
  t270 = (v11202 * v11198)
  t271 = (v11213 >> 0x3c)
  t272 = (v11222 >> 0x20)
  t273 = (v11224 >> (zext<64>(extract<7:0>(v11215)) & 0x3f))
  t274 = zext<?>(v11253)
  t275 = (v11231 ^ v11209)
  t276 = (v11274 * v11198)
  t277 = (v11281 ^ v10981)
  t278 = (v11285 - v10875)
  t279 = (v11292 - v11178)
  t280 = (v11310 ^ v11308)
  t281 = (v11312 * v11308)
  t282 = (v11323 >> 0x3c)
  t283 = (v11332 >> 0x20)
  t284 = (v11334 >> (zext<64>(extract<7:0>(v11325)) & 0x3f))
  t285 = (v11348 + v11300)
  t286 = (v11341 ^ v11319)
  t287 = (v11358 * v11308)
  t288 = (v11371 ^ v11369)
  t289 = (v11373 * v11369)
  t290 = (v11384 >> 0x3c)
  t291 = (v11393 >> 0x20)
  t292 = (v11395 >> (zext<64>(extract<7:0>(v11386)) & 0x3f))
  t293 = (v11402 ^ v11380)
  t294 = (v11409 * v11369)
  t295 = (v11416 ^ v11365)
  t296 = (v11427 ^ v11420)
  t297 = (v11438 ^ v11436)
  t298 = (v11440 * v11436)
  t299 = (v11451 >> 0x3c)
  t300 = (v11460 >> 0x20)
  t301 = (v11462 >> (zext<64>(extract<7:0>(v11453)) & 0x3f))
  t302 = (v11469 ^ v11447)
  t303 = (v11476 * v11436)
  t304 = (v11483 ^ v11365)
  t305 = (v11496 ^ v11494)
  t306 = (v11498 * v11494)
  t307 = (v11509 >> 0x3c)
  t308 = (v11518 >> 0x20)
  t309 = (v11520 >> (zext<64>(extract<7:0>(v11511)) & 0x3f))
  t310 = (v11534 ^ v11487)
  t311 = (v11536 | v11429)
  t312 = (v11527 ^ v11505)
  t313 = (v11550 * v11494)
  t314 = (v11557 ^ v11365)
  t315 = (v11568 ^ v11561)
  t316 = (v11350 * v11261)
  t317 = (v11178 + v11577)
  t318 = (v11594 + v10875)
  t319 = (v11604 - v11596)
  t320 = (v11570 | v11543)
  t321 = concat(0x0, ((v11643 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v11647)
  t323 = (v11668 - v10049)
  t324 = (v11680 ^ v11678)
  t325 = (v11682 * v11678)
  t326 = (v11693 >> 0x3c)
  t327 = (v11702 >> 0x20)
  t328 = (v11704 >> (zext<64>(extract<7:0>(v11695)) & 0x3f))
  t329 = (v11670 * v11727)
  t330 = (v11734 + v11666)
  t331 = (v11711 ^ v11689)
  t332 = (v11746 * v11678)
  t333 = (v11753 ^ v11365)
  t334 = (v11757 - v10875)
  t335 = (v11764 - v11178)
  t336 = (v11772 - v11577)
  t337 = (v11780 - v11627)
  t338 = (v11796 + v11788)
  t339 = (v11596 + v8768)
  t340 = (v11806 + v11627)
  t341 = (v11822 + v11814)
  t342 = (v11798 * v11648)
  t343 = (v11824 + v11832)
  t344 = (v11844 - v11846)
  t345 = (v11856 | v10796)
  t346 = (v11876 | v11858)
  t347 = (v11896 * v11848)
  t348 = (v11846 + v11898)
  t349 = (v11910 | v11165)
  t350 = -(v11949)
  t351 = (v11953 * v11912)
  t352 = (v11949 + v11961)
  t353 = (v11965 - v11961)
  t354 = (v11961 + v11898)
  t355 = (v11997 - v11989)
  t356 = (v11973 + v12009)
  t357 = (v11999 - v12009)
  t358 = (v12021 * v11648)
  t359 = (v12029 + v12013)
  t360 = (v12076 | v12007)
  t361 = (v12129 & v12139)
  t362 = (v12118 >> 0x2a)
  t363 = zext<?>(v12173)
  t364 = zext<?>(v12189)
  t365 = zext<?>(v12213)
  t366 = (v12214 << 0x2a)
  t367 = (v12236 - v12229)
  t368 = (v12238 * v11727)
  t369 = (v12246 + v12229)
  t370 = (v12281 * v12273)
  t371 = (v12287 - v12283)
  t372 = (v12289 * v11912)
  t373 = (v12271 + v12283)
  t374 = (v12273 - v12283)
  t375 = (v12301 + v12297)
  t376 = (v12309 - v12297)
  t377 = (v12325 * v12078)
  t378 = (v12333 + v12317)
  t379 = (v12360 * v11727)
  t380 = (v12421 + v10825)
  t381 = (v12423 * v10796)
  t382 = (v12449 + v12431)
  t383 = (v12476 * v12478)
  t384 = (v12486 * v12478)
  t385 = (v12498 + v12494)
  t386 = (v12494 - v12508)
  t387 = (v12520 + v12512)
  t388 = (v12522 * v11254)
  t389 = (v12512 - v12530)
  t390 = (v12542 + v12534)
  t391 = (v12534 - v12552)
  t392 = (v12566 + v12564)
  t393 = (v12568 * v11648)
  t394 = (v12480 + v12435)
  t395 = (v12580 + v12508)
  t396 = (v12588 + v12530)
  t397 = (v12596 + v12552)
  t398 = (v12604 + v12576)
  t399 = (v12620 + v12612)
  t400 = (v12622 + v11836)
  t401 = zext<?>(v12718)
  t402 = (v12805 * v12803)
  t403 = (v12811 >> 0x20)
  t404 = (v12820 >> 0x3c)
  t405 = (v12813 >> (zext<64>(extract<7:0>(v12822)) & 0x3f))
  t406 = (v12829 ^ v12807)
  t407 = (v12838 * v12803)
  t408 = (v12845 ^ v12799)
  t409 = (v12801 << 0x30)
  t410 = (v12856 | v12694)
  t411 = (v12870 * v12849)
  t412 = -(v12872)
  t413 = (v12888 * v12849)
  t414 = (v12894 ^ v12799)
  t415 = (v12896 ^ v12890)
  t416 = (v12910 * v12849)
  t417 = (v12916 - v12912)
  t418 = extract<63:56>(v2048)
  t419 = extract<55:48>(v2048)
  t420 = extract<47:40>(v2048)
  t421 = extract<39:32>(v2048)
  t422 = extract<31:24>(v2048)
  t423 = extract<23:16>(v2048)
  t424 = extract<15:8>(v2048)
  t425 = extract<63:56>(v2050)
  t426 = extract<55:48>(v2050)
  t427 = extract<47:40>(v2050)
  t428 = extract<39:32>(v2050)
  t429 = extract<31:24>(v2050)
  t430 = extract<23:16>(v2050)
  t431 = extract<15:8>(v2050)
  t432 = extract<63:56>(v2054)
  t433 = extract<55:48>(v2054)
  t434 = extract<47:40>(v2054)
  t435 = extract<39:32>(v2054)
  t436 = extract<31:24>(v2054)
  t437 = extract<23:16>(v2054)
  t438 = extract<15:8>(v2054)
  t439 = extract<63:56>(v2058)
  t440 = extract<55:48>(v2058)
  t441 = extract<47:40>(v2058)
  t442 = extract<39:32>(v2058)
  t443 = extract<31:24>(v2058)
  t444 = extract<23:16>(v2058)
  t445 = extract<15:8>(v2058)
  t446 = extract<63:56>(v2056)
  t447 = extract<55:48>(v2056)
  t448 = extract<47:40>(v2056)
  t449 = extract<39:32>(v2056)
  t450 = extract<31:24>(v2056)
  t451 = extract<23:16>(v2056)
  t452 = extract<15:8>(v2056)
  t453 = extract<63:56>(v2051)
  t454 = extract<55:48>(v2051)
  t455 = extract<47:40>(v2051)
  t456 = extract<39:32>(v2051)
  t457 = extract<31:24>(v2051)
  t458 = extract<23:16>(v2051)
  t459 = extract<15:8>(v2051)
  t460 = extract<63:56>(v2053)
  t461 = extract<55:48>(v2053)
  t462 = extract<47:40>(v2053)
  t463 = extract<39:32>(v2053)
  t464 = extract<31:24>(v2053)
  t465 = extract<23:16>(v2053)
  t466 = extract<15:8>(v2053)
  t467 = extract<63:56>(v2055)
  t468 = extract<55:48>(v2055)
  t469 = extract<47:40>(v2055)
  t470 = extract<39:32>(v2055)
  t471 = extract<31:24>(v2055)
  t472 = extract<23:16>(v2055)
  t473 = extract<15:8>(v2055)
  t474 = extract<63:56>(v2057)
  t475 = extract<55:48>(v2057)
  t476 = extract<47:40>(v2057)
  t477 = extract<39:32>(v2057)
  t478 = extract<31:24>(v2057)
  t479 = extract<23:16>(v2057)
  t480 = extract<15:8>(v2057)
  t481 = extract<63:56>(v2403)
  t482 = extract<55:48>(v2403)
  t483 = extract<47:40>(v2403)
  t484 = extract<39:32>(v2403)
  t485 = extract<31:24>(v2403)
  t486 = extract<23:16>(v2403)
  t487 = extract<15:8>(v2403)
  t488 = extract<63:56>(v2059)
  t489 = extract<55:48>(v2059)
  t490 = extract<47:40>(v2059)
  t491 = extract<39:32>(v2059)
  t492 = extract<31:24>(v2059)
  t493 = extract<23:16>(v2059)
  t494 = extract<15:8>(v2059)
  t495 = extract<63:56>(v2049)
  t496 = extract<55:48>(v2049)
  t497 = extract<47:40>(v2049)
  t498 = extract<39:32>(v2049)
  t499 = extract<31:24>(v2049)
  t500 = extract<23:16>(v2049)
  t501 = extract<15:8>(v2049)
  t502 = extract<63:56>(v2818)
  t503 = extract<55:48>(v2818)
  t504 = extract<47:40>(v2818)
  t505 = extract<39:32>(v2818)
  t506 = extract<31:24>(v2818)
  t507 = extract<23:16>(v2818)
  t508 = extract<15:8>(v2818)
  t509 = extract<31:0>(v2932)
  t510 = extract<63:56>(v3011)
  t511 = extract<55:48>(v3011)
  t512 = extract<47:40>(v3011)
  t513 = extract<39:32>(v3011)
  t514 = extract<31:24>(v3011)
  t515 = extract<23:16>(v3011)
  t516 = extract<15:8>(v3011)
  t517 = extract<63:56>(v3026)
  t518 = extract<55:48>(v3026)
  t519 = extract<47:40>(v3026)
  t520 = extract<39:32>(v3026)
  t521 = extract<31:24>(v3026)
  t522 = extract<23:16>(v3026)
  t523 = extract<15:8>(v3026)
  t524 = extract<63:56>(v3039)
  t525 = extract<55:48>(v3039)
  t526 = extract<47:40>(v3039)
  t527 = extract<39:32>(v3039)
  t528 = extract<31:24>(v3039)
  t529 = extract<23:16>(v3039)
  t530 = extract<15:8>(v3039)
  t531 = extract<63:56>(v3065)
  t532 = extract<55:48>(v3065)
  t533 = extract<47:40>(v3065)
  t534 = extract<39:32>(v3065)
  t535 = extract<31:24>(v3065)
  t536 = extract<23:16>(v3065)
  t537 = extract<15:8>(v3065)
  t538 = extract<63:56>(v3091)
  t539 = extract<55:48>(v3091)
  t540 = extract<47:40>(v3091)
  t541 = extract<39:32>(v3091)
  t542 = extract<31:24>(v3091)
  t543 = extract<23:16>(v3091)
  t544 = extract<15:8>(v3091)
  t545 = extract<63:56>(v3104)
  t546 = extract<55:48>(v3104)
  t547 = extract<47:40>(v3104)
  t548 = extract<39:32>(v3104)
  t549 = extract<31:24>(v3104)
  t550 = extract<23:16>(v3104)
  t551 = extract<15:8>(v3104)
  t552 = extract<63:56>(v3117)
  t553 = extract<55:48>(v3117)
  t554 = extract<47:40>(v3117)
  t555 = extract<39:32>(v3117)
  t556 = extract<31:24>(v3117)
  t557 = extract<23:16>(v3117)
  t558 = extract<15:8>(v3117)
  t559 = extract<63:56>(v3130)
  t560 = extract<55:48>(v3130)
  t561 = extract<47:40>(v3130)
  t562 = extract<39:32>(v3130)
  t563 = extract<31:24>(v3130)
  t564 = extract<23:16>(v3130)
  t565 = extract<15:8>(v3130)
  t566 = extract<63:56>(v3143)
  t567 = extract<55:48>(v3143)
  t568 = extract<47:40>(v3143)
  t569 = extract<39:32>(v3143)
  t570 = extract<31:24>(v3143)
  t571 = extract<23:16>(v3143)
  t572 = extract<15:8>(v3143)
  t573 = extract<63:56>(v3182)
  t574 = extract<55:48>(v3182)
  t575 = extract<47:40>(v3182)
  t576 = extract<39:32>(v3182)
  t577 = extract<31:24>(v3182)
  t578 = extract<23:16>(v3182)
  t579 = extract<15:8>(v3182)
  t580 = extract<63:56>(v3644)
  t581 = extract<55:48>(v3644)
  t582 = extract<47:40>(v3644)
  t583 = extract<39:32>(v3644)
  t584 = extract<31:24>(v3644)
  t585 = extract<23:16>(v3644)
  t586 = extract<15:8>(v3644)
  t587 = ((v5896 == 0) ? 0x1 : 0x0)
  t588 = extract<63:56>(v5962)
  t589 = extract<55:48>(v5962)
  t590 = extract<47:40>(v5962)
  t591 = extract<39:32>(v5962)
  t592 = extract<31:24>(v5962)
  t593 = extract<23:16>(v5962)
  t594 = extract<15:8>(v5962)
  t595 = extract<63:56>(v6063)
  t596 = extract<55:48>(v6063)
  t597 = extract<47:40>(v6063)
  t598 = extract<39:32>(v6063)
  t599 = extract<31:24>(v6063)
  t600 = extract<23:16>(v6063)
  t601 = extract<15:8>(v6063)
  t602 = extract<63:56>(v6147)
  t603 = extract<55:48>(v6147)
  t604 = extract<47:40>(v6147)
  t605 = extract<39:32>(v6147)
  t606 = extract<31:24>(v6147)
  t607 = extract<23:16>(v6147)
  t608 = extract<15:8>(v6147)
  t609 = extract<63:56>(v6596)
  t610 = extract<55:48>(v6596)
  t611 = extract<47:40>(v6596)
  t612 = extract<39:32>(v6596)
  t613 = extract<31:24>(v6596)
  t614 = extract<23:16>(v6596)
  t615 = extract<15:8>(v6596)
  t616 = extract<63:56>(v6665)
  t617 = extract<55:48>(v6665)
  t618 = extract<47:40>(v6665)
  t619 = extract<39:32>(v6665)
  t620 = extract<31:24>(v6665)
  t621 = extract<23:16>(v6665)
  t622 = extract<15:8>(v6665)
  t623 = (0x6f823aba | extract<31:0>(v7132))
  t624 = extract<31:0>((v7128 + v7132))
  t625 = (v7142 - v7134)
  t626 = (v7142 & 0x3fffffff)
  t627 = (v7147 & 0x3fffffff)
  t628 = extract<31:0>((v7185 + v7203))
  t629 = (0x7fe12a19 | extract<31:0>(v7203))
  t630 = (0x2f823aba - v7167)
  t631 = (v7175 - v7167)
  t632 = (v7210 + extract<31:0>(v7236))
  t633 = (v7272 & 0x3fffffff)
  t634 = (v7272 - v7213)
  t635 = (v7291 - extract<31:0>(v7253))
  t636 = (0x3fffffff & v7300)
  t637 = (0x3fe12a19 - v7283)
  t638 = (extract<31:0>(v7203) + extract<31:0>(v7236))
  t639 = (v7364 & 0x3fffffff)
  t640 = (v7309 - v7283)
  t641 = (v7213 + extract<31:0>(v7253))
  t642 = -(v7406)
  t643 = (v7415 & 0x3fffffff)
  t644 = (((0x9 + extract<7:0>(v7338)) + (((((~(v7230) & ~(v7234)) == 1) ? 0x1 : 0x0) & ((v7378 == 1) ? 0x1 : 0x0)) | (((~(v7356) & ~(v7360)) == 1) ? 0x1 : 0x0))) - ((((((~(v7247) & ~(v7251)) == 1) ? 0x1 : 0x0) & ((v7429 == 1) ? 0x1 : 0x0)) | (((~(v7398) & ~(v7402)) == 1) ? 0x1 : 0x0)) + (0x9 | extract<7:0>(v7338))))
  t645 = zext<?>(v7488)
  t646 = extract<63:56>(v7522)
  t647 = extract<55:48>(v7522)
  t648 = extract<47:40>(v7522)
  t649 = extract<39:32>(v7522)
  t650 = extract<31:24>(v7522)
  t651 = extract<23:16>(v7522)
  t652 = extract<15:8>(v7522)
  t653 = extract<63:56>(v7951)
  t654 = extract<55:48>(v7951)
  t655 = extract<47:40>(v7951)
  t656 = extract<39:32>(v7951)
  t657 = extract<31:24>(v7951)
  t658 = extract<23:16>(v7951)
  t659 = extract<15:8>(v7951)
  t660 = extract<63:56>(v7964)
  t661 = extract<55:48>(v7964)
  t662 = extract<47:40>(v7964)
  t663 = extract<39:32>(v7964)
  t664 = extract<31:24>(v7964)
  t665 = extract<23:16>(v7964)
  t666 = extract<15:8>(v7964)
  t667 = extract<63:56>(v8001)
  t668 = extract<55:48>(v8001)
  t669 = extract<47:40>(v8001)
  t670 = extract<39:32>(v8001)
  t671 = extract<31:24>(v8001)
  t672 = extract<23:16>(v8001)
  t673 = extract<15:8>(v8001)
  t674 = extract<63:56>(v7674)
  t675 = extract<55:48>(v7674)
  t676 = extract<47:40>(v7674)
  t677 = extract<39:32>(v7674)
  t678 = extract<31:24>(v7674)
  t679 = extract<23:16>(v7674)
  t680 = extract<15:8>(v7674)
  t681 = extract<63:56>(v7854)
  t682 = extract<55:48>(v7854)
  t683 = extract<47:40>(v7854)
  t684 = extract<39:32>(v7854)
  t685 = extract<31:24>(v7854)
  t686 = extract<23:16>(v7854)
  t687 = extract<15:8>(v7854)
  t688 = extract<63:56>(v7907)
  t689 = extract<55:48>(v7907)
  t690 = extract<47:40>(v7907)
  t691 = extract<39:32>(v7907)
  t692 = extract<31:24>(v7907)
  t693 = extract<23:16>(v7907)
  t694 = extract<15:8>(v7907)
  t695 = ((((v5896 == 0) ? 0x1 : 0x0) | 0x1) | ((v7934 == 0) ? 0x1 : 0x0))
  t696 = zext<?>(v8076)
  t697 = (v8076 & v6468)
  t698 = zext<?>(v8089)
  t699 = extract<63:56>(v8104)
  t700 = extract<55:48>(v8104)
  t701 = extract<47:40>(v8104)
  t702 = extract<39:32>(v8104)
  t703 = extract<31:24>(v8104)
  t704 = extract<23:16>(v8104)
  t705 = extract<15:8>(v8104)
  t706 = (0x1 & v8077)
  t707 = extract<63:56>(v8223)
  t708 = extract<55:48>(v8223)
  t709 = extract<47:40>(v8223)
  t710 = extract<39:32>(v8223)
  t711 = extract<31:24>(v8223)
  t712 = extract<23:16>(v8223)
  t713 = extract<15:8>(v8223)
  t714 = extract<63:56>(v8215)
  t715 = extract<55:48>(v8215)
  t716 = extract<47:40>(v8215)
  t717 = extract<39:32>(v8215)
  t718 = extract<31:24>(v8215)
  t719 = extract<23:16>(v8215)
  t720 = extract<15:8>(v8215)
  t721 = extract<63:56>(v8372)
  t722 = extract<55:48>(v8372)
  t723 = extract<47:40>(v8372)
  t724 = extract<39:32>(v8372)
  t725 = extract<31:24>(v8372)
  t726 = extract<23:16>(v8372)
  t727 = extract<15:8>(v8372)
  t728 = extract<63:56>(v8741)
  t729 = extract<55:48>(v8741)
  t730 = extract<47:40>(v8741)
  t731 = extract<39:32>(v8741)
  t732 = extract<31:24>(v8741)
  t733 = extract<23:16>(v8741)
  t734 = extract<15:8>(v8741)
  t735 = extract<63:56>(v8781)
  t736 = extract<55:48>(v8781)
  t737 = extract<47:40>(v8781)
  t738 = extract<39:32>(v8781)
  t739 = extract<31:24>(v8781)
  t740 = extract<23:16>(v8781)
  t741 = extract<15:8>(v8781)
  t742 = extract<63:56>(v8948)
  t743 = extract<55:48>(v8948)
  t744 = extract<47:40>(v8948)
  t745 = extract<39:32>(v8948)
  t746 = extract<31:24>(v8948)
  t747 = extract<23:16>(v8948)
  t748 = extract<15:8>(v8948)
  t749 = extract<63:56>(v8961)
  t750 = extract<55:48>(v8961)
  t751 = extract<47:40>(v8961)
  t752 = extract<39:32>(v8961)
  t753 = extract<31:24>(v8961)
  t754 = extract<23:16>(v8961)
  t755 = extract<15:8>(v8961)
  t756 = extract<63:56>(v8989)
  t757 = extract<55:48>(v8989)
  t758 = extract<47:40>(v8989)
  t759 = extract<39:32>(v8989)
  t760 = extract<31:24>(v8989)
  t761 = extract<23:16>(v8989)
  t762 = extract<15:8>(v8989)
  t763 = extract<63:56>(v9004)
  t764 = extract<55:48>(v9004)
  t765 = extract<47:40>(v9004)
  t766 = extract<39:32>(v9004)
  t767 = extract<31:24>(v9004)
  t768 = extract<23:16>(v9004)
  t769 = extract<15:8>(v9004)
  t770 = extract<63:56>(v9017)
  t771 = extract<55:48>(v9017)
  t772 = extract<47:40>(v9017)
  t773 = extract<39:32>(v9017)
  t774 = extract<31:24>(v9017)
  t775 = extract<23:16>(v9017)
  t776 = extract<15:8>(v9017)
  t777 = extract<63:56>(v9030)
  t778 = extract<55:48>(v9030)
  t779 = extract<47:40>(v9030)
  t780 = extract<39:32>(v9030)
  t781 = extract<31:24>(v9030)
  t782 = extract<23:16>(v9030)
  t783 = extract<15:8>(v9030)
  t784 = (v10369 - v10376)
  t785 = (extract<31:0>(v10395) & extract<31:0>(v10316))
  t786 = extract<63:56>(v10440)
  t787 = extract<55:48>(v10440)
  t788 = extract<47:40>(v10440)
  t789 = extract<39:32>(v10440)
  t790 = extract<31:24>(v10439)
  t791 = extract<23:16>(v10439)
  t792 = extract<15:8>(v10439)
  t793 = (v10725 - v10732)
  t794 = (((v10661 == 1) ? 0x1 : 0x0) & 0x1)
  t795 = zext<?>(v10791)
  t796 = (extract<31:0>(v10749) & v10792)
  t797 = extract<63:56>(v10796)
  t798 = extract<55:48>(v10796)
  t799 = extract<47:40>(v10796)
  t800 = extract<39:32>(v10796)
  t801 = extract<31:24>(v10795)
  t802 = extract<23:16>(v10795)
  t803 = extract<15:8>(v10795)
  t804 = extract<63:56>(v10825)
  t805 = extract<55:48>(v10825)
  t806 = extract<47:40>(v10825)
  t807 = extract<39:32>(v10825)
  t808 = extract<31:24>(v10825)
  t809 = extract<23:16>(v10825)
  t810 = extract<15:8>(v10825)
  t811 = (extract<31:0>(v11196) & 0x1)
  t812 = extract<63:56>(v11254)
  t813 = extract<55:48>(v11254)
  t814 = extract<47:40>(v11254)
  t815 = extract<39:32>(v11254)
  t816 = extract<31:24>(v11253)
  t817 = extract<23:16>(v11253)
  t818 = extract<15:8>(v11253)
  t819 = (extract<31:0>(v11645) & 0x1)
  t820 = extract<63:56>(v11858)
  t821 = extract<55:48>(v11858)
  t822 = extract<47:40>(v11858)
  t823 = extract<39:32>(v11858)
  t824 = extract<31:24>(v11858)
  t825 = extract<23:16>(v11858)
  t826 = extract<15:8>(v11858)
  t827 = extract<63:56>(v11878)
  t828 = extract<55:48>(v11878)
  t829 = extract<47:40>(v11878)
  t830 = extract<39:32>(v11878)
  t831 = extract<31:24>(v11878)
  t832 = extract<23:16>(v11878)
  t833 = extract<15:8>(v11878)
  t834 = extract<63:56>(v11836)
  t835 = extract<55:48>(v11836)
  t836 = extract<47:40>(v11836)
  t837 = extract<39:32>(v11836)
  t838 = extract<31:24>(v11836)
  t839 = extract<23:16>(v11836)
  t840 = extract<15:8>(v11836)
  t841 = extract<63:56>(v12033)
  t842 = extract<55:48>(v12033)
  t843 = extract<47:40>(v12033)
  t844 = extract<39:32>(v12033)
  t845 = extract<31:24>(v12033)
  t846 = extract<23:16>(v12033)
  t847 = extract<15:8>(v12033)
  t848 = extract<63:56>(v11738)
  t849 = extract<55:48>(v11738)
  t850 = extract<47:40>(v11738)
  t851 = extract<39:32>(v11738)
  t852 = extract<31:24>(v11738)
  t853 = extract<23:16>(v11738)
  t854 = extract<15:8>(v11738)
  t855 = extract<31:0>(v12157)
  t856 = (extract<31:0>(v12157) + zext<?>(v12183))
  t857 = (v12189 - (v12173 + zext<?>(v12207)))
  t858 = extract<63:56>(v12250)
  t859 = extract<55:48>(v12250)
  t860 = extract<47:40>(v12250)
  t861 = extract<39:32>(v12250)
  t862 = extract<31:24>(v12250)
  t863 = extract<23:16>(v12250)
  t864 = extract<15:8>(v12250)
  t865 = extract<63:56>(v12337)
  t866 = extract<55:48>(v12337)
  t867 = extract<47:40>(v12337)
  t868 = extract<39:32>(v12337)
  t869 = extract<31:24>(v12337)
  t870 = extract<23:16>(v12337)
  t871 = extract<15:8>(v12337)
  t872 = extract<63:56>(v12372)
  t873 = extract<55:48>(v12372)
  t874 = extract<47:40>(v12372)
  t875 = extract<39:32>(v12372)
  t876 = extract<31:24>(v12372)
  t877 = extract<23:16>(v12372)
  t878 = extract<15:8>(v12372)
  t879 = extract<63:56>(v12457)
  t880 = extract<55:48>(v12457)
  t881 = extract<47:40>(v12457)
  t882 = extract<39:32>(v12457)
  t883 = extract<31:24>(v12457)
  t884 = extract<23:16>(v12457)
  t885 = extract<15:8>(v12457)
  t886 = concat(v8232, v8233, v8234, v8235, v8236, v8237, v8238, v8239, v8243, v8244, v8245, v8246, v8247, v8248, v8249, v8250)
  t887 = extract<63:56>(v12676)
  t888 = extract<55:48>(v12676)
  t889 = extract<47:40>(v12676)
  t890 = extract<39:32>(v12676)
  t891 = extract<31:24>(v12676)
  t892 = extract<23:16>(v12676)
  t893 = extract<15:8>(v12676)
  t894 = extract<63:56>(v12716)
  t895 = extract<55:48>(v12716)
  t896 = extract<47:40>(v12716)
  t897 = extract<39:32>(v12716)
  t898 = extract<31:24>(v12716)
  t899 = extract<23:16>(v12716)
  t900 = extract<15:8>(v12716)
  t901 = extract<63:56>(v12714)
  t902 = extract<55:48>(v12714)
  t903 = extract<47:40>(v12714)
  t904 = extract<39:32>(v12714)
  t905 = extract<31:24>(v12714)
  t906 = extract<23:16>(v12714)
  t907 = extract<15:8>(v12714)
  t908 = extract<7:0>(v12863)
  t909 = (0x2 * extract<7:0>(v12863))
  t910 = (0x3 * extract<7:0>(v12863))
  t911 = (0x4 * extract<7:0>(v12863))
  t912 = (0x5 * extract<7:0>(v12863))
  t913 = (0x6 * extract<7:0>(v12863))
  t914 = (0x7 * extract<7:0>(v12863))
  t915 = (0x8 * extract<7:0>(v12863))
  t916 = (0x9 * extract<7:0>(v12863))
  t917 = (0xa * extract<7:0>(v12863))
  t918 = (0xb * extract<7:0>(v12863))
  t919 = (0xc * extract<7:0>(v12863))
  t920 = (0xd * extract<7:0>(v12863))
  t921 = (0xe * extract<7:0>(v12863))
  t922 = (0xf * extract<7:0>(v12863))
  t923 = (0x10 * extract<7:0>(v12863))
  t924 = (0x11 * extract<7:0>(v12863))
  t925 = (0x12 * extract<7:0>(v12863))
  t926 = (0x13 * extract<7:0>(v12863))
  t927 = (0x14 * extract<7:0>(v12863))
  t928 = (0x15 * extract<7:0>(v12863))
  t929 = (0x16 * extract<7:0>(v12863))
  t930 = (0x17 * extract<7:0>(v12863))
  t931 = (0x18 * extract<7:0>(v12863))
  t932 = (0x19 * extract<7:0>(v12863))
  t933 = (0x1a * extract<7:0>(v12863))
  t934 = (0x1b * extract<7:0>(v12863))
  t935 = (0x1c * extract<7:0>(v12863))
  t936 = (0x1d * extract<7:0>(v12863))
  t937 = (0x1e * extract<7:0>(v12863))
  t938 = (0x1f * extract<7:0>(v12863))
  t939 = (0x20 * extract<7:0>(v12863))
  t940 = (0x21 * extract<7:0>(v12863))
  t941 = (0x22 * extract<7:0>(v12863))
  t942 = (0x23 * extract<7:0>(v12863))
  t943 = (0x24 * extract<7:0>(v12863))
  t944 = (0x25 * extract<7:0>(v12863))
  t945 = (0x26 * extract<7:0>(v12863))
  t946 = (0x27 * extract<7:0>(v12863))
  t947 = (0x28 * extract<7:0>(v12863))
  t948 = (0x29 * extract<7:0>(v12863))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414a91b5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142840efc: mov rbp, rsp
    rbp = v2783;

    // 0x142840f06: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142840f11: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142840f1a: mov r8, r12
    r8 = v2673;

    // 0x142840f1d: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x142840f56: mov rdi, rsi
    rdi = v2875;

    // 0x142840f77: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x142840f8c: setb bl
    rbx = t1;

    // 0x142840f9c: mov rax, rcx
    rax = v2940;

    // 0x142840faf: mov eax, ebx
    rax = t2;

    // 0x142840fb1: or al, dil
    rax = t3;

    // 0x142840fb7: imul rsi, rdi
    rsi = v2960;

    // 0x142840fc8: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x142840fd4: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x142840fdc: mov r13, qword ptr [r8 + 0x88]
    r13 = v2058;

    // 0x142840fea: mov rsi, qword ptr [r8 + 0xc0]
    rsi = v2390;

    // 0x142840ff5: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x142841000: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x14284100b: mov r14, qword ptr [r8 + 0xf8]
    r14 = v2053;

    // 0x142841019: mov rbx, qword ptr [r8 + 0x100]
    rbx = v2055;

    // 0x142841027: mov r11, qword ptr [r8 + 0x120]
    r11 = v2057;

    // 0x142841035: mov rsi, qword ptr [r8 + 0x150]
    rsi = v2403;

    // 0x142841043: mov r10, qword ptr [r8 + 0x158]
    r10 = v2059;

    // 0x14284106d: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x14284107b: mov rsi, qword ptr [r8 + 0x198]
    rsi = v2729;

    // 0x1428410a4: mov rsi, rcx
    rsi = v2940;

    // 0x1428410b7: imul r8, rdi
    r8 = v3242;

    // 0x1428410dc: mov rsi, rcx
    rsi = v2940;

    // 0x1428410ef: imul r8, rdi
    r8 = v3304;

    // 0x142841114: mov rsi, rcx
    rsi = v2940;

    // 0x142841127: imul r8, rdi
    r8 = v3366;

    // 0x14284114c: mov rdx, rcx
    rdx = v2940;

    // 0x14284115f: imul rsi, rdi
    rsi = v3428;

    // 0x142841184: mov rdx, rcx
    rdx = v2940;

    // 0x142841197: imul rsi, rdi
    rsi = v3490;

    // 0x1428411bc: mov rdx, rcx
    rdx = v2940;

    // 0x1428411cf: imul rsi, rdi
    rsi = v3552;

    // 0x1428411f4: mov rdx, rcx
    rdx = v2940;

    // 0x142841207: imul rsi, rdi
    rsi = v3614;

    // 0x14284121b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3130;

    // 0x142841233: mov rax, rcx
    rax = v2940;

    // 0x142841270: imul rsi, rdi
    rsi = v3678;

    // 0x14284128c: mov r10, qword ptr [rbp - 0x20]
    r10 = v3052;

    // 0x1428412a3: imul r8, rdi
    r8 = v3769;

    // 0x1428412c8: mov rdx, rcx
    rdx = v2940;

    // 0x1428412db: imul rsi, rdi
    rsi = v3831;

    // 0x14284134c: mov rdx, rcx
    rdx = v2940;

    // 0x14284137c: imul rbx, rdi
    rbx = v3996;

    // 0x142841380: imul rdx, rdi
    rdx = v4023;

    // 0x1428413a8: mov rsi, r10
    rsi = v3749;

    // 0x1428413cf: mov rdi, r12
    rdi = v4117;

    // 0x1428413df: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3078;

    // 0x1428413e3: mov r15, rdx
    r15 = v4137;

    // 0x1428413e6: xor r15, r9
    r15 = v4135;

    // 0x1428413ed: mov rcx, r15
    rcx = v4148;

    // 0x1428413f4: mov rsi, r15
    rsi = v4148;

    // 0x14284141c: mov r9, rdx
    r9 = v4137;

    // 0x14284141f: xor r9, rdi
    r9 = v4198;

    // 0x142841426: mov rcx, r9
    rcx = v4209;

    // 0x14284142d: mov r8, r9
    r8 = v4209;

    // 0x142841458: mov r9, rdx
    r9 = v4137;

    // 0x14284145b: xor r9, rsi
    r9 = v4265;

    // 0x142841462: mov rcx, r9
    rcx = v4276;

    // 0x142841469: mov r13, r9
    r13 = v4276;

    // 0x142841498: mov r15, qword ptr [rbp - 0x58]
    r15 = v2920;

    // 0x1428414ac: or rcx, rdi
    rcx = v4258;

    // 0x1428414c7: xor rdx, rsi
    rdx = v4418;

    // 0x1428414ce: mov rcx, rdx
    rcx = v4427;

    // 0x1428414d5: mov r9, rdx
    r9 = v4427;

    // 0x1428414e9: mov rax, qword ptr [rbp - 0xb8]
    rax = v4087;

    // 0x142841517: mov rax, qword ptr [rbp - 0x20]
    rax = v3052;

    // 0x14284151b: mov rsi, rax
    rsi = v4517;

    // 0x14284153d: imul r14, rdi
    r14 = v4179;

    // 0x142841541: mov r10, rdi
    r10 = v4551;

    // 0x142841551: mov r14, qword ptr [rbp - 0x88]
    r14 = v2833;

    // 0x14284157b: imul r9, r10
    r9 = v4593;

    // 0x14284157f: mov r8, r10
    r8 = v4562;

    // 0x142841596: mov r9, r15
    r9 = v4345;

    // 0x1428415d6: imul r10, r8
    r10 = v4710;

    // 0x1428415dd: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2875;

    // 0x1428415e8: mov rcx, qword ptr [rcx + r13]
    rcx = v4458;

    // 0x1428415f7: mov rcx, qword ptr [rdx + r13]
    rcx = v4458;

    // 0x142841607: add r13, rsi
    r13 = v4521;

    // 0x142841611: sub rdi, rsi
    rdi = v4730;

    // 0x142841621: mov r10, rcx
    r10 = v4807;

    // 0x142841631: mov rdx, rax
    rdx = v4517;

    // 0x142841648: mov r15, qword ptr [rbp - 0x40]
    r15 = v3078;

    // 0x14284164c: mov rdi, r15
    rdi = v4854;

    // 0x14284164f: xor rdi, rsi
    rdi = v4852;

    // 0x142841656: mov rcx, rdi
    rcx = v4865;

    // 0x14284165d: mov rax, rdi
    rax = v4865;

    // 0x142841685: mov rsi, r15
    rsi = v4854;

    // 0x142841688: xor rsi, rdx
    rsi = v4915;

    // 0x14284168f: mov rcx, rsi
    rcx = v4926;

    // 0x142841696: mov rdi, rsi
    rdi = v4926;

    // 0x1428416a3: mov r9, rdi
    r9 = v4955;

    // 0x1428416b0: mov r8, r15
    r8 = v4854;

    // 0x1428416b3: xor r8, rdi
    r8 = v4964;

    // 0x1428416ba: mov rcx, r8
    rcx = v4975;

    // 0x1428416c1: mov rsi, r8
    rsi = v4975;

    // 0x1428416e3: mov rdi, r15
    rdi = v4854;

    // 0x1428416e6: xor rdi, rdx
    rdi = v5026;

    // 0x1428416ed: mov rcx, rdi
    rcx = v5037;

    // 0x1428416f4: mov r8, rdi
    r8 = v5037;

    // 0x142841731: mov r13, rbx
    r13 = v4738;

    // 0x142841734: add r11, qword ptr [rbp - 0xa8]
    r11 = v4355;

    // 0x14284176b: mov rdi, r15
    rdi = v4854;

    // 0x14284176e: xor rdi, rsi
    rdi = v5186;

    // 0x142841775: mov rcx, rdi
    rcx = v5197;

    // 0x14284177c: mov r9, rdi
    r9 = v5197;

    // 0x1428417ce: mov rdi, r15
    rdi = v4854;

    // 0x1428417d1: xor rdi, rsi
    rdi = v5299;

    // 0x1428417d8: mov rcx, rdi
    rcx = v5310;

    // 0x1428417df: mov rdx, rdi
    rdx = v5310;

    // 0x1428417fa: mov rdi, r15
    rdi = v4854;

    // 0x1428417fd: xor rdi, rsi
    rdi = v5350;

    // 0x142841804: mov rcx, rdi
    rcx = v5361;

    // 0x14284180b: mov r10, rdi
    r10 = v5361;

    // 0x142841829: mov rdi, r15
    rdi = v4854;

    // 0x14284182c: xor rdi, rsi
    rdi = v5408;

    // 0x142841833: mov rcx, rdi
    rcx = v5419;

    // 0x14284183a: mov r9, rdi
    r9 = v5419;

    // 0x142841875: mov rdi, r15
    rdi = v4854;

    // 0x142841878: xor rdi, rdx
    rdi = v5491;

    // 0x14284187f: mov rcx, rdi
    rcx = v5502;

    // 0x142841886: mov r9, rdi
    r9 = v5502;

    // 0x1428418a7: mov r12, r14
    r12 = v4574;

    // 0x1428418c6: sub rdx, r8
    rdx = v5589;

    // 0x1428418da: mov r9, rcx
    r9 = v5614;

    // 0x1428418eb: mov rsi, r15
    rsi = v4854;

    // 0x1428418ee: xor rsi, rax
    rsi = v5634;

    // 0x1428418f5: mov rcx, rsi
    rcx = v5645;

    // 0x1428418fc: mov rdi, rsi
    rdi = v5645;

    // 0x142841910: add rdx, r8
    rdx = v5276;

    // 0x142841913: sub rdi, rdx
    rdi = v5685;

    // 0x142841927: add r11, rdx
    r11 = v5692;

    // 0x142841934: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3182;

    // 0x14284193b: mov rdx, r8
    rdx = v5732;

    // 0x14284193e: xor rdx, rax
    rdx = t4;

    // 0x142841941: imul rdx, rax
    rdx = t5;

    // 0x142841945: mov rcx, rdx
    rcx = v5743;

    // 0x142841948: shr rcx, 0x3c
    rcx = t6;

    // 0x14284194c: mov r14, rdx
    r14 = v5743;

    // 0x14284194f: shr r14, 0x20
    r14 = t7;

    // 0x142841953: shr r14, cl
    r14 = t8;

    // 0x142841960: mov rdi, r8
    rdi = v5732;

    // 0x142841963: mov r10, r8
    r10 = v5732;

    // 0x142841966: xor rdi, rsi
    rdi = t9;

    // 0x142841969: imul rdi, rsi
    rdi = t10;

    // 0x14284196d: mov rcx, rdi
    rcx = v5785;

    // 0x142841970: shr rcx, 0x3c
    rcx = t11;

    // 0x142841974: mov r8, rdi
    r8 = v5785;

    // 0x142841977: shr r8, 0x20
    r8 = t12;

    // 0x14284197b: shr r8, cl
    r8 = t13;

    // 0x14284197e: xor r14, rdx
    r14 = t14;

    // 0x142841981: imul r14, rax
    r14 = t15;

    // 0x142841985: xor r8, rdi
    r8 = t16;

    // 0x142841988: imul r8, rsi
    r8 = t17;

    // 0x14284198f: mov r9, qword ptr [rbp - 0x18]
    r9 = v2907;

    // 0x1428419a0: sub rax, r11
    rax = v5847;

    // 0x1428419b4: xor r8, r14
    r8 = t18;

    // 0x1428419c1: xor rdx, r8
    rdx = t19;

    // 0x1428419d2: mov rdi, r10
    rdi = v5776;

    // 0x1428419d5: xor rdi, rsi
    rdi = t20;

    // 0x1428419d8: imul rdi, rsi
    rdi = t21;

    // 0x1428419dc: mov rcx, rdi
    rcx = v5913;

    // 0x1428419df: shr rcx, 0x3c
    rcx = t22;

    // 0x1428419e3: mov r8, rdi
    r8 = v5913;

    // 0x1428419e6: shr r8, 0x20
    r8 = t23;

    // 0x1428419ea: shr r8, cl
    r8 = t24;

    // 0x1428419ed: xor r8, rdi
    r8 = t25;

    // 0x1428419f0: imul r8, rsi
    r8 = t26;

    // 0x1428419f4: xor r8, r14
    r8 = t27;

    // 0x142841a01: xor rcx, r8
    rcx = t28;

    // 0x142841a0b: or rdx, rcx
    rdx = t29;

    // 0x142841a0e: sete dl
    rdx = t30;

    // 0x142841a11: and dl, r9b
    rdx = t31;

    // 0x142841a1e: mov rdi, r10
    rdi = v5776;

    // 0x142841a21: xor rdi, rsi
    rdi = t32;

    // 0x142841a24: imul rdi, rsi
    rdi = t33;

    // 0x142841a28: mov rcx, rdi
    rcx = v6007;

    // 0x142841a2b: shr rcx, 0x3c
    rcx = t34;

    // 0x142841a2f: mov r8, rdi
    r8 = v6007;

    // 0x142841a32: shr r8, 0x20
    r8 = t35;

    // 0x142841a36: shr r8, cl
    r8 = t36;

    // 0x142841a39: xor r8, rdi
    r8 = t37;

    // 0x142841a3c: imul r8, rsi
    r8 = t38;

    // 0x142841a40: xor r8, r14
    r8 = t39;

    // 0x142841a4f: xor rsi, r8
    rsi = t40;

    // 0x142841a59: sete cl
    rcx = t41;

    // 0x142841a5c: mov r8, rcx
    r8 = v6081;

    // 0x142841a69: mov rdi, r10
    rdi = v5776;

    // 0x142841a6c: xor rdi, rsi
    rdi = t42;

    // 0x142841a6f: imul rdi, rsi
    rdi = t43;

    // 0x142841a73: mov rcx, rdi
    rcx = v6096;

    // 0x142841a76: shr rcx, 0x3c
    rcx = t44;

    // 0x142841a7a: mov r9, rdi
    r9 = v6096;

    // 0x142841a7d: shr r9, 0x20
    r9 = t45;

    // 0x142841a81: shr r9, cl
    r9 = t46;

    // 0x142841a8a: mov r10, r8
    r10 = v6127;

    // 0x142841a8d: xor r9, rdi
    r9 = t47;

    // 0x142841a90: imul r9, rsi
    r9 = t48;

    // 0x142841a94: xor r9, r14
    r9 = t49;

    // 0x142841a9e: mov rdx, r9
    rdx = v6147;

    // 0x142841aa1: sub rdx, r11
    rdx = v6165;

    // 0x142841aa4: sub rdx, rax
    rdx = v6167;

    // 0x142841ab1: mov rdi, r15
    rdi = v4854;

    // 0x142841ab4: xor rdi, rsi
    rdi = v6183;

    // 0x142841abb: mov rcx, rdi
    rcx = v6194;

    // 0x142841ac2: mov r8, rdi
    r8 = v6194;

    // 0x142841ad6: add rcx, rdx
    rcx = t50;

    // 0x142841af0: add rdx, r11
    rdx = v5722;

    // 0x142841af3: mov rsi, r8
    rsi = v6244;

    // 0x142841af6: sub rsi, r11
    rsi = v6276;

    // 0x142841af9: sub rsi, rax
    rsi = v6278;

    // 0x142841afc: sub rsi, rcx
    rsi = v6286;

    // 0x142841b02: mov rdi, r13
    rdi = v5121;

    // 0x142841b12: sub rcx, rdx
    rcx = v6313;

    // 0x142841b1c: mov r11, rax
    r11 = v6323;

    // 0x142841b23: sub rsi, rcx
    rsi = v6294;

    // 0x142841b33: add rdx, qword ptr [rbp - 0xc8]
    rdx = v2805;

    // 0x142841b3a: add rdx, rcx
    rdx = v6360;

    // 0x142841b4a: mov r13, qword ptr [rbp - 0x50]
    r13 = v4562;

    // 0x142841b55: add rcx, rax
    rcx = v6378;

    // 0x142841b6c: mov r9, qword ptr [rbp - 0x68]
    r9 = v2818;

    // 0x142841b70: mov rax, r9
    rax = v6427;

    // 0x142841b73: sub rax, rdx
    rax = t51;

    // 0x142841b80: add rax, rsi
    rax = t52;

    // 0x142841b9c: mov rdi, r10
    rdi = v6134;

    // 0x142841b9f: mov r14, r10
    r14 = v6134;

    // 0x142841ba2: or rdi, rcx
    rdi = v6471;

    // 0x142841bae: mov r8, qword ptr [rbp - 0x98]
    r8 = v4744;

    // 0x142841bb8: imul rdi, rax
    rdi = v6441;

    // 0x142841bbc: add rdx, rdi
    rdx = t53;

    // 0x142841bbf: sub r8, rdx
    r8 = t54;

    // 0x142841bc2: add r8, rsi
    r8 = t55;

    // 0x142841bc5: sub rax, rdi
    rax = t56;

    // 0x142841bcc: sub rax, r8
    rax = v6554;

    // 0x142841bcf: add r8, rdx
    r8 = v6530;

    // 0x142841bdc: add rcx, r8
    rcx = t57;

    // 0x142841be3: add rcx, rax
    rcx = v6584;

    // 0x142841bf0: mov rax, qword ptr [rbp - 0x60]
    rax = v3011;

    // 0x142841bf4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3026;

    // 0x142841bf8: sub rax, rcx
    rax = t58;

    // 0x142841c01: or rdx, r13
    rdx = v6636;

    // 0x142841c08: imul rax, rdx
    rax = v6626;

    // 0x142841c0c: add rax, rcx
    rax = t59;

    // 0x142841c13: mov rax, r15
    rax = v4854;

    // 0x142841c34: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5614;

    // 0x142841c38: or rdx, qword ptr [rbp - 0xd0]
    rdx = v5571;

    // 0x142841c43: mov r10, qword ptr [rbp - 0x128]
    r10 = v3039;

    // 0x142841c4a: add r10, rbx
    r10 = v6720;

    // 0x142841c4d: or rdx, qword ptr [rbp - 0xb0]
    rdx = v5258;

    // 0x142841c58: mov rcx, r14
    rcx = v6491;

    // 0x142841c5b: mov r15, r14
    r15 = v6491;

    // 0x142841c62: mov r14, qword ptr [rbp - 0x48]
    r14 = v5865;

    // 0x142841c66: or rcx, r14
    rcx = v6756;

    // 0x142841c69: sub rbx, rdx
    rbx = v6696;

    // 0x142841c6c: add r9, rbx
    r9 = v6427;

    // 0x142841c73: add r11, rdx
    r11 = v6737;

    // 0x142841c76: add rdx, r9
    rdx = v6781;

    // 0x142841c83: mov r8, rax
    r8 = v6684;

    // 0x142841c86: xor r8, rdi
    r8 = v6801;

    // 0x142841c8d: mov rcx, r8
    rcx = v6812;

    // 0x142841c94: mov rsi, r8
    rsi = v6812;

    // 0x142841c9e: sub r10, rdx
    r10 = v6722;

    // 0x142841cb2: xor rax, rdx
    rax = v6860;

    // 0x142841cb9: mov rcx, rax
    rcx = v6869;

    // 0x142841cc0: mov r8, rax
    r8 = v6869;

    // 0x142841cef: add rdx, rbx
    rdx = v6927;

    // 0x142841cf2: mov rcx, r10
    rcx = v6841;

    // 0x142841cf5: mov r8, qword ptr [rbp - 0x18]
    r8 = v6323;

    // 0x142841cfd: sub rdx, rcx
    rdx = v6931;

    // 0x142841d00: mov rdi, rcx
    rdi = v6943;

    // 0x142841d03: mov rsi, r9
    rsi = v6781;

    // 0x142841d06: sub rdx, r9
    rdx = v6947;

    // 0x142841d16: add rsi, r11
    rsi = v6785;

    // 0x142841d19: add rsi, rdi
    rsi = v6955;

    // 0x142841d24: add rsi, rcx
    rsi = v7004;

    // 0x142841d35: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2920;

    // 0x142841d5b: sub rax, rcx
    rax = v7051;

    // 0x142841d6f: add r11, rcx
    r11 = v7045;

    // 0x142841d72: or r13, r8
    r13 = v6941;

    // 0x142841d79: lea rax, [r11 + rdx]
    rax = v7029;

    // 0x142841d84: add r11, rax
    r11 = v7106;

    // 0x142841d87: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4744;

    // 0x142841d90: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3130;

    // 0x142841d97: or eax, r10d
    rax = t60;

    // 0x142841d9a: lea r8d, [rsi + r10]
    r8 = t61;

    // 0x142841d9e: mov edi, r8d
    rdi = t61;

    // 0x142841da1: sub r8d, eax
    r8 = t62;

    // 0x142841dad: and edi, edx
    rdi = t63;

    // 0x142841daf: and r8d, edx
    r8 = t64;

    // 0x142841db2: mov r15, rsi
    r15 = v7128;

    // 0x142841dbf: mov r13, r10
    r13 = v7132;

    // 0x142841dc2: shr r13, 0x1e
    r13 = t65;

    // 0x142841dc6: lea ebx, [r15 + r13]
    rbx = t66;

    // 0x142841dca: or r15d, r13d
    r15 = t67;

    // 0x142841dd1: seta cl
    rcx = t68;

    // 0x142841dd9: seta al
    rax = t69;

    // 0x142841ddc: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4778;

    // 0x142841de3: mov r12, qword ptr [rbp - 0x118]
    r12 = v5102;

    // 0x142841dea: mov r14, qword ptr [rbp - 0x110]
    r14 = v5123;

    // 0x142841df5: add ebx, ecx
    rbx = t70;

    // 0x142841df7: mov edi, ebx
    rdi = t70;

    // 0x142841df9: and edi, edx
    rdi = t71;

    // 0x142841dfb: sub ebx, r15d
    rbx = t72;

    // 0x142841dfe: sub ebx, eax
    rbx = t73;

    // 0x142841e00: and edx, ebx
    rdx = t74;

    // 0x142841e02: shl rbx, 0x1e
    rbx = t75;

    // 0x142841e06: or r8, rbx
    r8 = t76;

    // 0x142841e0d: shr r10, 0x3c
    r10 = t77;

    // 0x142841e13: or bl, r10b
    rbx = t78;

    // 0x142841e19: seta r9b
    r9 = t79;

    // 0x142841e1d: add r13d, ecx
    r13 = t80;

    // 0x142841e27: sete r13b
    r13 = t81;

    // 0x142841e2b: and cl, r13b
    rcx = t82;

    // 0x142841e2e: or cl, r9b
    rcx = t83;

    // 0x142841e33: seta dl
    rdx = t84;

    // 0x142841e36: add r15d, eax
    r15 = t85;

    // 0x142841e39: neg r15d
    r15 = t86;

    // 0x142841e43: sete dil
    rdi = t87;

    // 0x142841e47: add sil, r10b
    rsi = t88;

    // 0x142841e4a: add sil, cl
    rsi = t89;

    // 0x142841e4d: and al, dil
    rax = t90;

    // 0x142841e50: or al, dl
    rax = t91;

    // 0x142841e52: add al, bl
    rax = t92;

    // 0x142841e54: sub sil, al
    rsi = t93;

    // 0x142841e61: and rax, r8
    rax = t94;

    // 0x142841e64: movzx ecx, sil
    rcx = t95;

    // 0x142841e68: shl rcx, 0x3c
    rcx = t96;

    // 0x142841e6c: or rax, rcx
    rax = t97;

    // 0x142841e6f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3065;

    // 0x142841e73: sub rcx, rax
    rcx = t98;

    // 0x142841e76: mov r14, qword ptr [rbp - 0x38]
    r14 = v6643;

    // 0x142841e7a: imul rcx, r14
    rcx = v7508;

    // 0x142841e7e: add rcx, rax
    rcx = t99;

    // 0x142841e94: mov r8, qword ptr [rbp - 0x40]
    r8 = v3078;

    // 0x142841e98: sub rax, r8
    rax = v7543;

    // 0x142841ea8: mov r13, qword ptr [rbp - 0x48]
    r13 = v5865;

    // 0x142841eb0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4087;

    // 0x142841eb7: sub r9, r8
    r9 = v7573;

    // 0x142841eba: sub r9, rcx
    r9 = v7575;

    // 0x142841ebd: mov r12, qword ptr [rbp - 0x80]
    r12 = v6491;

    // 0x142841ec5: add r9, rcx
    r9 = v7569;

    // 0x142841ecf: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7088;

    // 0x142841ed7: add r9, rax
    r9 = v7605;

    // 0x142841ee4: mov r10, qword ptr [rbp - 0x88]
    r10 = v2833;

    // 0x142841eee: mov rax, qword ptr [rbp - 0x148]
    rax = v3091;

    // 0x142841ef5: sub rax, rcx
    rax = t100;

    // 0x142841f02: add rdx, rax
    rdx = t101;

    // 0x142841f12: imul rdx, r14
    rdx = v7652;

    // 0x142841f16: add rax, rdx
    rax = t102;

    // 0x142841f28: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3195;

    // 0x142841f2f: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3104;

    // 0x142841f36: sub rsi, rbx
    rsi = t103;

    // 0x142841f3e: lea rcx, [rbx + rsi]
    rcx = v7690;

    // 0x142841f42: sub rdx, rcx
    rdx = t104;

    // 0x142841f4f: add r15, rdx
    r15 = t105;

    // 0x142841f52: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4355;

    // 0x142841f59: sub rdx, rbx
    rdx = t106;

    // 0x142841f60: sub rdx, r15
    rdx = v7726;

    // 0x142841f63: sub rdx, rsi
    rdx = v7738;

    // 0x142841f66: mov rbx, rdx
    rbx = v7746;

    // 0x142841f69: mov rdx, r8
    rdx = v7547;

    // 0x142841f6c: sub rdx, rcx
    rdx = t107;

    // 0x142841f6f: sub rdx, r15
    rdx = v7758;

    // 0x142841f72: add rsi, r15
    rsi = v7734;

    // 0x142841f75: add r15, rcx
    r15 = v7704;

    // 0x142841f7c: sub rdx, rbx
    rdx = v7766;

    // 0x142841f7f: add rsi, rbx
    rsi = v7790;

    // 0x142841f82: add r15, rbx
    r15 = v7782;

    // 0x142841f85: mov r12, qword ptr [rbp - 0x18]
    r12 = v6323;

    // 0x142841f8d: add rsi, rdx
    rsi = v7820;

    // 0x142841f90: add r15, rdx
    r15 = v7810;

    // 0x142841f96: mov r13, qword ptr [rbp - 0x50]
    r13 = v6388;

    // 0x142841f9e: add r15, rsi
    r15 = v7832;

    // 0x142841fae: mov rbx, r10
    rbx = v7631;

    // 0x142841fb1: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3117;

    // 0x142841fb8: sub rsi, rcx
    rsi = t108;

    // 0x142841fc5: add rdx, rsi
    rdx = t109;

    // 0x142841fc8: imul rdx, r14
    rdx = v7885;

    // 0x142841fd9: add rsi, rdx
    rsi = t110;

    // 0x142841fdc: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3143;

    // 0x142841fe3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3182;

    // 0x142841fea: sub rdx, r10
    rdx = t111;

    // 0x142841fed: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6063;

    // 0x142841ff4: or rcx, qword ptr [rbp - 0x100]
    rcx = t112;

    // 0x142841ffb: mov r8, qword ptr [rbp - 0x180]
    r8 = v2831;

    // 0x142842002: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6399;

    // 0x14284200c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6596;

    // 0x142842017: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6665;

    // 0x14284201f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7008;

    // 0x142842031: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7522;

    // 0x142842058: setne al
    rax = t113;

    // 0x14284205b: mov cl, byte ptr [rbp - 2]
    rcx = t114;

    // 0x14284205e: or cl, byte ptr [rbp - 1]
    rcx = t115;

    // 0x142842061: or cl, al
    rcx = t116;

    // 0x142842063: movzx eax, cl
    rax = t117;

    // 0x142842066: mov ecx, eax
    rcx = t117;

    // 0x142842068: and cl, byte ptr [rbp - 0xe8]
    rcx = t118;

    // 0x14284206e: movzx ecx, cl
    rcx = t119;

    // 0x142842071: or rcx, rdi
    rcx = v8091;

    // 0x142842074: imul rcx, rdx
    rcx = t120;

    // 0x142842078: add rcx, r10
    rcx = t121;

    // 0x14284207b: mov r9, r10
    r9 = v7917;

    // 0x142842085: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3169;

    // 0x14284209d: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3156;

    // 0x1428420c8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6471;

    // 0x1428420cf: and r10d, eax
    r10 = t122;

    // 0x1428420d2: or r10d, edx
    r10 = t122;

    // 0x1428420d9: imul rcx, r10
    rcx = t123;

    // 0x1428420dd: add rcx, qword ptr [rbp - 0x150]
    rcx = t124;

    // 0x1428420e4: adc rsi, qword ptr [rbp - 0x158]
    rsi = t125;

    // 0x142842110: mov rdx, r9
    rdx = v8112;

    // 0x142842113: sub rcx, r9
    rcx = t126;

    // 0x142842116: mov r10, qword ptr [rbp - 0x48]
    r10 = v5865;

    // 0x14284211e: add rdx, rcx
    rdx = v8264;

    // 0x142842121: sub rax, rdx
    rax = t127;

    // 0x142842124: mov rsi, rdx
    rsi = v8280;

    // 0x142842131: add rdx, rax
    rdx = t128;

    // 0x142842134: mov r11, qword ptr [rbp - 0x80]
    r11 = v6491;

    // 0x14284213c: add rsi, rdx
    rsi = v8296;

    // 0x14284213f: add rdx, rcx
    rdx = v8276;

    // 0x142842142: mov rax, qword ptr [rbp - 0x138]
    rax = v4761;

    // 0x142842149: sub rax, rsi
    rax = t129;

    // 0x142842150: add rsi, rax
    rsi = v8314;

    // 0x142842153: add rdx, rax
    rdx = v8340;

    // 0x14284215d: add rdx, rsi
    rdx = v8344;

    // 0x142842178: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5258;

    // 0x14284218d: sub rcx, rax
    rcx = v8407;

    // 0x142842194: add rcx, rax
    rcx = v8403;

    // 0x142842197: mov rdx, qword ptr [rbp - 0x108]
    rdx = v6147;

    // 0x14284219e: sub rdx, rcx
    rdx = v8429;

    // 0x1428421ab: add rax, rdx
    rax = t130;

    // 0x1428421b2: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x1428421b9: lea rdx, [rax + rdi]
    rdx = v8453;

    // 0x1428421bd: add rdx, rcx
    rdx = v8455;

    // 0x1428421cd: add rcx, rdi
    rcx = v8453;

    // 0x1428421d0: add rcx, rax
    rcx = v8475;

    // 0x1428421e4: add rax, rsi
    rax = v8493;

    // 0x142842206: mov rdi, r9
    rdi = v8401;

    // 0x142842209: mov rax, r9
    rax = v8401;

    // 0x142842224: add rcx, rdi
    rcx = v8563;

    // 0x14284223a: sub rdi, rcx
    rdi = v8559;

    // 0x14284223d: add rdx, rdi
    rdx = v8577;

    // 0x142842244: sub rdi, rdx
    rdi = v8583;

    // 0x142842247: mov rsi, r11
    rsi = v8308;

    // 0x14284224e: sub rdi, rsi
    rdi = v8603;

    // 0x142842251: mov r10, rsi
    r10 = v8613;

    // 0x14284225e: add rsi, rdi
    rsi = v8627;

    // 0x142842265: sub rdi, rsi
    rdi = v8617;

    // 0x142842268: mov r9, rdi
    r9 = v8641;

    // 0x142842275: add rdi, r9
    rdi = v8651;

    // 0x14284227c: add rax, qword ptr [rbp - 0x20]
    rax = v3052;

    // 0x142842280: add rax, rcx
    rax = v8665;

    // 0x142842283: add rax, rdx
    rax = v8673;

    // 0x142842286: add rax, r10
    rax = v8681;

    // 0x142842289: add rax, rsi
    rax = v8689;

    // 0x14284228c: add rax, rdi
    rax = v8697;

    // 0x14284229f: mov r12, r8
    r12 = v7936;

    // 0x1428422a9: pop rbp
    rbp = v2057;

    // 0x14082bd7b: mov rbp, rsp
    rbp = v8746;

    // 0x14082bd85: mov rax, qword ptr [r12]
    rax = v7938;

    // 0x14082bd8d: mov rax, qword ptr [r12 + 8]
    rax = v7951;

    // 0x14082bd99: mov r8, qword ptr [r12 + 0x198]
    r8 = v8505;

    // 0x14082bdc4: mov r9, rdx
    r9 = v8827;

    // 0x14082bdc7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14082bdfa: imul rsi, r9
    rsi = v8873;

    // 0x14082be1b: imul rdi, r9
    rdi = v8904;

    // 0x14082be1f: mov r10, r9
    r10 = v8829;

    // 0x14082be40: mov rax, qword ptr [r12 + 0x30]
    rax = v7964;

    // 0x14082be4c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14082be55: mov rax, qword ptr [r12 + 0x88]
    rax = v7977;

    // 0x14082be64: mov rax, qword ptr [r12 + 0xa8]
    rax = v7120;

    // 0x14082be6c: mov r9, qword ptr [r12 + 0xe8]
    r9 = v8001;

    // 0x14082be78: mov r11, qword ptr [r12 + 0xf0]
    r11 = v7621;

    // 0x14082be80: mov r9, qword ptr [r12 + 0x100]
    r9 = v7854;

    // 0x14082be8f: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14082be9e: mov r9, qword ptr [r12 + 0x170]
    r9 = v8372;

    // 0x14082bee3: imul rdi, rsi
    rdi = v9102;

    // 0x14082bf1e: imul rdx, rsi
    rdx = v9171;

    // 0x14082bf22: mov r13, rsi
    r13 = v9142;

    // 0x14082bf4f: imul rsi, r10
    rsi = v9223;

    // 0x14082bf56: mov rcx, r11
    rcx = v9002;

    // 0x14082bf67: mov rax, rcx
    rax = v9261;

    // 0x14082bf6d: mov rsi, rax
    rsi = v9272;

    // 0x14082bf93: add rax, rsi
    rax = v9277;

    // 0x14082bfc6: mov rcx, rax
    rcx = v9307;

    // 0x14082bfd1: mov r10, rax
    r10 = v9307;

    // 0x14082c008: mov r9, rax
    r9 = v9307;

    // 0x14082c05d: mov r9, rax
    r9 = v9648;

    // 0x14082c060: mov rsi, r11
    rsi = v9002;

    // 0x14082c071: mov rax, rsi
    rax = v9659;

    // 0x14082c077: mov rcx, rax
    rcx = v9670;

    // 0x14082c090: mov rax, r11
    rax = v9002;

    // 0x14082c0ae: mov r10, rax
    r10 = v9730;

    // 0x14082c0b1: add r10, rcx
    r10 = v9675;

    // 0x14082c0c0: lea rax, [r10 + rsi]
    rax = v9761;

    // 0x14082c0c7: add rsi, rsi
    rsi = v9765;

    // 0x14082c0ca: mov rcx, rax
    rcx = v9763;

    // 0x14082c0cd: sub rax, rsi
    rax = v9763;

    // 0x14082c0d3: mov rsi, r10
    rsi = v9745;

    // 0x14082c0dc: mov rdx, r10
    rdx = v9745;

    // 0x14082c0ef: mov r8, r10
    r8 = v9745;

    // 0x14082c11d: mov rdx, r9
    rdx = v9655;

    // 0x14082c12e: mov rax, rsi
    rax = v9946;

    // 0x14082c131: imul rax, r13
    rax = v9965;

    // 0x14082c13f: mov r9, qword ptr [rbp - 0x38]
    r9 = v8794;

    // 0x14082c160: imul rsi, qword ptr [rbp - 0x50]
    rsi = v10008;

    // 0x14082c176: mov r11, qword ptr [rbp - 0x68]
    r11 = v8961;

    // 0x14082c17a: mov r10, r11
    r10 = v10049;

    // 0x14082c17d: xor r10, r8
    r10 = t131;

    // 0x14082c180: imul r10, r8
    r10 = t132;

    // 0x14082c184: mov rcx, r10
    rcx = v10060;

    // 0x14082c187: shr rcx, 0x3c
    rcx = t133;

    // 0x14082c18b: mov rdx, r10
    rdx = v10060;

    // 0x14082c18e: shr rdx, 0x20
    rdx = t134;

    // 0x14082c192: shr rdx, cl
    rdx = t135;

    // 0x14082c19f: mov r14, r11
    r14 = v10049;

    // 0x14082c1a2: xor r14, rbx
    r14 = t136;

    // 0x14082c1a5: imul r14, rbx
    r14 = t137;

    // 0x14082c1a9: mov rcx, r14
    rcx = v10100;

    // 0x14082c1ac: shr rcx, 0x3c
    rcx = t138;

    // 0x14082c1b0: mov rax, r14
    rax = v10100;

    // 0x14082c1b3: shr rax, 0x20
    rax = t139;

    // 0x14082c1b7: shr rax, cl
    rax = t140;

    // 0x14082c1ba: xor rdx, r10
    rdx = t141;

    // 0x14082c1bd: imul rdx, r8
    rdx = t142;

    // 0x14082c1c1: xor rax, r14
    rax = t143;

    // 0x14082c1c4: imul rax, rbx
    rax = t144;

    // 0x14082c1c8: xor rdx, rax
    rdx = t145;

    // 0x14082c1d5: add r10, rdx
    r10 = t146;

    // 0x14082c1e2: mov r8, r11
    r8 = v10049;

    // 0x14082c1e5: xor r8, rdx
    r8 = t147;

    // 0x14082c1e8: imul r8, rdx
    r8 = t148;

    // 0x14082c1ec: mov rcx, r8
    rcx = v10179;

    // 0x14082c1ef: shr rcx, 0x3c
    rcx = t149;

    // 0x14082c1f3: mov rbx, r8
    rbx = v10179;

    // 0x14082c1f6: shr rbx, 0x20
    rbx = t150;

    // 0x14082c1fa: shr rbx, cl
    rbx = t151;

    // 0x14082c1fd: xor rbx, r8
    rbx = t152;

    // 0x14082c200: imul rbx, rdx
    rbx = t153;

    // 0x14082c204: xor rbx, rax
    rbx = t154;

    // 0x14082c211: xor rdx, rbx
    rdx = t155;

    // 0x14082c21e: mov rbx, r11
    rbx = v10049;

    // 0x14082c221: xor rbx, r8
    rbx = t156;

    // 0x14082c224: imul rbx, r8
    rbx = t157;

    // 0x14082c228: mov rcx, rbx
    rcx = v10246;

    // 0x14082c22b: shr rcx, 0x3c
    rcx = t158;

    // 0x14082c22f: mov r14, rbx
    r14 = v10246;

    // 0x14082c232: shr r14, 0x20
    r14 = t159;

    // 0x14082c236: shr r14, cl
    r14 = t160;

    // 0x14082c239: xor r14, rbx
    r14 = t161;

    // 0x14082c23c: imul r14, r8
    r14 = t162;

    // 0x14082c240: xor r14, rax
    r14 = t163;

    // 0x14082c24d: xor rcx, r14
    rcx = t164;

    // 0x14082c252: or rcx, rdx
    rcx = t165;

    // 0x14082c255: sete bl
    rbx = t166;

    // 0x14082c262: mov r8, r11
    r8 = v10049;

    // 0x14082c265: xor r8, rdx
    r8 = t167;

    // 0x14082c268: imul r8, rdx
    r8 = t168;

    // 0x14082c26c: mov rcx, r8
    rcx = v10329;

    // 0x14082c26f: shr rcx, 0x3c
    rcx = t169;

    // 0x14082c273: mov r14, r8
    r14 = v10329;

    // 0x14082c276: shr r14, 0x20
    r14 = t170;

    // 0x14082c27a: shr r14, cl
    r14 = t171;

    // 0x14082c27d: xor r14, r8
    r14 = t172;

    // 0x14082c280: imul r14, rdx
    r14 = t173;

    // 0x14082c284: xor r14, rax
    r14 = t174;

    // 0x14082c296: sete cl
    rcx = t175;

    // 0x14082c299: mov rsi, rcx
    rsi = v10393;

    // 0x14082c2a6: mov r13, qword ptr [rbp - 0x48]
    r13 = v8989;

    // 0x14082c2aa: mov r14, r13
    r14 = v10399;

    // 0x14082c2ad: xor r14, r8
    r14 = t176;

    // 0x14082c2b0: imul r14, r8
    r14 = t177;

    // 0x14082c2b4: mov rcx, r14
    rcx = v10410;

    // 0x14082c2b7: shr rcx, 0x3c
    rcx = t178;

    // 0x14082c2bb: mov rax, r14
    rax = v10410;

    // 0x14082c2be: shr rax, 0x20
    rax = t179;

    // 0x14082c2c2: shr rax, cl
    rax = t180;

    // 0x14082c2c5: and esi, ebx
    rsi = t181;

    // 0x14082c2cb: xor rax, r14
    rax = t182;

    // 0x14082c2ce: imul rax, r8
    rax = t183;

    // 0x14082c2dc: mov r14, r13
    r14 = v10399;

    // 0x14082c2df: xor r14, rbx
    r14 = t184;

    // 0x14082c2e2: imul r14, rbx
    r14 = t185;

    // 0x14082c2e6: mov rcx, r14
    rcx = v10480;

    // 0x14082c2e9: shr rcx, 0x3c
    rcx = t186;

    // 0x14082c2ed: mov r8, r14
    r8 = v10480;

    // 0x14082c2f0: shr r8, 0x20
    r8 = t187;

    // 0x14082c2f4: shr r8, cl
    r8 = t188;

    // 0x14082c2f7: xor r8, r14
    r8 = t189;

    // 0x14082c2fa: imul r8, rbx
    r8 = t190;

    // 0x14082c2fe: xor r8, rax
    r8 = t191;

    // 0x14082c30b: mov r14, r13
    r14 = v10399;

    // 0x14082c30e: xor r14, rbx
    r14 = t192;

    // 0x14082c311: imul r14, rbx
    r14 = t193;

    // 0x14082c315: mov rcx, r14
    rcx = v10538;

    // 0x14082c318: shr rcx, 0x3c
    rcx = t194;

    // 0x14082c31c: mov r15, r14
    r15 = v10538;

    // 0x14082c31f: shr r15, 0x20
    r15 = t195;

    // 0x14082c323: shr r15, cl
    r15 = t196;

    // 0x14082c330: xor rcx, r8
    rcx = t197;

    // 0x14082c333: xor r15, r14
    r15 = t198;

    // 0x14082c336: imul r15, rbx
    r15 = t199;

    // 0x14082c33a: xor r15, rax
    r15 = t200;

    // 0x14082c347: xor rbx, r15
    rbx = t201;

    // 0x14082c34a: imul r10, rsi
    r10 = t202;

    // 0x14082c34e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9071;

    // 0x14082c366: sub r8, r10
    r8 = t203;

    // 0x14082c371: imul r8, rsi
    r8 = v10631;

    // 0x14082c375: or rbx, rcx
    rbx = t204;

    // 0x14082c378: sete bl
    rbx = t205;

    // 0x14082c385: mov r15, r13
    r15 = v10399;

    // 0x14082c388: mov rsi, r13
    rsi = v10399;

    // 0x14082c38b: xor r15, r14
    r15 = t206;

    // 0x14082c38e: imul r15, r14
    r15 = t207;

    // 0x14082c392: mov rcx, r15
    rcx = v10678;

    // 0x14082c395: shr rcx, 0x3c
    rcx = t208;

    // 0x14082c399: mov r13, r15
    r13 = v10678;

    // 0x14082c39c: shr r13, 0x20
    r13 = t209;

    // 0x14082c3a0: shr r13, cl
    r13 = t210;

    // 0x14082c3a3: and bl, dl
    rbx = t211;

    // 0x14082c3a5: xor r13, r15
    r13 = t212;

    // 0x14082c3a8: imul r13, r14
    r13 = t213;

    // 0x14082c3ac: xor r13, rax
    r13 = t214;

    // 0x14082c3be: sete dl
    rdx = t215;

    // 0x14082c3cb: mov r15, rsi
    r15 = v10669;

    // 0x14082c3ce: xor r15, r14
    r15 = t216;

    // 0x14082c3d1: imul r15, r14
    r15 = t217;

    // 0x14082c3d5: mov rcx, r15
    rcx = v10762;

    // 0x14082c3d8: shr rcx, 0x3c
    rcx = t218;

    // 0x14082c3dc: mov rsi, r15
    rsi = v10762;

    // 0x14082c3df: shr rsi, 0x20
    rsi = t219;

    // 0x14082c3e3: shr rsi, cl
    rsi = t220;

    // 0x14082c3e6: movzx ecx, bl
    rcx = t221;

    // 0x14082c3e9: and edx, ecx
    rdx = t222;

    // 0x14082c3ef: xor rsi, r15
    rsi = t223;

    // 0x14082c3f2: imul rsi, r14
    rsi = t224;

    // 0x14082c3f6: xor rsi, rax
    rsi = t225;

    // 0x14082c3fd: add r8, r10
    r8 = t226;

    // 0x14082c400: mov rax, rsi
    rax = v10825;

    // 0x14082c403: sub rax, r8
    rax = t227;

    // 0x14082c410: add r12, rax
    r12 = t228;

    // 0x14082c413: imul r12, rdx
    r12 = t229;

    // 0x14082c417: add r12, r8
    r12 = t230;

    // 0x14082c424: mov rbx, r11
    rbx = v10049;

    // 0x14082c427: xor rbx, r8
    rbx = t231;

    // 0x14082c42a: imul rbx, r8
    rbx = t232;

    // 0x14082c42e: mov rcx, rbx
    rcx = v10894;

    // 0x14082c431: shr rcx, 0x3c
    rcx = t233;

    // 0x14082c435: mov r10, rbx
    r10 = v10894;

    // 0x14082c438: shr r10, 0x20
    r10 = t234;

    // 0x14082c43c: shr r10, cl
    r10 = t235;

    // 0x14082c449: mov r13, r11
    r13 = v10049;

    // 0x14082c44c: xor r13, r14
    r13 = t236;

    // 0x14082c44f: imul r13, r14
    r13 = t237;

    // 0x14082c453: mov rcx, r13
    rcx = v10934;

    // 0x14082c456: shr rcx, 0x3c
    rcx = t238;

    // 0x14082c45a: mov rax, r13
    rax = v10934;

    // 0x14082c45d: shr rax, 0x20
    rax = t239;

    // 0x14082c461: shr rax, cl
    rax = t240;

    // 0x14082c464: xor r10, rbx
    r10 = t241;

    // 0x14082c467: imul r10, r8
    r10 = t242;

    // 0x14082c46b: xor rax, r13
    rax = t243;

    // 0x14082c46e: imul rax, r14
    rax = t244;

    // 0x14082c472: xor r10, rax
    r10 = t245;

    // 0x14082c47f: xor r8, r10
    r8 = t246;

    // 0x14082c48c: mov rbx, r11
    rbx = v10049;

    // 0x14082c48f: xor rbx, r10
    rbx = t247;

    // 0x14082c492: imul rbx, r10
    rbx = t248;

    // 0x14082c496: mov rcx, rbx
    rcx = v11012;

    // 0x14082c499: shr rcx, 0x3c
    rcx = t249;

    // 0x14082c49d: mov r14, rbx
    r14 = v11012;

    // 0x14082c4a0: shr r14, 0x20
    r14 = t250;

    // 0x14082c4a4: shr r14, cl
    r14 = t251;

    // 0x14082c4a7: xor r14, rbx
    r14 = t252;

    // 0x14082c4aa: imul r14, r10
    r14 = t253;

    // 0x14082c4ae: xor r14, rax
    r14 = t254;

    // 0x14082c4bb: xor rbx, r14
    rbx = t255;

    // 0x14082c4c8: mov r14, r11
    r14 = v10049;

    // 0x14082c4cb: xor r14, r10
    r14 = t256;

    // 0x14082c4ce: imul r14, r10
    r14 = t257;

    // 0x14082c4d2: mov rcx, r14
    rcx = v11079;

    // 0x14082c4d5: shr rcx, 0x3c
    rcx = t258;

    // 0x14082c4d9: mov r13, r14
    r13 = v11079;

    // 0x14082c4dc: shr r13, 0x20
    r13 = t259;

    // 0x14082c4e0: shr r13, cl
    r13 = t260;

    // 0x14082c4e3: or rbx, r8
    rbx = t261;

    // 0x14082c4e6: xor r13, r14
    r13 = t262;

    // 0x14082c4e9: imul r13, r10
    r13 = t263;

    // 0x14082c4ed: xor r13, rax
    r13 = t264;

    // 0x14082c4fa: xor rcx, r13
    rcx = t265;

    // 0x14082c4fd: mov r15, qword ptr [rbp - 0x10]
    r15 = v9142;

    // 0x14082c507: mov r10, r9
    r10 = v9973;

    // 0x14082c514: sub r14, r12
    r14 = t266;

    // 0x14082c51f: imul r14, rdx
    r14 = v11157;

    // 0x14082c525: or rcx, rbx
    rcx = t267;

    // 0x14082c528: sete dl
    rdx = t268;

    // 0x14082c535: mov r13, r11
    r13 = v10049;

    // 0x14082c538: xor r13, rbx
    r13 = t269;

    // 0x14082c53b: imul r13, rbx
    r13 = t270;

    // 0x14082c53f: mov rcx, r13
    rcx = v11209;

    // 0x14082c542: shr rcx, 0x3c
    rcx = t271;

    // 0x14082c546: mov r8, r13
    r8 = v11209;

    // 0x14082c549: shr r8, 0x20
    r8 = t272;

    // 0x14082c54d: shr r8, cl
    r8 = t273;

    // 0x14082c55a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10028;

    // 0x14082c562: and edx, r15d
    rdx = t274;

    // 0x14082c565: mov rsi, rdx
    rsi = v11254;

    // 0x14082c56c: xor r8, r13
    r8 = t275;

    // 0x14082c56f: imul r8, rbx
    r8 = t276;

    // 0x14082c573: xor r8, rax
    r8 = t277;

    // 0x14082c576: sub r8, r12
    r8 = t278;

    // 0x14082c579: sub r8, r14
    r8 = t279;

    // 0x14082c586: mov rdi, r11
    rdi = v10049;

    // 0x14082c589: xor rdi, rax
    rdi = t280;

    // 0x14082c58c: imul rdi, rax
    rdi = t281;

    // 0x14082c590: mov rcx, rdi
    rcx = v11319;

    // 0x14082c593: shr rcx, 0x3c
    rcx = t282;

    // 0x14082c597: mov r13, rdi
    r13 = v11319;

    // 0x14082c59a: shr r13, 0x20
    r13 = t283;

    // 0x14082c59e: shr r13, cl
    r13 = t284;

    // 0x14082c5ab: add rbx, r8
    rbx = t285;

    // 0x14082c5ae: xor r13, rdi
    r13 = t286;

    // 0x14082c5b1: imul r13, rax
    r13 = t287;

    // 0x14082c5bf: mov rdi, r11
    rdi = v10049;

    // 0x14082c5c2: xor rdi, rax
    rdi = t288;

    // 0x14082c5c5: imul rdi, rax
    rdi = t289;

    // 0x14082c5c9: mov rcx, rdi
    rcx = v11380;

    // 0x14082c5cc: shr rcx, 0x3c
    rcx = t290;

    // 0x14082c5d0: mov r8, rdi
    r8 = v11380;

    // 0x14082c5d3: shr r8, 0x20
    r8 = t291;

    // 0x14082c5d7: shr r8, cl
    r8 = t292;

    // 0x14082c5da: xor r8, rdi
    r8 = t293;

    // 0x14082c5dd: imul r8, rax
    r8 = t294;

    // 0x14082c5e1: xor r8, r13
    r8 = t295;

    // 0x14082c5ee: xor rdx, r8
    rdx = t296;

    // 0x14082c5fb: mov r9, r11
    r9 = v10049;

    // 0x14082c5fe: xor r9, r8
    r9 = t297;

    // 0x14082c601: imul r9, r8
    r9 = t298;

    // 0x14082c605: mov rcx, r9
    rcx = v11447;

    // 0x14082c608: shr rcx, 0x3c
    rcx = t299;

    // 0x14082c60c: mov rdi, r9
    rdi = v11447;

    // 0x14082c60f: shr rdi, 0x20
    rdi = t300;

    // 0x14082c613: shr rdi, cl
    rdi = t301;

    // 0x14082c616: xor rdi, r9
    rdi = t302;

    // 0x14082c619: imul rdi, r8
    rdi = t303;

    // 0x14082c61d: xor rdi, r13
    rdi = t304;

    // 0x14082c62a: mov rax, r11
    rax = v10049;

    // 0x14082c62d: xor rax, r8
    rax = t305;

    // 0x14082c630: imul rax, r8
    rax = t306;

    // 0x14082c634: mov rcx, rax
    rcx = v11505;

    // 0x14082c637: shr rcx, 0x3c
    rcx = t307;

    // 0x14082c63b: mov r9, rax
    r9 = v11505;

    // 0x14082c63e: shr r9, 0x20
    r9 = t308;

    // 0x14082c642: shr r9, cl
    r9 = t309;

    // 0x14082c64f: xor rcx, rdi
    rcx = t310;

    // 0x14082c652: or rcx, rdx
    rcx = t311;

    // 0x14082c655: xor r9, rax
    r9 = t312;

    // 0x14082c658: imul r9, r8
    r9 = t313;

    // 0x14082c65c: xor r9, r13
    r9 = t314;

    // 0x14082c669: xor rax, r9
    rax = t315;

    // 0x14082c66c: imul rbx, rsi
    rbx = t316;

    // 0x14082c670: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8829;

    // 0x14082c676: mov rdi, r10
    rdi = v11153;

    // 0x14082c67c: lea r9, [r14 + rbx]
    r9 = t317;

    // 0x14082c680: add r9, r12
    r9 = t318;

    // 0x14082c68d: sub r8, r9
    r8 = t319;

    // 0x14082c697: imul r8, rdx
    r8 = v11606;

    // 0x14082c69e: or rax, rcx
    rax = t320;

    // 0x14082c6a1: sete r15b
    r15 = t321;

    // 0x14082c6a5: and r15d, esi
    r15 = t322;

    // 0x14082c6b1: mov rdi, r11
    rdi = v10049;

    // 0x14082c6b4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v8948;

    // 0x14082c6bb: sub r10, r11
    r10 = t323;

    // 0x14082c6c8: mov rdx, rdi
    rdx = v11666;

    // 0x14082c6cb: xor rdx, r11
    rdx = t324;

    // 0x14082c6ce: imul rdx, r11
    rdx = t325;

    // 0x14082c6d2: mov rcx, rdx
    rcx = v11689;

    // 0x14082c6d5: shr rcx, 0x3c
    rcx = t326;

    // 0x14082c6d9: mov rax, rdx
    rax = v11689;

    // 0x14082c6dc: shr rax, 0x20
    rax = t327;

    // 0x14082c6e0: shr rax, cl
    rax = t328;

    // 0x14082c6ea: or rsi, r15
    rsi = v11648;

    // 0x14082c6ed: imul r10, rsi
    r10 = t329;

    // 0x14082c6f1: add r10, rdi
    r10 = t330;

    // 0x14082c6f4: xor rax, rdx
    rax = t331;

    // 0x14082c6f7: imul rax, r11
    rax = t332;

    // 0x14082c6fb: xor rax, r13
    rax = t333;

    // 0x14082c6fe: sub rax, r12
    rax = t334;

    // 0x14082c701: sub rax, r14
    rax = t335;

    // 0x14082c704: sub rax, rbx
    rax = t336;

    // 0x14082c707: sub rax, r8
    rax = t337;

    // 0x14082c714: add rcx, rax
    rcx = t338;

    // 0x14082c717: add r9, qword ptr [rbp - 0x58]
    r9 = t339;

    // 0x14082c71b: add r9, r8
    r9 = t340;

    // 0x14082c728: add rbx, r9
    rbx = t341;

    // 0x14082c72b: imul rcx, r15
    rcx = t342;

    // 0x14082c72f: add rbx, rcx
    rbx = t343;

    // 0x14082c732: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8781;

    // 0x14082c739: mov r9, qword ptr [rbp - 0xa8]
    r9 = v9004;

    // 0x14082c740: sub rdi, r9
    rdi = t344;

    // 0x14082c743: mov rax, qword ptr [rbp - 0x28]
    rax = v10639;

    // 0x14082c747: or rax, qword ptr [rbp - 0x20]
    rax = t345;

    // 0x14082c74f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10440;

    // 0x14082c753: or rcx, rax
    rcx = t346;

    // 0x14082c75a: mov rax, rcx
    rax = v11878;

    // 0x14082c75d: imul rax, rdi
    rax = t347;

    // 0x14082c761: add r9, rax
    r9 = t348;

    // 0x14082c764: mov r8, qword ptr [rbp - 0x18]
    r8 = v11254;

    // 0x14082c768: or r8, qword ptr [rbp - 0x40]
    r8 = t349;

    // 0x14082c76c: mov r11, qword ptr [rbp - 0x38]
    r11 = v8794;

    // 0x14082c779: mov r13, qword ptr [rbp - 0xb0]
    r13 = v9043;

    // 0x14082c780: mov rdx, r13
    rdx = v11938;

    // 0x14082c786: mov rcx, r9
    rcx = v11902;

    // 0x14082c789: mov r9, qword ptr [rbp - 0x88]
    r9 = v9745;

    // 0x14082c790: sub r9, rcx
    r9 = t350;

    // 0x14082c793: imul r9, r8
    r9 = t351;

    // 0x14082c797: sub rdx, rcx
    rdx = t350;

    // 0x14082c79a: add rcx, r9
    rcx = t352;

    // 0x14082c79d: sub rdx, r9
    rdx = t353;

    // 0x14082c7a0: add r9, rax
    r9 = t354;

    // 0x14082c7a3: mov rax, rdi
    rax = v11848;

    // 0x14082c7a6: sub rax, r9
    rax = t355;

    // 0x14082c7a9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11614;

    // 0x14082c7ad: imul rdx, rdi
    rdx = v11981;

    // 0x14082c7b1: add rcx, rdx
    rcx = t356;

    // 0x14082c7b4: sub rax, rdx
    rax = t357;

    // 0x14082c7b7: imul rax, r15
    rax = t358;

    // 0x14082c7bb: add rax, rcx
    rax = t359;

    // 0x14082c7be: mov r12, qword ptr [rbp - 0x70]
    r12 = v8731;

    // 0x14082c7d0: mov r10, r15
    r10 = v11648;

    // 0x14082c7d3: or r10, rdi
    r10 = t360;

    // 0x14082c7e0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8974;

    // 0x14082c7ef: add rax, rcx
    rax = v12087;

    // 0x14082c7fa: mov rax, r13
    rax = v11938;

    // 0x14082c7fd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9017;

    // 0x14082c804: or rax, rdi
    rax = v12118;

    // 0x14082c807: lea rdx, [rdi + r13]
    rdx = v12118;

    // 0x14082c80b: mov rcx, rdx
    rcx = v12127;

    // 0x14082c81b: mov r9, r13
    r9 = v11938;

    // 0x14082c821: and rcx, rax
    rcx = t361;

    // 0x14082c824: shr rdi, 0x2a
    rdi = t362;

    // 0x14082c82f: or r14d, edi
    r14 = t363;

    // 0x14082c835: adc r13d, edi
    r13 = t364;

    // 0x14082c83e: sbb r13d, r14d
    r13 = t365;

    // 0x14082c841: shl r13, 0x2a
    r13 = t366;

    // 0x14082c845: or r13, rdx
    r13 = v12222;

    // 0x14082c848: mov rax, qword ptr [rbp - 0x48]
    rax = v8989;

    // 0x14082c84c: sub rax, r13
    rax = t367;

    // 0x14082c84f: imul rax, rsi
    rax = t368;

    // 0x14082c853: add rax, r13
    rax = t369;

    // 0x14082c85e: mov rax, qword ptr [rbp - 0x98]
    rax = v9002;

    // 0x14082c865: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9655;

    // 0x14082c86f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11878;

    // 0x14082c873: imul rdx, rax
    rdx = t370;

    // 0x14082c877: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9946;

    // 0x14082c87b: sub rdi, rdx
    rdi = t371;

    // 0x14082c87e: imul rdi, r8
    rdi = t372;

    // 0x14082c882: add rcx, rdx
    rcx = t373;

    // 0x14082c885: sub rax, rdx
    rax = t374;

    // 0x14082c888: add rcx, rdi
    rcx = t375;

    // 0x14082c88b: sub rax, rdi
    rax = t376;

    // 0x14082c88e: imul rax, r10
    rax = t377;

    // 0x14082c892: add rax, rcx
    rax = t378;

    // 0x14082c89d: mov rax, qword ptr [rbp - 0xd8]
    rax = v9030;

    // 0x14082c8a4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9056;

    // 0x14082c8ab: sub rax, rcx
    rax = v12356;

    // 0x14082c8ae: imul rax, rsi
    rax = t379;

    // 0x14082c8b2: add rax, rcx
    rax = v12368;

    // 0x14082c8e9: add rax, qword ptr [rbp - 0x78]
    rax = t380;

    // 0x14082c8ed: imul rax, qword ptr [rbp - 0x20]
    rax = t381;

    // 0x14082c8f2: mov r8, qword ptr [rbp - 0x60]
    r8 = v8831;

    // 0x14082c8f6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8768;

    // 0x14082c90a: add rcx, rax
    rcx = t382;

    // 0x14082c91f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11858;

    // 0x14082c923: imul rax, rcx
    rax = t383;

    // 0x14082c938: imul rdi, rcx
    rdi = t384;

    // 0x14082c946: add rcx, rdi
    rcx = t385;

    // 0x14082c949: imul rcx, qword ptr [rbp - 0x40]
    rcx = v12500;

    // 0x14082c94e: sub rdi, rcx
    rdi = t386;

    // 0x14082c95b: add rdx, rdi
    rdx = t387;

    // 0x14082c95e: imul rdx, qword ptr [rbp - 0x18]
    rdx = t388;

    // 0x14082c963: sub rdi, rdx
    rdi = t389;

    // 0x14082c970: add rsi, rdi
    rsi = t390;

    // 0x14082c973: imul rsi, qword ptr [rbp - 0x10]
    rsi = v12544;

    // 0x14082c978: sub rdi, rsi
    rdi = t391;

    // 0x14082c97b: mov r9, rdi
    r9 = v12556;

    // 0x14082c988: add rdi, r9
    rdi = t392;

    // 0x14082c98b: imul rdi, r15
    rdi = t393;

    // 0x14082c98f: add rax, r8
    rax = t394;

    // 0x14082c992: add rax, rcx
    rax = t395;

    // 0x14082c995: add rax, rdx
    rax = t396;

    // 0x14082c998: add rax, rsi
    rax = t397;

    // 0x14082c99b: add rax, rdi
    rax = t398;

    // 0x14082c9a8: add rcx, rax
    rcx = t399;

    // 0x14082c9ab: add rcx, rbx
    rcx = t400;

    // 0x14082c9b5: pop rbp
    rbp = v8741;

    // 0x14045d681: mov rsp, r12
    rsp = v12041;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12033;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11738;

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
    rsi = v12097;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12250;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12337;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7674;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7854;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7907;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8104;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t401;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12372;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12670;

    // 0x14014ff7b: mov rax, rcx
    rax = v12664;

    // 0x14014ff88: mov r10, rsi
    r10 = v12799;

    // 0x14014ff8b: imul r10, r8
    r10 = t402;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12807;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t403;

    // 0x14014ff96: mov rcx, r10
    rcx = v12807;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t404;

    // 0x14014ff9d: shr rbx, cl
    rbx = t405;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12721;

    // 0x14014ffa3: xor rbx, r10
    rbx = t406;

    // 0x14014ffa6: imul rbx, r8
    rbx = t407;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t408;

    // 0x14014ffad: shl rax, 0x30
    rax = t409;

    // 0x14014ffb1: or rax, r9
    rax = t410;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t411;

    // 0x14014ffc9: neg rcx
    rcx = t412;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t413;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t414;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t415;

    // 0x14014fff8: imul rdx, rbx
    rdx = t416;

    // 0x140150003: sub r9, rdx
    r9 = t417;

    // 0x140150006: mov rdx, rax
    rdx = v12863;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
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
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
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
    *(uint8_t*)0x7fff001fee97 = t432;
    *(uint8_t*)0x7fff001fee96 = t433;
    *(uint8_t*)0x7fff001fee95 = t434;
    *(uint8_t*)0x7fff001fee94 = t435;
    *(uint8_t*)0x7fff001fee93 = t436;
    *(uint8_t*)0x7fff001fee92 = t437;
    *(uint8_t*)0x7fff001fee91 = t438;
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
    *(uint8_t*)0x7fff001feecf = t439;
    *(uint8_t*)0x7fff001feece = t440;
    *(uint8_t*)0x7fff001feecd = t441;
    *(uint8_t*)0x7fff001feecc = t442;
    *(uint8_t*)0x7fff001feecb = t443;
    *(uint8_t*)0x7fff001feeca = t444;
    *(uint8_t*)0x7fff001feec9 = t445;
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
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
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
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t460;
    *(uint8_t*)0x7fff001fef3e = t461;
    *(uint8_t*)0x7fff001fef3d = t462;
    *(uint8_t*)0x7fff001fef3c = t463;
    *(uint8_t*)0x7fff001fef3b = t464;
    *(uint8_t*)0x7fff001fef3a = t465;
    *(uint8_t*)0x7fff001fef39 = t466;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t467;
    *(uint8_t*)0x7fff001fef46 = t468;
    *(uint8_t*)0x7fff001fef45 = t469;
    *(uint8_t*)0x7fff001fef44 = t470;
    *(uint8_t*)0x7fff001fef43 = t471;
    *(uint8_t*)0x7fff001fef42 = t472;
    *(uint8_t*)0x7fff001fef41 = t473;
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
    *(uint8_t*)0x7fff001fef67 = t474;
    *(uint8_t*)0x7fff001fef66 = t475;
    *(uint8_t*)0x7fff001fef65 = t476;
    *(uint8_t*)0x7fff001fef64 = t477;
    *(uint8_t*)0x7fff001fef63 = t478;
    *(uint8_t*)0x7fff001fef62 = t479;
    *(uint8_t*)0x7fff001fef61 = t480;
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
    *(uint8_t*)0x7fff001fef97 = t481;
    *(uint8_t*)0x7fff001fef96 = t482;
    *(uint8_t*)0x7fff001fef95 = t483;
    *(uint8_t*)0x7fff001fef94 = t484;
    *(uint8_t*)0x7fff001fef93 = t485;
    *(uint8_t*)0x7fff001fef92 = t486;
    *(uint8_t*)0x7fff001fef91 = t487;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t488;
    *(uint8_t*)0x7fff001fef9e = t489;
    *(uint8_t*)0x7fff001fef9d = t490;
    *(uint8_t*)0x7fff001fef9c = t491;
    *(uint8_t*)0x7fff001fef9b = t492;
    *(uint8_t*)0x7fff001fef9a = t493;
    *(uint8_t*)0x7fff001fef99 = t494;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t495;
    *(uint8_t*)0x7fff001fefb6 = t496;
    *(uint8_t*)0x7fff001fefb5 = t497;
    *(uint8_t*)0x7fff001fefb4 = t498;
    *(uint8_t*)0x7fff001fefb3 = t499;
    *(uint8_t*)0x7fff001fefb2 = t500;
    *(uint8_t*)0x7fff001fefb1 = t501;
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

    // 0x1403f2506: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414a91c6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414a91d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414a91e9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142840efb: push rbp
    *(uint8_t*)0x7fff001fee37 = t474;
    *(uint8_t*)0x7fff001fee36 = t475;
    *(uint8_t*)0x7fff001fee35 = t476;
    *(uint8_t*)0x7fff001fee34 = t477;
    *(uint8_t*)0x7fff001fee33 = t478;
    *(uint8_t*)0x7fff001fee32 = t479;
    *(uint8_t*)0x7fff001fee31 = t480;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142840f0a: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x142840f16: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t502;
    *(uint8_t*)0x7fff001fedce = t503;
    *(uint8_t*)0x7fff001fedcd = t504;
    *(uint8_t*)0x7fff001fedcc = t505;
    *(uint8_t*)0x7fff001fedcb = t506;
    *(uint8_t*)0x7fff001fedca = t507;
    *(uint8_t*)0x7fff001fedc9 = t508;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x142840f3c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8e1a126c0599d95b;

    // 0x142840f4f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8e1a126c0599d95c;

    // 0x142840f59: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2875;

    // 0x142840f6c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbc01334407c04f86;

    // 0x142840f73: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2907;

    // 0x142840f89: cmp r9, rax
    *(bytes<0>*)<sym> = 0xbc01334407c04f85;

    // 0x142840faf: mov eax, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x142840fc1: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2831;

    // 0x142840fcc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t510;
    *(uint8_t*)0x7fff001fedd6 = t511;
    *(uint8_t*)0x7fff001fedd5 = t512;
    *(uint8_t*)0x7fff001fedd4 = t513;
    *(uint8_t*)0x7fff001fedd3 = t514;
    *(uint8_t*)0x7fff001fedd2 = t515;
    *(uint8_t*)0x7fff001fedd1 = t516;
    *(uint64_t*)0x7fff001fedd0 = v3011;

    // 0x142840fd8: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t517;
    *(uint8_t*)0x7fff001fee06 = t518;
    *(uint8_t*)0x7fff001fee05 = t519;
    *(uint8_t*)0x7fff001fee04 = t520;
    *(uint8_t*)0x7fff001fee03 = t521;
    *(uint8_t*)0x7fff001fee02 = t522;
    *(uint8_t*)0x7fff001fee01 = t523;
    *(uint64_t*)0x7fff001fee00 = v3026;

    // 0x142840fe3: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = t524;
    *(uint8_t*)0x7fff001fed0e = t525;
    *(uint8_t*)0x7fff001fed0d = t526;
    *(uint8_t*)0x7fff001fed0c = t527;
    *(uint8_t*)0x7fff001fed0b = t528;
    *(uint8_t*)0x7fff001fed0a = t529;
    *(uint8_t*)0x7fff001fed09 = t530;
    *(uint64_t*)0x7fff001fed08 = v3039;

    // 0x142840ff1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3052;

    // 0x142840ffc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x142841007: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3078;

    // 0x142841012: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t538;
    *(uint8_t*)0x7fff001fecee = t539;
    *(uint8_t*)0x7fff001feced = t540;
    *(uint8_t*)0x7fff001fecec = t541;
    *(uint8_t*)0x7fff001feceb = t542;
    *(uint8_t*)0x7fff001fecea = t543;
    *(uint8_t*)0x7fff001fece9 = t544;
    *(uint64_t*)0x7fff001fece8 = v3091;

    // 0x142841020: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t545;
    *(uint8_t*)0x7fff001fecc6 = t546;
    *(uint8_t*)0x7fff001fecc5 = t547;
    *(uint8_t*)0x7fff001fecc4 = t548;
    *(uint8_t*)0x7fff001fecc3 = t549;
    *(uint8_t*)0x7fff001fecc2 = t550;
    *(uint8_t*)0x7fff001fecc1 = t551;
    *(uint64_t*)0x7fff001fecc0 = v3104;

    // 0x14284102e: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t552;
    *(uint8_t*)0x7fff001fecd6 = t553;
    *(uint8_t*)0x7fff001fecd5 = t554;
    *(uint8_t*)0x7fff001fecd4 = t555;
    *(uint8_t*)0x7fff001fecd3 = t556;
    *(uint8_t*)0x7fff001fecd2 = t557;
    *(uint8_t*)0x7fff001fecd1 = t558;
    *(uint64_t*)0x7fff001fecd0 = v3117;

    // 0x14284103c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t559;
    *(uint8_t*)0x7fff001fed76 = t560;
    *(uint8_t*)0x7fff001fed75 = t561;
    *(uint8_t*)0x7fff001fed74 = t562;
    *(uint8_t*)0x7fff001fed73 = t563;
    *(uint8_t*)0x7fff001fed72 = t564;
    *(uint8_t*)0x7fff001fed71 = t565;
    *(uint64_t*)0x7fff001fed70 = v3130;

    // 0x14284104a: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t566;
    *(uint8_t*)0x7fff001fecce = t567;
    *(uint8_t*)0x7fff001feccd = t568;
    *(uint8_t*)0x7fff001feccc = t569;
    *(uint8_t*)0x7fff001feccb = t570;
    *(uint8_t*)0x7fff001fecca = t571;
    *(uint8_t*)0x7fff001fecc9 = t572;
    *(uint64_t*)0x7fff001fecc8 = v3143;

    // 0x142841058: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3156;

    // 0x142841066: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3169;

    // 0x142841074: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t573;
    *(uint8_t*)0x7fff001fed96 = t574;
    *(uint8_t*)0x7fff001fed95 = t575;
    *(uint8_t*)0x7fff001fed94 = t576;
    *(uint8_t*)0x7fff001fed93 = t577;
    *(uint8_t*)0x7fff001fed92 = t578;
    *(uint8_t*)0x7fff001fed91 = t579;
    *(uint64_t*)0x7fff001fed90 = v3182;

    // 0x142841082: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x98;
    *(uint8_t*)0x7fff001fecbe = 0x74;
    *(uint8_t*)0x7fff001fecbd = 0xc;
    *(uint8_t*)0x7fff001fecbc = 0xc5;
    *(uint8_t*)0x7fff001fecbb = 0xc5;
    *(uint8_t*)0x7fff001fecba = 0x77;
    *(uint8_t*)0x7fff001fecb9 = 0x85;
    *(uint64_t*)0x7fff001fecb8 = v3195;

    // 0x142841093: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x7fff001fec87 = t545;
    *(uint8_t*)0x7fff001fec86 = t546;
    *(uint8_t*)0x7fff001fec85 = t547;
    *(uint8_t*)0x7fff001fec84 = t548;
    *(uint8_t*)0x7fff001fec83 = t549;
    *(uint8_t*)0x7fff001fec82 = t550;
    *(uint8_t*)0x7fff001fec81 = t551;
    *(uint64_t*)0x7fff001fec80 = v3104;

    // 0x1428410cb: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fec87 = t517;
    *(uint8_t*)0x7fff001fec86 = t518;
    *(uint8_t*)0x7fff001fec85 = t519;
    *(uint8_t*)0x7fff001fec84 = t520;
    *(uint8_t*)0x7fff001fec83 = t521;
    *(uint8_t*)0x7fff001fec82 = t522;
    *(uint8_t*)0x7fff001fec81 = t523;
    *(uint64_t*)0x7fff001fec80 = v3026;

    // 0x142841103: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001fec87 = t538;
    *(uint8_t*)0x7fff001fec86 = t539;
    *(uint8_t*)0x7fff001fec85 = t540;
    *(uint8_t*)0x7fff001fec84 = t541;
    *(uint8_t*)0x7fff001fec83 = t542;
    *(uint8_t*)0x7fff001fec82 = t543;
    *(uint8_t*)0x7fff001fec81 = t544;
    *(uint64_t*)0x7fff001fec80 = v3091;

    // 0x14284113b: mov qword ptr [rsi + rdx], r15
    *(uint64_t*)0x7fff001fec80 = v3024;

    // 0x142841173: mov qword ptr [rdx + rax], r13
    *(uint8_t*)0x7fff001fec87 = t524;
    *(uint8_t*)0x7fff001fec86 = t525;
    *(uint8_t*)0x7fff001fec85 = t526;
    *(uint8_t*)0x7fff001fec84 = t527;
    *(uint8_t*)0x7fff001fec83 = t528;
    *(uint8_t*)0x7fff001fec82 = t529;
    *(uint8_t*)0x7fff001fec81 = t530;
    *(uint64_t*)0x7fff001fec80 = v3039;

    // 0x1428411ab: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fec87 = t566;
    *(uint8_t*)0x7fff001fec86 = t567;
    *(uint8_t*)0x7fff001fec85 = t568;
    *(uint8_t*)0x7fff001fec84 = t569;
    *(uint8_t*)0x7fff001fec83 = t570;
    *(uint8_t*)0x7fff001fec82 = t571;
    *(uint8_t*)0x7fff001fec81 = t572;
    *(uint64_t*)0x7fff001fec80 = v3143;

    // 0x1428411e3: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fec87 = t552;
    *(uint8_t*)0x7fff001fec86 = t553;
    *(uint8_t*)0x7fff001fec85 = t554;
    *(uint8_t*)0x7fff001fec84 = t555;
    *(uint8_t*)0x7fff001fec83 = t556;
    *(uint8_t*)0x7fff001fec82 = t557;
    *(uint8_t*)0x7fff001fec81 = t558;
    *(uint64_t*)0x7fff001fec80 = v3117;

    // 0x142841222: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec87 = t580;
    *(uint8_t*)0x7fff001fec86 = t581;
    *(uint8_t*)0x7fff001fec85 = t582;
    *(uint8_t*)0x7fff001fec84 = t583;
    *(uint8_t*)0x7fff001fec83 = t584;
    *(uint8_t*)0x7fff001fec82 = t585;
    *(uint8_t*)0x7fff001fec81 = t586;
    *(uint64_t*)0x7fff001fec80 = v3644;

    // 0x142841274: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fec80 = v3715;

    // 0x1428412b7: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fec80 = v3696;

    // 0x1428412e2: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2920;

    // 0x1428412f6: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x1d;
    *(uint8_t*)0x7fff001fecf6 = 0xb2;
    *(uint8_t*)0x7fff001fecf5 = 0x6b;
    *(uint8_t*)0x7fff001fecf4 = 0x55;
    *(uint8_t*)0x7fff001fecf3 = 0x9b;
    *(uint8_t*)0x7fff001fecf2 = 0x54;
    *(uint8_t*)0x7fff001fecf1 = 0xb6;
    *(uint64_t*)0x7fff001fecf0 = v3872;

    // 0x14284130c: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x20;
    *(uint8_t*)0x7fff001fece6 = 0x8;
    *(uint8_t*)0x7fff001fece5 = 0x4a;
    *(uint8_t*)0x7fff001fece4 = 0x85;
    *(uint8_t*)0x7fff001fece3 = 0x31;
    *(uint8_t*)0x7fff001fece2 = 0x2e;
    *(uint8_t*)0x7fff001fece1 = 0x21;
    *(uint64_t*)0x7fff001fece0 = v3899;

    // 0x142841317: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v3918;

    // 0x142841348: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3966;

    // 0x142841394: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x1428413b1: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4087;

    // 0x14284147d: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4245;

    // 0x1428414a3: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4355;

    // 0x1428414af: movdqu xmmword ptr [rbx + rax], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffff20084a85312e2150;

    // 0x1428414ba: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1428414f0: mov qword ptr [rcx + r11], rax
    *(uint64_t*)0x7fff001fec80 = v4458;

    // 0x14284150a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142841514: mov dword ptr [rbp - 0x74], esi
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x142841582: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4562;

    // 0x1428415ec: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4744;

    // 0x1428415fb: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x9f;
    *(uint8_t*)0x7fff001fecfe = 0xf8;
    *(uint8_t*)0x7fff001fecfd = 0x4a;
    *(uint8_t*)0x7fff001fecfc = 0x86;
    *(uint8_t*)0x7fff001fecfb = 0x6f;
    *(uint8_t*)0x7fff001fecfa = 0x82;
    *(uint8_t*)0x7fff001fecf9 = 0x3a;
    *(uint64_t*)0x7fff001fecf8 = v4761;

    // 0x14284160a: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xec;
    *(uint64_t*)0x7fff001fed10 = v4778;

    // 0x142841726: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5102;

    // 0x14284173b: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0xf8;
    *(uint8_t*)0x7fff001fed25 = 0xc9;
    *(uint8_t*)0x7fff001fed24 = 0x83;
    *(uint8_t*)0x7fff001fed23 = 0x8f;
    *(uint8_t*)0x7fff001fed22 = 0x2d;
    *(uint8_t*)0x7fff001fed21 = 0xcc;
    *(uint64_t*)0x7fff001fed20 = v5123;

    // 0x142841745: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x85;
    *(uint8_t*)0x7fff001fed06 = 0x8f;
    *(uint8_t*)0x7fff001fed05 = 0xac;
    *(uint8_t*)0x7fff001fed04 = 0xf4;
    *(uint8_t*)0x7fff001fed03 = 0x7a;
    *(uint8_t*)0x7fff001fed02 = 0xb0;
    *(uint8_t*)0x7fff001fed01 = 0x91;
    *(uint64_t*)0x7fff001fed00 = v5142;

    // 0x14284179a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x38f282ae9a8302e3;

    // 0x1428417a7: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5258;

    // 0x1428417be: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf46a0f44b484b1d6;

    // 0x1428418b5: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v5571;

    // 0x1428418dd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5614;

    // 0x1428419ac: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5865;

    // 0x1428419c4: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t587;
    *(uint8_t*)0x7fff001fee2e = t587;

    // 0x142841a04: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t588;
    *(uint8_t*)0x7fff001fed36 = t589;
    *(uint8_t*)0x7fff001fed35 = t590;
    *(uint8_t*)0x7fff001fed34 = t591;
    *(uint8_t*)0x7fff001fed33 = t592;
    *(uint8_t*)0x7fff001fed32 = t593;
    *(uint8_t*)0x7fff001fed31 = t594;
    *(uint64_t*)0x7fff001fed30 = v5962;

    // 0x142841a52: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t595;
    *(uint8_t*)0x7fff001fed3e = t596;
    *(uint8_t*)0x7fff001fed3d = t597;
    *(uint8_t*)0x7fff001fed3c = t598;
    *(uint8_t*)0x7fff001fed3b = t599;
    *(uint8_t*)0x7fff001fed3a = t600;
    *(uint8_t*)0x7fff001fed39 = t601;
    *(uint64_t*)0x7fff001fed38 = v6063;

    // 0x142841a97: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t602;
    *(uint8_t*)0x7fff001fed2e = t603;
    *(uint8_t*)0x7fff001fed2d = t604;
    *(uint8_t*)0x7fff001fed2c = t605;
    *(uint8_t*)0x7fff001fed2b = t606;
    *(uint8_t*)0x7fff001fed2a = t607;
    *(uint8_t*)0x7fff001fed29 = t608;
    *(uint64_t*)0x7fff001fed28 = v6147;

    // 0x142841ae4: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6244;

    // 0x142841b1f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6323;

    // 0x142841b58: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0xf5;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0x34;
    *(uint8_t*)0x7fff001fed53 = 0xd2;
    *(uint8_t*)0x7fff001fed52 = 0xaf;
    *(uint8_t*)0x7fff001fed51 = 0xad;
    *(uint64_t*)0x7fff001fed50 = v6399;

    // 0x142841b8b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6458;

    // 0x142841b95: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6471;

    // 0x142841be6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t609;
    *(uint8_t*)0x7fff001fed5e = t610;
    *(uint8_t*)0x7fff001fed5d = t611;
    *(uint8_t*)0x7fff001fed5c = t612;
    *(uint8_t*)0x7fff001fed5b = t613;
    *(uint8_t*)0x7fff001fed5a = t614;
    *(uint8_t*)0x7fff001fed59 = t615;
    *(uint64_t*)0x7fff001fed58 = v6596;

    // 0x142841c04: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6643;

    // 0x142841c0f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v6665;

    // 0x142841c3f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6702;

    // 0x142841c5e: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v6491;

    // 0x142841d1c: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v6388;

    // 0x142841d27: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7008;

    // 0x142841d75: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v7088;

    // 0x142841d97: or eax, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x142841d9a: lea r8d, [rsi + r10]
    *(bytes<0>*)<sym> = t624;

    // 0x142841da1: sub r8d, eax
    *(bytes<0>*)<sym> = t625;

    // 0x142841dad: and edi, edx
    *(bytes<0>*)<sym> = t626;

    // 0x142841daf: and r8d, edx
    *(bytes<0>*)<sym> = t627;

    // 0x142841dc6: lea ebx, [r15 + r13]
    *(bytes<0>*)<sym> = t628;

    // 0x142841dca: or r15d, r13d
    *(bytes<0>*)<sym> = t629;

    // 0x142841dcf: cmp eax, edi
    *(bytes<0>*)<sym> = t630;

    // 0x142841dd6: cmp r8d, edi
    *(bytes<0>*)<sym> = t631;

    // 0x142841df1: mov qword ptr [r12 + rdi], r14
    *(uint8_t*)0x7fff001fec87 = 0xdf;
    *(uint8_t*)0x7fff001fec86 = 0xf8;
    *(uint8_t*)0x7fff001fec85 = 0xc9;
    *(uint8_t*)0x7fff001fec84 = 0x83;
    *(uint8_t*)0x7fff001fec83 = 0x8f;
    *(uint8_t*)0x7fff001fec82 = 0x2d;
    *(uint8_t*)0x7fff001fec81 = 0xcc;
    *(uint64_t*)0x7fff001fec80 = v7259;

    // 0x142841df5: add ebx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x142841df9: and edi, edx
    *(bytes<0>*)<sym> = t633;

    // 0x142841dfb: sub ebx, r15d
    *(bytes<0>*)<sym> = t634;

    // 0x142841dfe: sub ebx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x142841e00: and edx, ebx
    *(bytes<0>*)<sym> = t636;

    // 0x142841e16: cmp r9d, edi
    *(bytes<0>*)<sym> = t637;

    // 0x142841e1d: add r13d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x142841e20: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t639;

    // 0x142841e31: cmp edx, edi
    *(bytes<0>*)<sym> = t640;

    // 0x142841e36: add r15d, eax
    *(bytes<0>*)<sym> = t641;

    // 0x142841e39: neg r15d
    *(bytes<0>*)<sym> = t642;

    // 0x142841e3c: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = t643;

    // 0x142841e64: movzx ecx, sil
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x142841e81: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t646;
    *(uint8_t*)0x7fff001fedc6 = t647;
    *(uint8_t*)0x7fff001fedc5 = t648;
    *(uint8_t*)0x7fff001fedc4 = t649;
    *(uint8_t*)0x7fff001fedc3 = t650;
    *(uint8_t*)0x7fff001fedc2 = t651;
    *(uint8_t*)0x7fff001fedc1 = t652;
    *(uint64_t*)0x7fff001fedc0 = v7522;

    // 0x142842009: mov qword ptr [r8], r14
    *(uint64_t*)0x7fff001fee40 = v7938;

    // 0x142842013: mov qword ptr [r8 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t653;
    *(uint8_t*)0x7fff001fee4e = t654;
    *(uint8_t*)0x7fff001fee4d = t655;
    *(uint8_t*)0x7fff001fee4c = t656;
    *(uint8_t*)0x7fff001fee4b = t657;
    *(uint8_t*)0x7fff001fee4a = t658;
    *(uint8_t*)0x7fff001fee49 = t659;
    *(uint64_t*)0x7fff001fee48 = v7951;

    // 0x14284201b: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t660;
    *(uint8_t*)0x7fff001fee76 = t661;
    *(uint8_t*)0x7fff001fee75 = t662;
    *(uint8_t*)0x7fff001fee74 = t663;
    *(uint8_t*)0x7fff001fee73 = t664;
    *(uint8_t*)0x7fff001fee72 = t665;
    *(uint8_t*)0x7fff001fee71 = t666;
    *(uint64_t*)0x7fff001fee70 = v7964;

    // 0x142842023: mov qword ptr [r8 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v7977;

    // 0x14284202a: mov qword ptr [r8 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7120;

    // 0x142842035: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t667;
    *(uint8_t*)0x7fff001fef2e = t668;
    *(uint8_t*)0x7fff001fef2d = t669;
    *(uint8_t*)0x7fff001fef2c = t670;
    *(uint8_t*)0x7fff001fef2b = t671;
    *(uint8_t*)0x7fff001fef2a = t672;
    *(uint8_t*)0x7fff001fef29 = t673;
    *(uint64_t*)0x7fff001fef28 = v8001;

    // 0x14284203c: mov qword ptr [r8 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v7621;

    // 0x142842043: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t674;
    *(uint8_t*)0x7fff001fef3e = t675;
    *(uint8_t*)0x7fff001fef3d = t676;
    *(uint8_t*)0x7fff001fef3c = t677;
    *(uint8_t*)0x7fff001fef3b = t678;
    *(uint8_t*)0x7fff001fef3a = t679;
    *(uint8_t*)0x7fff001fef39 = t680;
    *(uint64_t*)0x7fff001fef38 = v7674;

    // 0x14284204a: mov qword ptr [r8 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t681;
    *(uint8_t*)0x7fff001fef46 = t682;
    *(uint8_t*)0x7fff001fef45 = t683;
    *(uint8_t*)0x7fff001fef44 = t684;
    *(uint8_t*)0x7fff001fef43 = t685;
    *(uint8_t*)0x7fff001fef42 = t686;
    *(uint8_t*)0x7fff001fef41 = t687;
    *(uint64_t*)0x7fff001fef40 = v7854;

    // 0x142842051: mov qword ptr [r8 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t688;
    *(uint8_t*)0x7fff001fef66 = t689;
    *(uint8_t*)0x7fff001fef65 = t690;
    *(uint8_t*)0x7fff001fef64 = t691;
    *(uint8_t*)0x7fff001fef63 = t692;
    *(uint8_t*)0x7fff001fef62 = t693;
    *(uint8_t*)0x7fff001fef61 = t694;
    *(uint64_t*)0x7fff001fef60 = v7907;

    // 0x142842063: movzx eax, cl
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x14284206e: movzx ecx, cl
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x14284207e: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t699;
    *(uint8_t*)0x7fff001fef9e = t700;
    *(uint8_t*)0x7fff001fef9d = t701;
    *(uint8_t*)0x7fff001fef9c = t702;
    *(uint8_t*)0x7fff001fef9b = t703;
    *(uint8_t*)0x7fff001fef9a = t704;
    *(uint8_t*)0x7fff001fef99 = t705;
    *(uint64_t*)0x7fff001fef98 = v8104;

    // 0x1428420cf: and r10d, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1428420eb: mov qword ptr [r8 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = t707;
    *(uint8_t*)0x7fff001fefae = t708;
    *(uint8_t*)0x7fff001fefad = t709;
    *(uint8_t*)0x7fff001fefac = t710;
    *(uint8_t*)0x7fff001fefab = t711;
    *(uint8_t*)0x7fff001fefaa = t712;
    *(uint8_t*)0x7fff001fefa9 = t713;
    *(uint64_t*)0x7fff001fefa8 = v8223;

    // 0x1428420f2: mov qword ptr [r8 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t714;
    *(uint8_t*)0x7fff001fefa6 = t715;
    *(uint8_t*)0x7fff001fefa5 = t716;
    *(uint8_t*)0x7fff001fefa4 = t717;
    *(uint8_t*)0x7fff001fefa3 = t718;
    *(uint8_t*)0x7fff001fefa2 = t719;
    *(uint8_t*)0x7fff001fefa1 = t720;
    *(uint64_t*)0x7fff001fefa0 = v8215;

    // 0x142842160: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v8372;

    // 0x1428421e7: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8505;

    // 0x1428421ff: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8534;

    // 0x14082bd7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t728;
    *(uint8_t*)0x7fff001fee36 = t729;
    *(uint8_t*)0x7fff001fee35 = t730;
    *(uint8_t*)0x7fff001fee34 = t731;
    *(uint8_t*)0x7fff001fee33 = t732;
    *(uint8_t*)0x7fff001fee32 = t733;
    *(uint8_t*)0x7fff001fee31 = t734;
    *(uint64_t*)0x7fff001fee30 = v8741;

    // 0x14082bd89: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x29;
    *(uint8_t*)0x7fff001fedde = 0xf5;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0x34;
    *(uint8_t*)0x7fff001feddb = 0xd2;
    *(uint8_t*)0x7fff001fedda = 0xaf;
    *(uint8_t*)0x7fff001fedd9 = 0xad;
    *(uint64_t*)0x7fff001fedd8 = v8768;

    // 0x14082bd92: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t735;
    *(uint8_t*)0x7fff001fed6e = t736;
    *(uint8_t*)0x7fff001fed6d = t737;
    *(uint8_t*)0x7fff001fed6c = t738;
    *(uint8_t*)0x7fff001fed6b = t739;
    *(uint8_t*)0x7fff001fed6a = t740;
    *(uint8_t*)0x7fff001fed69 = t741;
    *(uint64_t*)0x7fff001fed68 = v8781;

    // 0x14082bdab: cmp r8, rax
    *(bytes<0>*)<sym> = 0x15acef96c94cccf;

    // 0x14082bdae: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14082bdbe: cmp r8, rax
    *(bytes<0>*)<sym> = 0x15acef96c94ccd0;

    // 0x14082bdcf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v8831;

    // 0x14082be22: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8829;

    // 0x14082be3d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc880b3f6e341729c;

    // 0x14082be45: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t742;
    *(uint8_t*)0x7fff001fed96 = t743;
    *(uint8_t*)0x7fff001fed95 = t744;
    *(uint8_t*)0x7fff001fed94 = t745;
    *(uint8_t*)0x7fff001fed93 = t746;
    *(uint8_t*)0x7fff001fed92 = t747;
    *(uint8_t*)0x7fff001fed91 = t748;
    *(uint64_t*)0x7fff001fed90 = v8948;

    // 0x14082be51: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t749;
    *(uint8_t*)0x7fff001fedce = t750;
    *(uint8_t*)0x7fff001fedcd = t751;
    *(uint8_t*)0x7fff001fedcc = t752;
    *(uint8_t*)0x7fff001fedcb = t753;
    *(uint8_t*)0x7fff001fedca = t754;
    *(uint8_t*)0x7fff001fedc9 = t755;
    *(uint64_t*)0x7fff001fedc8 = v8961;

    // 0x14082be5d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8974;

    // 0x14082be74: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t756;
    *(uint8_t*)0x7fff001fedee = t757;
    *(uint8_t*)0x7fff001feded = t758;
    *(uint8_t*)0x7fff001fedec = t759;
    *(uint8_t*)0x7fff001fedeb = t760;
    *(uint8_t*)0x7fff001fedea = t761;
    *(uint8_t*)0x7fff001fede9 = t762;
    *(uint64_t*)0x7fff001fede8 = v8989;

    // 0x14082be88: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t763;
    *(uint8_t*)0x7fff001fed8e = t764;
    *(uint8_t*)0x7fff001fed8d = t765;
    *(uint8_t*)0x7fff001fed8c = t766;
    *(uint8_t*)0x7fff001fed8b = t767;
    *(uint8_t*)0x7fff001fed8a = t768;
    *(uint8_t*)0x7fff001fed89 = t769;
    *(uint64_t*)0x7fff001fed88 = v9004;

    // 0x14082be97: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t770;
    *(uint8_t*)0x7fff001fed76 = t771;
    *(uint8_t*)0x7fff001fed75 = t772;
    *(uint8_t*)0x7fff001fed74 = t773;
    *(uint8_t*)0x7fff001fed73 = t774;
    *(uint8_t*)0x7fff001fed72 = t775;
    *(uint8_t*)0x7fff001fed71 = t776;
    *(uint64_t*)0x7fff001fed70 = v9017;

    // 0x14082bea6: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t777;
    *(uint8_t*)0x7fff001fed5e = t778;
    *(uint8_t*)0x7fff001fed5d = t779;
    *(uint8_t*)0x7fff001fed5c = t780;
    *(uint8_t*)0x7fff001fed5b = t781;
    *(uint8_t*)0x7fff001fed5a = t782;
    *(uint8_t*)0x7fff001fed59 = t783;
    *(uint64_t*)0x7fff001fed58 = v9030;

    // 0x14082beb1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9043;

    // 0x14082bebc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9056;

    // 0x14082becc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9071;

    // 0x14082bef3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x81;
    *(uint8_t*)0x7fff001fedfd = 0x84;
    *(uint8_t*)0x7fff001fedfc = 0xe4;
    *(uint8_t*)0x7fff001fedfb = 0xfa;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x2c;
    *(uint64_t*)0x7fff001fedf8 = v8794;

    // 0x14082bef7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6601df4846b86686;

    // 0x14082bf25: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9142;

    // 0x14082bfe2: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082bfe9: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xee8cb8;

    // 0x14082c02d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082c038: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x12411ab;

    // 0x14082c089: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9002;

    // 0x14082c0df: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9745;

    // 0x14082c0ff: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082c108: cmp rcx, rdx
    *(bytes<0>*)<sym> = v9833;

    // 0x14082c120: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0xf6;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x56;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x8c;
    *(uint64_t*)0x7fff001feda0 = v9655;

    // 0x14082c12a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x6d;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x6d;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0x22;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v9946;

    // 0x14082c168: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10028;

    // 0x14082c293: cmp r14, rax
    *(bytes<0>*)<sym> = t784;

    // 0x14082c2c5: and esi, ebx
    *(bytes<0>*)<sym> = t785;

    // 0x14082c2c7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t786;
    *(uint8_t*)0x7fff001fee06 = t787;
    *(uint8_t*)0x7fff001fee05 = t788;
    *(uint8_t*)0x7fff001fee04 = t789;
    *(uint8_t*)0x7fff001fee03 = t790;
    *(uint8_t*)0x7fff001fee02 = t791;
    *(uint8_t*)0x7fff001fee01 = t792;
    *(uint64_t*)0x7fff001fee00 = v10440;

    // 0x14082c358: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8731;

    // 0x14082c36d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10639;

    // 0x14082c3bb: cmp r13, rcx
    *(bytes<0>*)<sym> = t793;

    // 0x14082c3e6: movzx ecx, bl
    *(bytes<0>*)<sym> = t794;
    *(bytes<0>*)<sym> = t795;

    // 0x14082c3e9: and edx, ecx
    *(bytes<0>*)<sym> = t796;

    // 0x14082c3eb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t797;
    *(uint8_t*)0x7fff001fee16 = t798;
    *(uint8_t*)0x7fff001fee15 = t799;
    *(uint8_t*)0x7fff001fee14 = t800;
    *(uint8_t*)0x7fff001fee13 = t801;
    *(uint8_t*)0x7fff001fee12 = t802;
    *(uint8_t*)0x7fff001fee11 = t803;
    *(uint64_t*)0x7fff001fee10 = v10796;

    // 0x14082c3f9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t804;
    *(uint8_t*)0x7fff001fedbe = t805;
    *(uint8_t*)0x7fff001fedbd = t806;
    *(uint8_t*)0x7fff001fedbc = t807;
    *(uint8_t*)0x7fff001fedbb = t808;
    *(uint8_t*)0x7fff001fedba = t809;
    *(uint8_t*)0x7fff001fedb9 = t810;
    *(uint64_t*)0x7fff001fedb8 = v10825;

    // 0x14082c51b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11165;

    // 0x14082c55e: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11240;

    // 0x14082c562: and edx, r15d
    *(bytes<0>*)<sym> = t811;

    // 0x14082c568: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t812;
    *(uint8_t*)0x7fff001fee1e = t813;
    *(uint8_t*)0x7fff001fee1d = t814;
    *(uint8_t*)0x7fff001fee1c = t815;
    *(uint8_t*)0x7fff001fee1b = t816;
    *(uint8_t*)0x7fff001fee1a = t817;
    *(uint8_t*)0x7fff001fee19 = t818;
    *(uint64_t*)0x7fff001fee18 = v11254;

    // 0x14082c693: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11614;

    // 0x14082c6a5: and r15d, esi
    *(bytes<0>*)<sym> = t819;

    // 0x14082c74b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t820;
    *(uint8_t*)0x7fff001fee0e = t821;
    *(uint8_t*)0x7fff001fee0d = t822;
    *(uint8_t*)0x7fff001fee0c = t823;
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint64_t*)0x7fff001fee08 = v11858;

    // 0x14082c756: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t827;
    *(uint8_t*)0x7fff001fee06 = t828;
    *(uint8_t*)0x7fff001fee05 = t829;
    *(uint8_t*)0x7fff001fee04 = t830;
    *(uint8_t*)0x7fff001fee03 = t831;
    *(uint8_t*)0x7fff001fee02 = t832;
    *(uint8_t*)0x7fff001fee01 = t833;
    *(uint64_t*)0x7fff001fee00 = v11878;

    // 0x14082c7c2: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t834;
    *(uint8_t*)0x7fff001fee46 = t835;
    *(uint8_t*)0x7fff001fee45 = t836;
    *(uint8_t*)0x7fff001fee44 = t837;
    *(uint8_t*)0x7fff001fee43 = t838;
    *(uint8_t*)0x7fff001fee42 = t839;
    *(uint8_t*)0x7fff001fee41 = t840;
    *(uint64_t*)0x7fff001fee40 = v11836;

    // 0x14082c7c6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t841;
    *(uint8_t*)0x7fff001fee4e = t842;
    *(uint8_t*)0x7fff001fee4d = t843;
    *(uint8_t*)0x7fff001fee4c = t844;
    *(uint8_t*)0x7fff001fee4b = t845;
    *(uint8_t*)0x7fff001fee4a = t846;
    *(uint8_t*)0x7fff001fee49 = t847;
    *(uint64_t*)0x7fff001fee48 = v12033;

    // 0x14082c7cb: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t848;
    *(uint8_t*)0x7fff001fee76 = t849;
    *(uint8_t*)0x7fff001fee75 = t850;
    *(uint8_t*)0x7fff001fee74 = t851;
    *(uint8_t*)0x7fff001fee73 = t852;
    *(uint8_t*)0x7fff001fee72 = t853;
    *(uint8_t*)0x7fff001fee71 = t854;
    *(uint64_t*)0x7fff001fee70 = v11738;

    // 0x14082c7f2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12097;

    // 0x14082c82f: or r14d, edi
    *(bytes<0>*)<sym> = t855;

    // 0x14082c832: cmp rcx, r9
    *(bytes<0>*)<sym> = v12150;

    // 0x14082c835: adc r13d, edi
    *(bytes<0>*)<sym> = t856;

    // 0x14082c83b: cmp rcx, rdx
    *(bytes<0>*)<sym> = v12150;

    // 0x14082c83e: sbb r13d, r14d
    *(bytes<0>*)<sym> = t857;

    // 0x14082c856: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t858;
    *(uint8_t*)0x7fff001fef2e = t859;
    *(uint8_t*)0x7fff001fef2d = t860;
    *(uint8_t*)0x7fff001fef2c = t861;
    *(uint8_t*)0x7fff001fef2b = t862;
    *(uint8_t*)0x7fff001fef2a = t863;
    *(uint8_t*)0x7fff001fef29 = t864;
    *(uint64_t*)0x7fff001fef28 = v12250;

    // 0x14082c895: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t865;
    *(uint8_t*)0x7fff001fef36 = t866;
    *(uint8_t*)0x7fff001fef35 = t867;
    *(uint8_t*)0x7fff001fef34 = t868;
    *(uint8_t*)0x7fff001fef33 = t869;
    *(uint8_t*)0x7fff001fef32 = t870;
    *(uint8_t*)0x7fff001fef31 = t871;
    *(uint64_t*)0x7fff001fef30 = v12337;

    // 0x14082c8b5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t872;
    *(uint8_t*)0x7fff001fefb6 = t873;
    *(uint8_t*)0x7fff001fefb5 = t874;
    *(uint8_t*)0x7fff001fefb4 = t875;
    *(uint8_t*)0x7fff001fefb3 = t876;
    *(uint8_t*)0x7fff001fefb2 = t877;
    *(uint8_t*)0x7fff001fefb1 = t878;
    *(uint64_t*)0x7fff001fefb0 = v12372;

    // 0x14082c8d7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12402;

    // 0x14082c90d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t879;
    *(uint8_t*)0x7fff001fefe6 = t880;
    *(uint8_t*)0x7fff001fefe5 = t881;
    *(uint8_t*)0x7fff001fefe4 = t882;
    *(uint8_t*)0x7fff001fefe3 = t883;
    *(uint8_t*)0x7fff001fefe2 = t884;
    *(uint8_t*)0x7fff001fefe1 = t885;
    *(uint64_t*)0x7fff001fefe0 = v12457;

    // 0x14045d684: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x14045d689;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t886;

    // 0x14045d691: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x14045d695;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t887;
    *(uint8_t*)0x7fff001feff6 = t888;
    *(uint8_t*)0x7fff001feff5 = t889;
    *(uint8_t*)0x7fff001feff4 = t890;
    *(uint8_t*)0x7fff001feff3 = t891;
    *(uint8_t*)0x7fff001feff2 = t892;
    *(uint8_t*)0x7fff001feff1 = t893;
    *(uint64_t*)0x7fff001feff0 = v12676;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v12684;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t894;
    *(uint8_t*)0x7fff001fefe6 = t895;
    *(uint8_t*)0x7fff001fefe5 = t896;
    *(uint8_t*)0x7fff001fefe4 = t897;
    *(uint8_t*)0x7fff001fefe3 = t898;
    *(uint8_t*)0x7fff001fefe2 = t899;
    *(uint8_t*)0x7fff001fefe1 = t900;
    *(uint64_t*)0x7fff001fefe0 = v12716;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t901;
    *(uint8_t*)0x7fff001fefde = t902;
    *(uint8_t*)0x7fff001fefdd = t903;
    *(uint8_t*)0x7fff001fefdc = t904;
    *(uint8_t*)0x7fff001fefdb = t905;
    *(uint8_t*)0x7fff001fefda = t906;
    *(uint8_t*)0x7fff001fefd9 = t907;
    *(uint64_t*)0x7fff001fefd8 = v12714;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;
```
