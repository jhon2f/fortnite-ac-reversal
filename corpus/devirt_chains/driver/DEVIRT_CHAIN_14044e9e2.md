# Devirtualized pseudocode — chain driver_14044e9e2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044e9e2` |
| seed | `0x88713e5d26baa1fa` |
| insns_emulated | `1408` |
| expected_insns | `1244` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1253 |
| raw mem_writes | 1564 |
| stmts after lifting | 2817 |
| constant-only writes before fold | 1347 |
| constant-only writes after fold  | 1347 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 800 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3589 - v2879)
    t2 = (v3591 + v3571)
    t3 = (v3599 - v3487)
    t4 = (v3601 - v3516)
    t5 = (v3617 + v3609)
    t6 = -(v3726)
    t7 = (v3798 + v3591)
    t8 = (v3805 - v3763)
    t9 = (v3813 - v3792)
   t10 = (v3829 + v3821)
   t11 = (v3902 - v3895)
   t12 = (v3912 + v3904)
   t13 = (v4007 - v3970)
   t14 = (v4009 + v4000)
   t15 = (v4017 - v4027)
   t16 = (v4039 + v4031)
   t17 = (v4099 - v3839)
   t18 = (v4101 + v4109)
   t19 = (v3591 + v4328)
   t20 = (v4335 - v4282)
   t21 = (v4343 - v4311)
   t22 = (v4359 + v4351)
   t23 = (v4454 - v4447)
   t24 = (v4464 + v4456)
   t25 = (v4509 - v2957)
   t26 = (v5138 ^ v5134)
   t27 = (v5140 * v5134)
   t28 = (v5151 >> 0x3c)
   t29 = (v5160 >> 0x20)
   t30 = (v5162 >> (zext<64>(extract<7:0>(v5153)) & 0x3f))
   t31 = (v5169 ^ v5147)
   t32 = (v5185 ^ v5183)
   t33 = (v5187 * v5183)
   t34 = (v5198 >> 0x3c)
   t35 = (v5207 >> 0x20)
   t36 = (v5209 >> (zext<64>(extract<7:0>(v5200)) & 0x3f))
   t37 = (v5176 * v5134)
   t38 = (v5216 ^ v5194)
   t39 = (v5227 * v5183)
   t40 = (v5240 ^ v5238)
   t41 = (v5244 * v5238)
   t42 = (v5255 >> 0x3c)
   t43 = (v5264 >> 0x20)
   t44 = (v5266 >> (zext<64>(extract<7:0>(v5257)) & 0x3f))
   t45 = (v5273 ^ v5251)
   t46 = (v5280 * v5238)
   t47 = (v5287 ^ v5223)
   t48 = (v5298 ^ v5291)
   t49 = (v5309 ^ v5307)
   t50 = (v5313 * v5307)
   t51 = (v5324 >> 0x3c)
   t52 = (v5333 >> 0x20)
   t53 = (v5335 >> (zext<64>(extract<7:0>(v5326)) & 0x3f))
   t54 = (v5342 ^ v5320)
   t55 = (v5349 * v5307)
   t56 = (v5356 ^ v5223)
   t57 = (v5367 ^ v5360)
   t58 = (v5234 ^ v5223)
   t59 = (v5394 + v5376)
   t60 = (v5369 | v5300)
   t61 = concat(0x0, ((v5416 == 1) ? 0x1 : 0x0))
   t62 = (v5422 ^ v5420)
   t63 = (v5424 * v5420)
   t64 = (v5435 >> 0x3c)
   t65 = (v5444 >> 0x20)
   t66 = (v5446 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t67 = concat(extract<63:8>(v5311), 0xfa)
   t68 = (v5453 ^ v5431)
   t69 = (v5470 * v5420)
   t70 = (v5477 ^ v5223)
   t71 = concat(0x0, ((v5503 == 1) ? 0x1 : 0x0))
   t72 = (v5513 ^ v5509)
   t73 = (v5515 * v5509)
   t74 = (v5526 >> 0x3c)
   t75 = (v5535 >> 0x20)
   t76 = (v5537 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
   t77 = zext<?>(v5566)
   t78 = (v5544 ^ v5522)
   t79 = (v5587 * v5509)
   t80 = (v5600 ^ v5598)
   t81 = (v5602 * v5598)
   t82 = (v5613 >> 0x3c)
   t83 = (v5622 >> 0x20)
   t84 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
   t85 = (v5631 ^ v5609)
   t86 = (v5638 * v5598)
   t87 = (v5645 ^ v5594)
   t88 = (v5658 ^ v5656)
   t89 = (v5660 * v5656)
   t90 = (v5671 >> 0x3c)
   t91 = (v5680 >> 0x20)
   t92 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t93 = (v5696 ^ v5649)
   t94 = (v5689 ^ v5667)
   t95 = (v5705 * v5656)
   t96 = (v5712 ^ v5594)
   t97 = (v5723 ^ v5716)
   t98 = (v5396 * v5574)
   t99 = (v5756 - v5732)
  t100 = (v5725 | v5698)
  t101 = concat(extract<63:8>(v5792), ((v5788 == 1) ? 0x1 : 0x0))
  t102 = (v5811 ^ v5809)
  t103 = (v5815 * v5809)
  t104 = (v5826 >> 0x3c)
  t105 = (v5835 >> 0x20)
  t106 = (v5837 >> (zext<64>(extract<7:0>(v5828)) & 0x3f))
  t107 = concat(extract<63:8>(v5792), (((v5788 == 1) ? 0x1 : 0x0) & 0x1))
  t108 = (v5844 ^ v5822)
  t109 = (v5875 * v5809)
  t110 = (v5882 ^ v5594)
  t111 = concat(0x0, ((v5901 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5908)
  t113 = zext<?>(v5911)
  t114 = (v5934 ^ v5932)
  t115 = (v5936 * v5932)
  t116 = (v5947 >> 0x3c)
  t117 = (v5956 >> 0x20)
  t118 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
  t119 = (v5965 ^ v5943)
  t120 = (v5972 * v5932)
  t121 = (v5979 ^ v5594)
  t122 = (v5779 + v5732)
  t123 = (v6009 - v6001)
  t124 = (v6019 + v6011)
  t125 = (v6021 * v5919)
  t126 = (v6039 ^ v6035)
  t127 = (v6041 * v6035)
  t128 = (v6052 >> 0x3c)
  t129 = (v6061 >> 0x20)
  t130 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
  t131 = (v6033 + v6001)
  t132 = (v6070 ^ v6048)
  t133 = (v6085 * v6035)
  t134 = (v6098 ^ v6096)
  t135 = (v6100 * v6096)
  t136 = (v6111 >> 0x3c)
  t137 = (v6120 >> 0x20)
  t138 = (v6122 >> (zext<64>(extract<7:0>(v6113)) & 0x3f))
  t139 = (v6129 ^ v6107)
  t140 = (v6136 * v6096)
  t141 = (v6158 - v6077)
  t142 = (v6092 ^ v6143)
  t143 = (v6196 ^ v6189)
  t144 = concat(0x0, ((v6210 == 0) ? 0x1 : 0x0))
  t145 = (v6227 ^ v6225)
  t146 = (v6229 * v6225)
  t147 = (v6240 >> 0x3c)
  t148 = (v6249 >> 0x20)
  t149 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
  t150 = (v6258 ^ v6236)
  t151 = (v6265 * v6225)
  t152 = (v6272 ^ v6143)
  t153 = (v6283 ^ v6276)
  t154 = concat(0x0, ((v6297 == 0) ? 0x1 : 0x0))
  t155 = (v6314 ^ v6312)
  t156 = (v6316 * v6312)
  t157 = (v6327 >> 0x3c)
  t158 = (v6336 >> 0x20)
  t159 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
  t160 = (v6345 ^ v6323)
  t161 = (v6352 * v6312)
  t162 = (v6359 ^ v6143)
  t163 = (v6370 ^ v6363)
  t164 = concat(0x0, ((v6384 == 0) ? 0x1 : 0x0))
  t165 = (v6292 | v6205)
  t166 = (v6401 | v6379)
  t167 = zext<?>(v6426)
  t168 = concat(0x0, ((v6420 == 1) ? 0x1 : 0x0))
  t169 = (v6446 ^ v6444)
  t170 = (v6448 * v6444)
  t171 = (v6459 >> 0x3c)
  t172 = (v6468 >> 0x20)
  t173 = (v6470 >> (zext<64>(extract<7:0>(v6461)) & 0x3f))
  t174 = (v6477 ^ v6455)
  t175 = (v6517 * v6444)
  t176 = (v6524 ^ v6143)
  t177 = (v6546 - v6168)
  t178 = (v6592 ^ v6588)
  t179 = (v6594 * v6588)
  t180 = (v6605 >> 0x3c)
  t181 = (v6614 >> 0x20)
  t182 = (v6616 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t183 = (v6630 + v6580)
  t184 = (v6623 ^ v6601)
  t185 = (v6640 * v6588)
  t186 = (v6653 ^ v6651)
  t187 = (v6655 * v6651)
  t188 = (v6666 >> 0x3c)
  t189 = (v6675 >> 0x20)
  t190 = (v6677 >> (zext<64>(extract<7:0>(v6668)) & 0x3f))
  t191 = (v6684 ^ v6662)
  t192 = (v6691 * v6651)
  t193 = (v6698 ^ v6647)
  t194 = (v6711 ^ v6709)
  t195 = (v6713 * v6709)
  t196 = (v6724 >> 0x3c)
  t197 = (v6733 >> 0x20)
  t198 = (v6735 >> (zext<64>(extract<7:0>(v6726)) & 0x3f))
  t199 = (v6749 ^ v6702)
  t200 = (v6742 ^ v6720)
  t201 = (v6758 * v6709)
  t202 = (v6765 ^ v6647)
  t203 = (v6776 ^ v6769)
  t204 = (v6778 | v6751)
  t205 = (v6794 ^ v6792)
  t206 = (v6796 * v6792)
  t207 = (v6807 >> 0x3c)
  t208 = (v6816 >> 0x20)
  t209 = (v6818 >> (zext<64>(extract<7:0>(v6809)) & 0x3f))
  t210 = (v6825 ^ v6803)
  t211 = (v6832 * v6792)
  t212 = (v6839 ^ v6647)
  t213 = (v6850 ^ v6843)
  t214 = (v6886 - v6878)
  t215 = (v6852 | v6785)
  t216 = concat(0x0, ((v6918 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v6951)
  t218 = concat(extract<63:8>(v6952), (((v6384 == 0) ? 0x1 : 0x0) | v6222))
  t219 = zext<?>(v6963)
  t220 = concat(extract<63:8>(v6964), (((v6297 == 0) ? 0x1 : 0x0) | 0x1))
  t221 = concat(extract<63:8>(v6964), ((((v6297 == 0) ? 0x1 : 0x0) | 0x1) | (((v6384 == 0) ? 0x1 : 0x0) | v6222)))
  t222 = concat(extract<63:8>(v6964), (((((v6297 == 0) ? 0x1 : 0x0) | 0x1) | (((v6384 == 0) ? 0x1 : 0x0) | v6222)) & 0x85))
  t223 = (v7020 - v6590)
  t224 = zext<?>(v7031)
  t225 = (v7034 * v7022)
  t226 = (v7047 ^ v7045)
  t227 = (v7049 * v7045)
  t228 = (v7060 >> 0x3c)
  t229 = (v7069 >> 0x20)
  t230 = (v7071 >> (zext<64>(extract<7:0>(v7062)) & 0x3f))
  t231 = (v7041 + v6590)
  t232 = (v7078 ^ v7056)
  t233 = (v7110 * v7045)
  t234 = (v7117 ^ v6647)
  t235 = (v7139 - v6168)
  t236 = (v7173 + v7165)
  t237 = (v6878 + v2792)
  t238 = (v7199 + v7191)
  t239 = (v7276 | v7278)
  t240 = (v7280 | v7254)
  t241 = (v7294 - v7296)
  t242 = (v7298 * v7287)
  t243 = (v7306 + v7296)
  t244 = (v7296 - v7108)
  t245 = (v7340 * v7274)
  t246 = (v7348 + v7108)
  t247 = (v7362 - v7352)
  t248 = (v7364 + v6935)
  t249 = (v7278 | v7232)
  t250 = (v7398 - v7352)
  t251 = (v7400 * v7380)
  t252 = (v7372 - v7408)
  t253 = (v7420 + v7412)
  t254 = (v7436 - v7352)
  t255 = (v7440 - v7408)
  t256 = (v7464 + v7456)
  t257 = (v6944 - v7352)
  t258 = (v7352 + v7408)
  t259 = (v7474 - v7408)
  t260 = (v7528 + v7520)
  t261 = (v7560 * v7287)
  t262 = (v7576 + v7584)
  t263 = zext<?>(v7609)
  t264 = zext<?>(v7614)
  t265 = zext<?>(v7622)
  t266 = zext<?>(v7631)
  t267 = zext<?>(v7638)
  t268 = (v7647 >> 0x18)
  t269 = (v7658 >> 0x18)
  t270 = zext<?>(v7667)
  t271 = zext<?>(v7677)
  t272 = zext<?>(v7680)
  t273 = zext<?>(v7688)
  t274 = zext<?>(v7696)
  t275 = (v7704 >> 0x19)
  t276 = (v7713 >> 0x19)
  t277 = zext<?>(v7724)
  t278 = zext<?>(v7727)
  t279 = concat(0x0, (((~(v7744) & ~(v7748)) == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((~(v7761) & ~(v7765)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v7769)
  t282 = zext<?>(v7780)
  t283 = zext<?>(v7788)
  t284 = zext<?>(v7797)
  t285 = zext<?>(v7806)
  t286 = (v7798 << 0x19)
  t287 = (v7697 | v7814)
  t288 = (v7830 >> 0x31)
  t289 = (v7839 >> 0x31)
  t290 = zext<?>(v7850)
  t291 = (v7841 >> 0x32)
  t292 = (v7865 >> 0x32)
  t293 = concat(0x0, (((~(v7883) & ~(v7887)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v7891)
  t295 = concat(0x0, ((v7912 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v7916)
  t297 = zext<?>(v7924)
  t298 = concat(0x0, (((~(v7941) & ~(v7945)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v8016)
  t300 = zext<?>(v8025)
  t301 = concat(0x0, ((v8046 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v8050)
  t303 = zext<?>(v8058)
  t304 = zext<?>(v8066)
  t305 = zext<?>(v8075)
  t306 = zext<?>(v8084)
  t307 = zext<?>(v8093)
  t308 = (v8102 & v7821)
  t309 = (v8094 << 0x32)
  t310 = (v8104 | v8111)
  t311 = (v8125 - v8127)
  t312 = (v8143 * v8118)
  t313 = (v8145 - v8127)
  t314 = (v8240 * v5567)
  t315 = (v8238 - v8242)
  t316 = (v8224 + v8246)
  t317 = (v8246 + v8230)
  t318 = (v8242 + v8272)
  t319 = (v8254 + v8308)
  t320 = (v8310 * v8318)
  t321 = (v8292 - v8320)
  t322 = (v8300 - v8320)
  t323 = (v8262 - v8320)
  t324 = (v8276 + v8320)
  t325 = (v8404 + v8396)
  t326 = (v8437 | v6212)
  t327 = (v8439 | v6299)
  t328 = (v8446 | v3537)
  t329 = (v8469 * v8467)
  t330 = (v8475 + v8471)
  t331 = (v8477 * v3011)
  t332 = (v8308 + v8500)
  t333 = (v8502 & v8504)
  t334 = (v8513 >> 0x2a)
  t335 = zext<?>(v8530)
  t336 = (v8531 << 0x2a)
  t337 = (v8506 - v8500)
  t338 = (v8546 + v8539)
  t339 = (v8554 * v8318)
  t340 = (v8500 + v8562)
  t341 = (v8576 * v8118)
  t342 = (v8118 - v8568)
  t343 = (v8578 - v8568)
  t344 = -(v8638)
  t345 = (v8691 + v3063)
  t346 = (v8693 + v8687)
  t347 = (v8701 * v7287)
  t348 = (v8715 + v8709)
  t349 = (v8742 - v8744)
  t350 = (v8746 * v8566)
  t351 = (v8760 + v5376)
  t352 = (v8768 * v8776)
  t353 = (v8782 - v8778)
  t354 = (v8792 + v8784)
  t355 = (v8794 * v8802)
  t356 = (v8804 + v8778)
  t357 = (v8816 - v8808)
  t358 = (v8826 + v8818)
  t359 = (v8836 * v8776)
  t360 = (v8842 + v8838)
  t361 = (v8838 - v8852)
  t362 = (v8864 + v8856)
  t363 = (v8866 * v8802)
  t364 = (v8856 - v8874)
  t365 = (v8892 + v8884)
  t366 = (v8914 + v8906)
  t367 = (v8744 + v8754)
  t368 = (v8943 - v8935)
  t369 = -(v8965)
  t370 = (v9006 * v8776)
  t371 = (v9008 + v8222)
  t372 = (v8222 - v8808)
  t373 = (v9038 + v9030)
  t374 = (v9020 + v7121)
  t375 = (v9076 + v9068)
  t376 = (v8808 + v2792)
  t377 = (v9114 + v9106)
  t378 = (v9151 + v9143)
  t379 = (v9012 + v8852)
  t380 = (v9165 + v8874)
  t381 = (v9205 + v9197)
  t382 = (v9207 + v7213)
  t383 = (v9399 * v9397)
  t384 = (v9405 >> 0x20)
  t385 = (v9414 >> 0x3c)
  t386 = (v9423 >> (zext<64>(extract<7:0>(v9416)) & 0x3f))
  t387 = (v9425 ^ v9401)
  t388 = (v9440 * v9397)
  t389 = (v9447 ^ v9395)
  t390 = (v9407 >> (zext<64>(extract<7:0>(v9416)) & 0x3f))
  t391 = (v9458 ^ v9401)
  t392 = (v9465 * v9397)
  t393 = (v9472 ^ v9395)
  t394 = (v9483 * v9476)
  t395 = (v9489 ^ v9485)
  t396 = (v9515 * v9451)
  t397 = -(v9517)
  t398 = (v9548 * v9476)
  t399 = (v9554 ^ v9550)
  t400 = (v9563 * v9451)
  t401 = -(v9565)
  t402 = (v9491 + v9305)
  t403 = (v9600 * v9476)
  t404 = (v9606 ^ v9602)
  t405 = concat(extract<63:8>(v9615), 0x0)
  t406 = concat(extract<63:8>(v9615), 0x8)
  t407 = extract<63:56>(v2048)
  t408 = extract<55:48>(v2048)
  t409 = extract<47:40>(v2048)
  t410 = extract<39:32>(v2048)
  t411 = extract<31:24>(v2048)
  t412 = extract<23:16>(v2048)
  t413 = extract<15:8>(v2048)
  t414 = extract<63:56>(v2050)
  t415 = extract<55:48>(v2050)
  t416 = extract<47:40>(v2050)
  t417 = extract<39:32>(v2050)
  t418 = extract<31:24>(v2050)
  t419 = extract<23:16>(v2050)
  t420 = extract<15:8>(v2050)
  t421 = extract<63:56>(v2054)
  t422 = extract<55:48>(v2054)
  t423 = extract<47:40>(v2054)
  t424 = extract<39:32>(v2054)
  t425 = extract<31:24>(v2054)
  t426 = extract<23:16>(v2054)
  t427 = extract<15:8>(v2054)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2056)
  t436 = extract<55:48>(v2056)
  t437 = extract<47:40>(v2056)
  t438 = extract<39:32>(v2056)
  t439 = extract<31:24>(v2056)
  t440 = extract<23:16>(v2056)
  t441 = extract<15:8>(v2056)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2053)
  t450 = extract<55:48>(v2053)
  t451 = extract<47:40>(v2053)
  t452 = extract<39:32>(v2053)
  t453 = extract<31:24>(v2053)
  t454 = extract<23:16>(v2053)
  t455 = extract<15:8>(v2053)
  t456 = extract<63:56>(v2055)
  t457 = extract<55:48>(v2055)
  t458 = extract<47:40>(v2055)
  t459 = extract<39:32>(v2055)
  t460 = extract<31:24>(v2055)
  t461 = extract<23:16>(v2055)
  t462 = extract<15:8>(v2055)
  t463 = extract<63:56>(v2057)
  t464 = extract<55:48>(v2057)
  t465 = extract<47:40>(v2057)
  t466 = extract<39:32>(v2057)
  t467 = extract<31:24>(v2057)
  t468 = extract<23:16>(v2057)
  t469 = extract<15:8>(v2057)
  t470 = extract<63:56>(v2403)
  t471 = extract<55:48>(v2403)
  t472 = extract<47:40>(v2403)
  t473 = extract<39:32>(v2403)
  t474 = extract<31:24>(v2403)
  t475 = extract<23:16>(v2403)
  t476 = extract<15:8>(v2403)
  t477 = extract<63:56>(v2059)
  t478 = extract<55:48>(v2059)
  t479 = extract<47:40>(v2059)
  t480 = extract<39:32>(v2059)
  t481 = extract<31:24>(v2059)
  t482 = extract<23:16>(v2059)
  t483 = extract<15:8>(v2059)
  t484 = extract<63:56>(v2049)
  t485 = extract<55:48>(v2049)
  t486 = extract<47:40>(v2049)
  t487 = extract<39:32>(v2049)
  t488 = extract<31:24>(v2049)
  t489 = extract<23:16>(v2049)
  t490 = extract<15:8>(v2049)
  t491 = extract<63:56>(v2805)
  t492 = extract<55:48>(v2805)
  t493 = extract<47:40>(v2805)
  t494 = extract<39:32>(v2805)
  t495 = extract<31:24>(v2805)
  t496 = extract<23:16>(v2805)
  t497 = extract<15:8>(v2805)
  t498 = extract<63:56>(v2818)
  t499 = extract<55:48>(v2818)
  t500 = extract<47:40>(v2818)
  t501 = extract<39:32>(v2818)
  t502 = extract<31:24>(v2818)
  t503 = extract<23:16>(v2818)
  t504 = extract<15:8>(v2818)
  t505 = extract<63:56>(v2959)
  t506 = extract<55:48>(v2959)
  t507 = extract<47:40>(v2959)
  t508 = extract<39:32>(v2959)
  t509 = extract<31:24>(v2959)
  t510 = extract<23:16>(v2959)
  t511 = extract<15:8>(v2959)
  t512 = extract<63:56>(v2985)
  t513 = extract<55:48>(v2985)
  t514 = extract<47:40>(v2985)
  t515 = extract<39:32>(v2985)
  t516 = extract<31:24>(v2985)
  t517 = extract<23:16>(v2985)
  t518 = extract<15:8>(v2985)
  t519 = extract<63:56>(v3011)
  t520 = extract<55:48>(v3011)
  t521 = extract<47:40>(v3011)
  t522 = extract<39:32>(v3011)
  t523 = extract<31:24>(v3011)
  t524 = extract<23:16>(v3011)
  t525 = extract<15:8>(v3011)
  t526 = extract<63:56>(v3024)
  t527 = extract<55:48>(v3024)
  t528 = extract<47:40>(v3024)
  t529 = extract<39:32>(v3024)
  t530 = extract<31:24>(v3024)
  t531 = extract<23:16>(v3024)
  t532 = extract<15:8>(v3024)
  t533 = extract<63:56>(v3037)
  t534 = extract<55:48>(v3037)
  t535 = extract<47:40>(v3037)
  t536 = extract<39:32>(v3037)
  t537 = extract<31:24>(v3037)
  t538 = extract<23:16>(v3037)
  t539 = extract<15:8>(v3037)
  t540 = extract<63:56>(v3050)
  t541 = extract<55:48>(v3050)
  t542 = extract<47:40>(v3050)
  t543 = extract<39:32>(v3050)
  t544 = extract<31:24>(v3050)
  t545 = extract<23:16>(v3050)
  t546 = extract<15:8>(v3050)
  t547 = extract<63:56>(v3063)
  t548 = extract<55:48>(v3063)
  t549 = extract<47:40>(v3063)
  t550 = extract<39:32>(v3063)
  t551 = extract<31:24>(v3063)
  t552 = extract<23:16>(v3063)
  t553 = extract<15:8>(v3063)
  t554 = extract<63:56>(v3076)
  t555 = extract<55:48>(v3076)
  t556 = extract<47:40>(v3076)
  t557 = extract<39:32>(v3076)
  t558 = extract<31:24>(v3076)
  t559 = extract<23:16>(v3076)
  t560 = extract<15:8>(v3076)
  t561 = extract<63:56>(v2957)
  t562 = extract<55:48>(v2957)
  t563 = extract<47:40>(v2957)
  t564 = extract<39:32>(v2957)
  t565 = extract<31:24>(v2957)
  t566 = extract<23:16>(v2957)
  t567 = extract<15:8>(v2957)
  t568 = extract<63:56>(v3740)
  t569 = extract<55:48>(v3740)
  t570 = extract<47:40>(v3740)
  t571 = extract<39:32>(v3740)
  t572 = extract<31:24>(v3740)
  t573 = extract<23:16>(v3740)
  t574 = extract<15:8>(v3740)
  t575 = extract<63:56>(v4528)
  t576 = extract<55:48>(v4528)
  t577 = extract<47:40>(v4528)
  t578 = extract<39:32>(v4528)
  t579 = extract<31:24>(v4528)
  t580 = extract<23:16>(v4528)
  t581 = extract<15:8>(v4528)
  t582 = extract<63:56>(v5376)
  t583 = extract<55:48>(v5376)
  t584 = extract<47:40>(v5376)
  t585 = extract<39:32>(v5376)
  t586 = extract<31:24>(v5376)
  t587 = extract<23:16>(v5376)
  t588 = extract<15:8>(v5376)
  t589 = (v5481 - v5488)
  t590 = (extract<31:0>(v5507) & extract<31:0>(v5418))
  t591 = extract<63:56>(v5567)
  t592 = extract<55:48>(v5567)
  t593 = extract<47:40>(v5567)
  t594 = extract<39:32>(v5567)
  t595 = extract<31:24>(v5566)
  t596 = extract<23:16>(v5566)
  t597 = extract<15:8>(v5566)
  t598 = (v5886 - v5893)
  t599 = (((v5788 == 1) ? 0x1 : 0x0) & 0x1)
  t600 = zext<?>(v5907)
  t601 = (extract<31:0>(v5905) & v5908)
  t602 = extract<63:56>(v5912)
  t603 = extract<55:48>(v5912)
  t604 = extract<47:40>(v5912)
  t605 = extract<39:32>(v5912)
  t606 = extract<31:24>(v5911)
  t607 = extract<23:16>(v5911)
  t608 = extract<15:8>(v5911)
  t609 = extract<63:56>(v5983)
  t610 = extract<55:48>(v5983)
  t611 = extract<47:40>(v5983)
  t612 = extract<39:32>(v5983)
  t613 = extract<31:24>(v5983)
  t614 = extract<23:16>(v5983)
  t615 = extract<15:8>(v5983)
  t616 = concat(v1063, v1061, v1059, v1057)
  t617 = extract<63:56>(v6427)
  t618 = extract<55:48>(v6427)
  t619 = extract<47:40>(v6427)
  t620 = extract<39:32>(v6427)
  t621 = extract<63:56>(v6528)
  t622 = extract<55:48>(v6528)
  t623 = extract<47:40>(v6528)
  t624 = extract<39:32>(v6528)
  t625 = extract<31:24>(v6528)
  t626 = extract<23:16>(v6528)
  t627 = extract<15:8>(v6528)
  t628 = extract<63:56>(v6168)
  t629 = extract<55:48>(v6168)
  t630 = extract<47:40>(v6168)
  t631 = extract<39:32>(v6168)
  t632 = extract<31:24>(v6168)
  t633 = extract<23:16>(v6168)
  t634 = extract<15:8>(v6168)
  t635 = extract<31:0>(v6388)
  t636 = extract<31:0>(v6961)
  t637 = (((((v6297 == 0) ? 0x1 : 0x0) | 0x1) | (((v6384 == 0) ? 0x1 : 0x0) | v6222)) & 0x85)
  t638 = zext<?>(v7030)
  t639 = extract<63:56>(v7085)
  t640 = extract<55:48>(v7085)
  t641 = extract<47:40>(v7085)
  t642 = extract<39:32>(v7085)
  t643 = extract<31:24>(v7085)
  t644 = extract<23:16>(v7085)
  t645 = extract<15:8>(v7085)
  t646 = extract<63:56>(v7121)
  t647 = extract<55:48>(v7121)
  t648 = extract<47:40>(v7121)
  t649 = extract<39:32>(v7121)
  t650 = extract<31:24>(v7121)
  t651 = extract<23:16>(v7121)
  t652 = extract<15:8>(v7121)
  t653 = extract<63:56>(v7213)
  t654 = extract<55:48>(v7213)
  t655 = extract<47:40>(v7213)
  t656 = extract<39:32>(v7213)
  t657 = extract<31:24>(v7213)
  t658 = extract<23:16>(v7213)
  t659 = extract<15:8>(v7213)
  t660 = extract<63:56>(v7287)
  t661 = extract<55:48>(v7287)
  t662 = extract<47:40>(v7287)
  t663 = extract<39:32>(v7287)
  t664 = extract<31:24>(v7287)
  t665 = extract<23:16>(v7287)
  t666 = extract<15:8>(v7287)
  t667 = extract<63:56>(v7321)
  t668 = extract<55:48>(v7321)
  t669 = extract<47:40>(v7321)
  t670 = extract<39:32>(v7321)
  t671 = extract<31:24>(v7321)
  t672 = extract<23:16>(v7321)
  t673 = extract<15:8>(v7321)
  t674 = extract<63:56>(v7380)
  t675 = extract<55:48>(v7380)
  t676 = extract<47:40>(v7380)
  t677 = extract<39:32>(v7380)
  t678 = extract<31:24>(v7380)
  t679 = extract<23:16>(v7380)
  t680 = extract<15:8>(v7380)
  t681 = extract<63:56>(v7588)
  t682 = extract<55:48>(v7588)
  t683 = extract<47:40>(v7588)
  t684 = extract<39:32>(v7588)
  t685 = extract<31:24>(v7588)
  t686 = extract<23:16>(v7588)
  t687 = extract<15:8>(v7588)
  t688 = extract<31:0>(v7607)
  t689 = (v7609 & extract<31:0>(v7612))
  t690 = (v7614 + v7614)
  t691 = extract<31:0>((v7607 + v7612))
  t692 = (v7631 - v7622)
  t693 = (extract<31:0>(v7651) & extract<31:0>(v7660))
  t694 = extract<31:0>(v7612)
  t695 = (v7677 & 0x1ffffff)
  t696 = (v7631 & 0x1ffffff)
  t697 = (v7638 & 0x1ffffff)
  t698 = extract<31:0>((v7717 + v7706))
  t699 = (extract<31:0>(v7706) & 0x1ffffff)
  t700 = (v7680 - v7688)
  t701 = (v7696 - v7688)
  t702 = (v7724 + extract<31:0>(v7750))
  t703 = (v7769 & 0x1ffffff)
  t704 = (v7769 - v7667)
  t705 = (v7788 - extract<31:0>(v7767))
  t706 = (0x1ffffff & v7797)
  t707 = (extract<31:0>(v7832) & extract<31:0>(v7843))
  t708 = (v7727 - v7780)
  t709 = (extract<31:0>(v7717) + extract<31:0>(v7750))
  t710 = (v7891 & 0x1ffffff)
  t711 = (extract<31:0>(v7914) & extract<31:0>(v7750))
  t712 = (v7916 | extract<31:0>(v7889))
  t713 = (v7806 - v7780)
  t714 = extract<63:56>(v7949)
  t715 = extract<55:48>(v7949)
  t716 = extract<47:40>(v7949)
  t717 = extract<39:32>(v7949)
  t718 = extract<31:24>(v7949)
  t719 = extract<23:16>(v7949)
  t720 = extract<15:8>(v7949)
  t721 = extract<63:56>(v7542)
  t722 = extract<55:48>(v7542)
  t723 = extract<47:40>(v7542)
  t724 = extract<39:32>(v7542)
  t725 = extract<31:24>(v7542)
  t726 = extract<23:16>(v7542)
  t727 = extract<15:8>(v7542)
  t728 = extract<63:56>(v7973)
  t729 = extract<55:48>(v7973)
  t730 = extract<47:40>(v7973)
  t731 = extract<39:32>(v7973)
  t732 = extract<31:24>(v7973)
  t733 = extract<23:16>(v7973)
  t734 = extract<15:8>(v7973)
  t735 = extract<63:56>(v7986)
  t736 = extract<55:48>(v7986)
  t737 = extract<47:40>(v7986)
  t738 = extract<39:32>(v7986)
  t739 = extract<31:24>(v7986)
  t740 = extract<23:16>(v7986)
  t741 = extract<15:8>(v7986)
  t742 = extract<63:56>(v7999)
  t743 = extract<55:48>(v7999)
  t744 = extract<47:40>(v7999)
  t745 = extract<39:32>(v7999)
  t746 = extract<31:24>(v7999)
  t747 = extract<23:16>(v7999)
  t748 = extract<15:8>(v7999)
  t749 = (v7667 + extract<31:0>(v7767))
  t750 = -(v8016)
  t751 = (v8025 & 0x1ffffff)
  t752 = (extract<31:0>(v8048) & extract<31:0>(v7767))
  t753 = (v8050 | extract<31:0>(v8014))
  t754 = (v8058 + v7850)
  t755 = (extract<31:0>(v7867) + extract<31:0>(v7858))
  t756 = (v8075 + v7924)
  t757 = (v8084 - v8066)
  t758 = extract<63:56>(v8201)
  t759 = extract<55:48>(v8201)
  t760 = extract<47:40>(v8201)
  t761 = extract<39:32>(v8201)
  t762 = extract<31:24>(v8201)
  t763 = extract<23:16>(v8201)
  t764 = extract<15:8>(v8201)
  t765 = extract<63:56>(v8418)
  t766 = extract<55:48>(v8418)
  t767 = extract<47:40>(v8418)
  t768 = extract<39:32>(v8418)
  t769 = extract<31:24>(v8418)
  t770 = extract<23:16>(v8418)
  t771 = extract<15:8>(v8418)
  t772 = extract<63:56>(v8485)
  t773 = extract<55:48>(v8485)
  t774 = extract<47:40>(v8485)
  t775 = extract<39:32>(v8485)
  t776 = extract<31:24>(v8485)
  t777 = extract<23:16>(v8485)
  t778 = extract<15:8>(v8485)
  t779 = (v8506 - v8308)
  t780 = (extract<31:0>(v8515) + zext<?>(v8524))
  t781 = extract<63:56>(v8658)
  t782 = extract<55:48>(v8658)
  t783 = extract<47:40>(v8658)
  t784 = extract<39:32>(v8658)
  t785 = extract<31:24>(v8658)
  t786 = extract<23:16>(v8658)
  t787 = extract<15:8>(v8658)
  t788 = extract<63:56>(v8723)
  t789 = extract<55:48>(v8723)
  t790 = extract<47:40>(v8723)
  t791 = extract<39:32>(v8723)
  t792 = extract<31:24>(v8723)
  t793 = extract<23:16>(v8723)
  t794 = extract<15:8>(v8723)
  t795 = extract<63:56>(v8987)
  t796 = extract<55:48>(v8987)
  t797 = extract<47:40>(v8987)
  t798 = extract<39:32>(v8987)
  t799 = extract<31:24>(v8987)
  t800 = extract<23:16>(v8987)
  t801 = extract<15:8>(v8987)
  t802 = extract<63:56>(v9124)
  t803 = extract<55:48>(v9124)
  t804 = extract<47:40>(v9124)
  t805 = extract<39:32>(v9124)
  t806 = extract<31:24>(v9124)
  t807 = extract<23:16>(v9124)
  t808 = extract<15:8>(v9124)
  t809 = extract<63:56>(v9285)
  t810 = extract<55:48>(v9285)
  t811 = extract<47:40>(v9285)
  t812 = extract<39:32>(v9285)
  t813 = extract<31:24>(v9285)
  t814 = extract<23:16>(v9285)
  t815 = extract<15:8>(v9285)
  t816 = extract<63:56>(v9261)
  t817 = extract<55:48>(v9261)
  t818 = extract<47:40>(v9261)
  t819 = extract<39:32>(v9261)
  t820 = extract<31:24>(v9261)
  t821 = extract<23:16>(v9261)
  t822 = extract<15:8>(v9261)
  t823 = extract<63:56>(v9269)
  t824 = extract<55:48>(v9269)
  t825 = extract<47:40>(v9269)
  t826 = extract<39:32>(v9269)
  t827 = extract<31:24>(v9269)
  t828 = extract<23:16>(v9269)
  t829 = extract<15:8>(v9269)
  t830 = extract<63:56>(v9301)
  t831 = extract<55:48>(v9301)
  t832 = extract<47:40>(v9301)
  t833 = extract<39:32>(v9301)
  t834 = extract<31:24>(v9301)
  t835 = extract<23:16>(v9301)
  t836 = extract<15:8>(v9301)
  t837 = extract<63:56>(v9299)
  t838 = extract<55:48>(v9299)
  t839 = extract<47:40>(v9299)
  t840 = extract<39:32>(v9299)
  t841 = extract<31:24>(v9299)
  t842 = extract<23:16>(v9299)
  t843 = extract<15:8>(v9299)
  t844 = extract<63:56>(-(v9556))
  t845 = extract<55:48>(-(v9556))
  t846 = extract<47:40>(-(v9556))
  t847 = extract<39:32>(-(v9556))
  t848 = extract<31:24>(-(v9556))
  t849 = extract<23:16>(-(v9556))
  t850 = extract<15:8>(-(v9556))
  t851 = -(v9556)
  t852 = (v9615 - 0x40)
  t853 = (v9615 - 0x320)
  t854 = extract<63:56>(v9596)
  t855 = extract<55:48>(v9596)
  t856 = extract<47:40>(v9596)
  t857 = extract<39:32>(v9596)
  t858 = extract<31:24>(v9596)
  t859 = extract<23:16>(v9596)
  t860 = extract<15:8>(v9596)
  t861 = extract<63:56>(v9615)
  t862 = extract<55:48>(v9615)
  t863 = extract<47:40>(v9615)
  t864 = extract<39:32>(v9615)
  t865 = extract<31:24>(v9615)
  t866 = extract<23:16>(v9615)
  t867 = extract<15:8>(v9615)
  t868 = extract<63:56>(v9623)
  t869 = extract<55:48>(v9623)
  t870 = extract<47:40>(v9623)
  t871 = extract<39:32>(v9623)
  t872 = extract<31:24>(v9623)
  t873 = extract<23:16>(v9623)
  t874 = extract<15:8>(v9623)
  t875 = extract<63:56>(v9644)
  t876 = extract<55:48>(v9644)
  t877 = extract<47:40>(v9644)
  t878 = extract<39:32>(v9644)
  t879 = extract<31:24>(v9644)
  t880 = extract<23:16>(v9644)
  t881 = extract<15:8>(v9644)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142628591: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141698cf2: mov rbp, rsp
    rbp = v2770;

    // 0x141698cfc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141698d07: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141698d13: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141698d1f: mov rdi, r12
    rdi = v2673;

    // 0x141698d22: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141698d57: mov rcx, rsi
    rcx = v2833;

    // 0x141698d5d: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141698d6f: mov rdx, r12
    rdx = v2883;

    // 0x141698d8d: imul rsi, rbx
    rsi = v2903;

    // 0x141698d97: mov rdx, rdi
    rdx = v2831;

    // 0x141698da1: mov r15, qword ptr [rdi + 0x50]
    r15 = v2054;

    // 0x141698da5: mov rdi, qword ptr [rdi + 0x88]
    rdi = v2058;

    // 0x141698db3: mov rsi, qword ptr [rdx + 0xc0]
    rsi = v2390;

    // 0x141698dbe: mov rsi, qword ptr [rdx + 0xe8]
    rsi = v2051;

    // 0x141698dcc: mov rsi, qword ptr [rdx + 0xf0]
    rsi = v2406;

    // 0x141698dda: mov r9, qword ptr [rdx + 0xf8]
    r9 = v2053;

    // 0x141698de8: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x141698df3: mov r14, qword ptr [rdx + 0x120]
    r14 = v2057;

    // 0x141698dfe: mov r11, qword ptr [rdx + 0x150]
    r11 = v2403;

    // 0x141698e0c: mov r11, qword ptr [rdx + 0x158]
    r11 = v2059;

    // 0x141698e1a: mov rdx, qword ptr [rdx + 0x170]
    rdx = v2049;

    // 0x141698e43: mov rdx, r12
    rdx = v2883;

    // 0x141698e56: imul rsi, rbx
    rsi = v3123;

    // 0x141698e7f: mov rdx, r12
    rdx = v2883;

    // 0x141698e92: imul rsi, rbx
    rsi = v3196;

    // 0x141698eb7: mov rdx, r12
    rdx = v2883;

    // 0x141698eca: imul rsi, rbx
    rsi = v3258;

    // 0x141698eef: mov rdx, r12
    rdx = v2883;

    // 0x141698f02: imul rsi, rbx
    rsi = v3320;

    // 0x141698f27: mov rdx, r12
    rdx = v2883;

    // 0x141698f3a: imul rsi, rbx
    rsi = v3382;

    // 0x141698f5f: mov rdx, r12
    rdx = v2883;

    // 0x141698f72: imul rsi, rbx
    rsi = v3444;

    // 0x141698f97: mov rsi, r12
    rsi = v2883;

    // 0x141698faa: mov rsi, rdx
    rsi = v3506;

    // 0x141698fad: imul rsi, rbx
    rsi = v3514;

    // 0x141698ff0: mov r10, r15
    r10 = v2957;

    // 0x141698ff3: sub r10, r13
    r10 = t1;

    // 0x141698ff6: lea r9, [r10 + r8]
    r9 = t2;

    // 0x141698ffa: sub r9, rax
    r9 = t3;

    // 0x141698ffd: sub r9, rsi
    r9 = t4;

    // 0x14169900a: add r11, r9
    r11 = t5;

    // 0x141699032: sub rdx, r11
    rdx = v3661;

    // 0x141699035: add rax, r11
    rax = v3677;

    // 0x14169903c: add rax, rdx
    rax = v3693;

    // 0x14169904c: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3050;

    // 0x141699053: sub rdx, r15
    rdx = t6;

    // 0x14169905a: add rdx, r15
    rdx = v3726;

    // 0x141699078: mov r9, r12
    r9 = v2883;

    // 0x14169908b: mov r11, r9
    r11 = v3782;

    // 0x14169908e: imul r11, rbx
    r11 = v3790;

    // 0x14169909f: add rsi, r10
    rsi = t7;

    // 0x1416990a2: sub rsi, rdx
    rsi = t8;

    // 0x1416990a5: sub rsi, r11
    rsi = t9;

    // 0x1416990b2: add r14, rsi
    r14 = t10;

    // 0x1416990bf: sub r9, r14
    r9 = v3851;

    // 0x1416990d2: add r11, r14
    r11 = v3877;

    // 0x1416990e2: mov rax, qword ptr [rbp - 0x10]
    rax = v3024;

    // 0x1416990e6: sub rax, r14
    rax = t11;

    // 0x1416990f3: add r15, rax
    r15 = t12;

    // 0x141699107: add r8, r15
    r8 = v3924;

    // 0x14169910a: mov rax, qword ptr [rbp - 0x20]
    rax = v3648;

    // 0x14169914b: mov r14, qword ptr [rbp - 8]
    r14 = v2957;

    // 0x14169914f: sub r14, r8
    r14 = t13;

    // 0x141699152: add r14, r11
    r14 = t14;

    // 0x141699155: mov r11, rbx
    r11 = v2877;

    // 0x141699158: imul r11, r9
    r11 = v3990;

    // 0x14169915c: sub r14, r11
    r14 = t15;

    // 0x141699169: add r15, r14
    r15 = t16;

    // 0x141699176: sub r9, r15
    r9 = v4049;

    // 0x141699179: add r11, r15
    r11 = v4057;

    // 0x141699180: mov r14, rax
    r14 = v3944;

    // 0x141699183: add r11, r9
    r11 = v4077;

    // 0x141699186: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3011;

    // 0x14169918d: sub r8, rdx
    r8 = t17;

    // 0x14169919a: add r8, rax
    r8 = t18;

    // 0x1416991a1: add r8, rsi
    r8 = v3869;

    // 0x1416991bf: mov rdx, r12
    rdx = v2883;

    // 0x1416991d2: imul rsi, rbx
    rsi = v4165;

    // 0x141699205: mov rax, r12
    rax = v2883;

    // 0x141699218: imul rdx, rbx
    rdx = v4241;

    // 0x141699236: mov rax, r12
    rax = v2883;

    // 0x141699249: mov r9, r15
    r9 = v4301;

    // 0x14169924c: imul r9, rbx
    r9 = v4309;

    // 0x141699261: add r10, rsi
    r10 = t19;

    // 0x141699264: sub r10, rdx
    r10 = t20;

    // 0x141699267: sub r10, r9
    r10 = t21;

    // 0x141699274: add r8, r10
    r8 = t22;

    // 0x14169927e: sub r15, r8
    r15 = v4373;

    // 0x14169929b: add r9, r8
    r9 = v4418;

    // 0x1416992af: mov r10, qword ptr [rbp - 0x18]
    r10 = v3037;

    // 0x1416992b3: sub r10, r8
    r10 = t23;

    // 0x1416992c0: add r9, r10
    r9 = t24;

    // 0x1416992d4: mov r10, rdi
    r10 = v3567;

    // 0x1416992d7: add r11, r9
    r11 = v4476;

    // 0x1416992e5: sub rdi, qword ptr [rbp - 8]
    rdi = t25;

    // 0x1416992e9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3537;

    // 0x1416992f0: or r8, r14
    r8 = v4519;

    // 0x1416992f3: imul r8, rdi
    r8 = v4511;

    // 0x141699308: mov r8, r12
    r8 = v2883;

    // 0x14169931b: mov r8, r9
    r8 = v4564;

    // 0x14169931e: imul r8, rbx
    r8 = v4572;

    // 0x14169933c: mov rdi, rsi
    rdi = v4606;

    // 0x14169934d: sub r9, r11
    r9 = v4627;

    // 0x141699350: mov rbx, r9
    rbx = v4639;

    // 0x141699360: add r11, rsi
    r11 = v4651;

    // 0x141699374: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3713;

    // 0x14169937b: mov r11, qword ptr [rbp - 0x58]
    r11 = v2972;

    // 0x1416993a6: add rdi, r8
    rdi = v4727;

    // 0x1416993c6: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2911;

    // 0x1416993cd: mov rsi, r8
    rsi = v4779;

    // 0x1416993f0: mov r9, r10
    r9 = v4488;

    // 0x14169942b: mov r8, rcx
    r8 = v2875;

    // 0x14169943e: mov r13, qword ptr [rbp - 0x68]
    r13 = v2877;

    // 0x141699442: imul r10, r13
    r10 = v4915;

    // 0x141699449: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3571;

    // 0x141699468: sub r12, rsi
    r12 = v4972;

    // 0x141699478: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2879;

    // 0x141699482: add r10, rsi
    r10 = v5000;

    // 0x141699489: add r10, rdi
    r10 = v5008;

    // 0x14169948c: mov rcx, r11
    rcx = v4689;

    // 0x1416994bf: mov r11, r8
    r11 = v4903;

    // 0x1416994c5: imul r12, r13
    r12 = v5065;

    // 0x1416994e0: add r12, rcx
    r12 = v5114;

    // 0x1416994ed: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3076;

    // 0x1416994f4: mov rsi, r8
    rsi = v5136;

    // 0x1416994f7: xor rsi, rax
    rsi = t26;

    // 0x1416994fa: imul rsi, rax
    rsi = t27;

    // 0x1416994fe: mov rcx, rsi
    rcx = v5147;

    // 0x141699501: shr rcx, 0x3c
    rcx = t28;

    // 0x141699505: mov rdx, rsi
    rdx = v5147;

    // 0x141699508: shr rdx, 0x20
    rdx = t29;

    // 0x14169950c: shr rdx, cl
    rdx = t30;

    // 0x14169950f: xor rdx, rsi
    rdx = t31;

    // 0x14169951c: mov rdi, r8
    rdi = v5136;

    // 0x14169951f: xor rdi, rsi
    rdi = t32;

    // 0x141699522: imul rdi, rsi
    rdi = t33;

    // 0x141699526: mov rcx, rdi
    rcx = v5194;

    // 0x141699529: shr rcx, 0x3c
    rcx = t34;

    // 0x14169952d: mov r14, rdi
    r14 = v5194;

    // 0x141699530: shr r14, 0x20
    r14 = t35;

    // 0x141699534: shr r14, cl
    r14 = t36;

    // 0x141699537: imul rdx, rax
    rdx = t37;

    // 0x14169953b: xor r14, rdi
    r14 = t38;

    // 0x14169953e: imul r14, rsi
    r14 = t39;

    // 0x14169954c: mov rsi, r8
    rsi = v5136;

    // 0x14169954f: mov r9, r8
    r9 = v5136;

    // 0x141699552: xor rsi, rax
    rsi = t40;

    // 0x141699555: imul rsi, rax
    rsi = t41;

    // 0x141699559: mov rcx, rsi
    rcx = v5251;

    // 0x14169955c: shr rcx, 0x3c
    rcx = t42;

    // 0x141699560: mov rdi, rsi
    rdi = v5251;

    // 0x141699563: shr rdi, 0x20
    rdi = t43;

    // 0x141699567: shr rdi, cl
    rdi = t44;

    // 0x14169956a: xor rdi, rsi
    rdi = t45;

    // 0x14169956d: imul rdi, rax
    rdi = t46;

    // 0x141699571: xor rdi, rdx
    rdi = t47;

    // 0x14169957e: xor rsi, rdi
    rsi = t48;

    // 0x14169958b: mov rax, r9
    rax = v5242;

    // 0x14169958e: mov rbx, r9
    rbx = v5242;

    // 0x141699591: xor rax, r8
    rax = t49;

    // 0x141699594: imul rax, r8
    rax = t50;

    // 0x141699598: mov rcx, rax
    rcx = v5320;

    // 0x14169959b: shr rcx, 0x3c
    rcx = t51;

    // 0x14169959f: mov rdi, rax
    rdi = v5320;

    // 0x1416995a2: shr rdi, 0x20
    rdi = t52;

    // 0x1416995a6: shr rdi, cl
    rdi = t53;

    // 0x1416995a9: xor rdi, rax
    rdi = t54;

    // 0x1416995ac: imul rdi, r8
    rdi = t55;

    // 0x1416995b0: xor rdi, rdx
    rdi = t56;

    // 0x1416995bd: xor rcx, rdi
    rcx = t57;

    // 0x1416995c0: xor r14, rdx
    r14 = t58;

    // 0x1416995d4: add r9, r14
    r9 = t59;

    // 0x1416995d9: or rcx, rsi
    rcx = t60;

    // 0x1416995dc: sete dil
    rdi = t61;

    // 0x1416995ea: mov rax, rbx
    rax = v5311;

    // 0x1416995ed: xor rax, rsi
    rax = t62;

    // 0x1416995f0: imul rax, rsi
    rax = t63;

    // 0x1416995f4: mov rcx, rax
    rcx = v5431;

    // 0x1416995f7: shr rcx, 0x3c
    rcx = t64;

    // 0x1416995fb: mov r8, rax
    r8 = v5431;

    // 0x1416995fe: shr r8, 0x20
    r8 = t65;

    // 0x141699602: shr r8, cl
    r8 = t66;

    // 0x14169960f: mov bl, byte ptr [rbp - 0x10]
    rbx = t67;

    // 0x141699612: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4261;

    // 0x14169961d: xor r8, rax
    r8 = t68;

    // 0x141699620: imul r8, rsi
    r8 = t69;

    // 0x141699624: xor r8, rdx
    r8 = t70;

    // 0x141699636: sete cl
    rcx = t71;

    // 0x141699639: mov rsi, rcx
    rsi = v5505;

    // 0x141699646: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3063;

    // 0x14169964d: mov rdx, r8
    rdx = v5511;

    // 0x141699650: xor rdx, rax
    rdx = t72;

    // 0x141699653: imul rdx, rax
    rdx = t73;

    // 0x141699657: mov rcx, rdx
    rcx = v5522;

    // 0x14169965a: shr rcx, 0x3c
    rcx = t74;

    // 0x14169965e: mov r14, rdx
    r14 = v5522;

    // 0x141699661: shr r14, 0x20
    r14 = t75;

    // 0x141699665: shr r14, cl
    r14 = t76;

    // 0x141699668: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4426;

    // 0x14169966c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4490;

    // 0x141699674: and esi, edi
    rsi = t77;

    // 0x141699676: mov rbx, rsi
    rbx = v5567;

    // 0x14169967d: xor r14, rdx
    r14 = t78;

    // 0x141699680: imul r14, rax
    r14 = t79;

    // 0x14169968e: mov rsi, r8
    rsi = v5511;

    // 0x141699691: xor rsi, rdx
    rsi = t80;

    // 0x141699694: imul rsi, rdx
    rsi = t81;

    // 0x141699698: mov rcx, rsi
    rcx = v5609;

    // 0x14169969b: shr rcx, 0x3c
    rcx = t82;

    // 0x14169969f: mov rax, rsi
    rax = v5609;

    // 0x1416996a2: shr rax, 0x20
    rax = t83;

    // 0x1416996a6: shr rax, cl
    rax = t84;

    // 0x1416996a9: xor rax, rsi
    rax = t85;

    // 0x1416996ac: imul rax, rdx
    rax = t86;

    // 0x1416996b0: xor rax, r14
    rax = t87;

    // 0x1416996bd: mov rsi, r8
    rsi = v5511;

    // 0x1416996c0: xor rsi, rdx
    rsi = t88;

    // 0x1416996c3: imul rsi, rdx
    rsi = t89;

    // 0x1416996c7: mov rcx, rsi
    rcx = v5667;

    // 0x1416996ca: shr rcx, 0x3c
    rcx = t90;

    // 0x1416996ce: mov rdi, rsi
    rdi = v5667;

    // 0x1416996d1: shr rdi, 0x20
    rdi = t91;

    // 0x1416996d5: shr rdi, cl
    rdi = t92;

    // 0x1416996e2: xor rcx, rax
    rcx = t93;

    // 0x1416996e5: xor rdi, rsi
    rdi = t94;

    // 0x1416996e8: imul rdi, rdx
    rdi = t95;

    // 0x1416996ec: xor rdi, r14
    rdi = t96;

    // 0x1416996f9: xor rdx, rdi
    rdx = t97;

    // 0x1416996fc: imul r9, rbx
    r9 = t98;

    // 0x141699714: sub rax, r9
    rax = t99;

    // 0x14169971f: imul rax, rsi
    rax = v5758;

    // 0x141699723: or rdx, rcx
    rdx = t100;

    // 0x141699726: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4528;

    // 0x14169972a: mov rdx, qword ptr [rbp - 8]
    rdx = v2957;

    // 0x14169972e: mov rcx, qword ptr [rcx + rdx]
    rcx = v5553;

    // 0x141699739: sete dl
    rdx = t101;

    // 0x141699746: mov rdi, r8
    rdi = v5511;

    // 0x141699749: mov rbx, r8
    rbx = v5511;

    // 0x14169974c: xor rdi, rsi
    rdi = t102;

    // 0x14169974f: imul rdi, rsi
    rdi = t103;

    // 0x141699753: mov rcx, rdi
    rcx = v5822;

    // 0x141699756: shr rcx, 0x3c
    rcx = t104;

    // 0x14169975a: mov r8, rdi
    r8 = v5822;

    // 0x14169975d: shr r8, 0x20
    r8 = t105;

    // 0x141699761: shr r8, cl
    r8 = t106;

    // 0x141699764: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4659;

    // 0x141699768: mov r15, qword ptr [rbp - 0x98]
    r15 = v4739;

    // 0x14169976f: mov r11, qword ptr [rbp - 0x80]
    r11 = v4762;

    // 0x141699777: and dl, r13b
    rdx = t107;

    // 0x14169977a: xor r8, rdi
    r8 = t108;

    // 0x14169977d: imul r8, rsi
    r8 = t109;

    // 0x141699781: xor r8, r14
    r8 = t110;

    // 0x141699796: sete sil
    rsi = t111;

    // 0x14169979a: movzx ecx, dl
    rcx = t112;

    // 0x14169979d: and esi, ecx
    rsi = t113;

    // 0x14169979f: mov r8, rsi
    r8 = v5912;

    // 0x1416997b0: mov rsi, rbx
    rsi = v5813;

    // 0x1416997b3: xor rsi, rdx
    rsi = t114;

    // 0x1416997b6: imul rsi, rdx
    rsi = t115;

    // 0x1416997ba: mov rcx, rsi
    rcx = v5943;

    // 0x1416997bd: shr rcx, 0x3c
    rcx = t116;

    // 0x1416997c1: mov rdi, rsi
    rdi = v5943;

    // 0x1416997c4: shr rdi, 0x20
    rdi = t117;

    // 0x1416997c8: shr rdi, cl
    rdi = t118;

    // 0x1416997cb: xor rdi, rsi
    rdi = t119;

    // 0x1416997ce: imul rdi, rdx
    rdi = t120;

    // 0x1416997d2: xor rdi, r14
    rdi = t121;

    // 0x1416997dc: add rax, r9
    rax = t122;

    // 0x1416997df: mov rcx, rdi
    rcx = v5983;

    // 0x1416997e2: sub rcx, rax
    rcx = t123;

    // 0x1416997ef: add rdx, rcx
    rdx = t124;

    // 0x1416997f2: imul rdx, r8
    rdx = t125;

    // 0x1416997f6: mov r8, rdx
    r8 = v6029;

    // 0x141699803: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2959;

    // 0x14169980a: mov rdi, r13
    rdi = v6037;

    // 0x14169980d: xor rdi, rdx
    rdi = t126;

    // 0x141699810: imul rdi, rdx
    rdi = t127;

    // 0x141699814: mov rcx, rdi
    rcx = v6048;

    // 0x141699817: shr rcx, 0x3c
    rcx = t128;

    // 0x14169981b: mov rsi, rdi
    rsi = v6048;

    // 0x14169981e: shr rsi, 0x20
    rsi = t129;

    // 0x141699822: shr rsi, cl
    rsi = t130;

    // 0x141699825: add r8, rax
    r8 = t131;

    // 0x141699828: xor rsi, rdi
    rsi = t132;

    // 0x14169982b: imul rsi, rdx
    rsi = t133;

    // 0x141699839: mov rdi, r13
    rdi = v6037;

    // 0x14169983c: xor rdi, rdx
    rdi = t134;

    // 0x14169983f: imul rdi, rdx
    rdi = t135;

    // 0x141699843: mov rcx, rdi
    rcx = v6107;

    // 0x141699846: shr rcx, 0x3c
    rcx = t136;

    // 0x14169984a: mov rax, rdi
    rax = v6107;

    // 0x14169984d: shr rax, 0x20
    rax = t137;

    // 0x141699851: shr rax, cl
    rax = t138;

    // 0x141699854: xor rax, rdi
    rax = t139;

    // 0x141699857: imul rax, rdx
    rax = t140;

    // 0x14169985b: mov r9, qword ptr [rbp - 0x78]
    r9 = v4847;

    // 0x14169986f: sub rdx, r8
    rdx = t141;

    // 0x141699872: mov rbx, r8
    rbx = v6077;

    // 0x141699880: mov r11, rdx
    r11 = v6183;

    // 0x141699883: xor rsi, rax
    rsi = t142;

    // 0x141699892: xor rdx, rsi
    rdx = t143;

    // 0x141699895: setne cl
    rcx = t144;

    // 0x1416998a6: mov rdi, r13
    rdi = v6037;

    // 0x1416998a9: xor rdi, rsi
    rdi = t145;

    // 0x1416998ac: imul rdi, rsi
    rdi = t146;

    // 0x1416998b0: mov rcx, rdi
    rcx = v6236;

    // 0x1416998b3: shr rcx, 0x3c
    rcx = t147;

    // 0x1416998b7: mov r8, rdi
    r8 = v6236;

    // 0x1416998ba: shr r8, 0x20
    r8 = t148;

    // 0x1416998be: shr r8, cl
    r8 = t149;

    // 0x1416998c1: xor r8, rdi
    r8 = t150;

    // 0x1416998c4: imul r8, rsi
    r8 = t151;

    // 0x1416998c8: xor r8, rax
    r8 = t152;

    // 0x1416998d7: xor rsi, r8
    rsi = t153;

    // 0x1416998da: setne cl
    rcx = t154;

    // 0x1416998eb: mov r8, r13
    r8 = v6037;

    // 0x1416998ee: xor r8, rdi
    r8 = t155;

    // 0x1416998f1: imul r8, rdi
    r8 = t156;

    // 0x1416998f5: mov rcx, r8
    rcx = v6323;

    // 0x1416998f8: shr rcx, 0x3c
    rcx = t157;

    // 0x1416998fc: mov r14, r8
    r14 = v6323;

    // 0x1416998ff: shr r14, 0x20
    r14 = t158;

    // 0x141699903: shr r14, cl
    r14 = t159;

    // 0x141699906: xor r14, r8
    r14 = t160;

    // 0x141699909: imul r14, rdi
    r14 = t161;

    // 0x14169990d: xor r14, rax
    r14 = t162;

    // 0x14169991c: xor rcx, r14
    rcx = t163;

    // 0x14169991f: setne dil
    rdi = t164;

    // 0x141699923: mov r14, rdi
    r14 = v6386;

    // 0x14169992a: or rsi, rdx
    rsi = t165;

    // 0x14169992f: or rsi, rcx
    rsi = t166;

    // 0x141699932: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4829;

    // 0x141699936: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4870;

    // 0x14169993d: mov ecx, dword ptr [rsi + rcx]
    rcx = t167;

    // 0x141699944: sete dl
    rdx = t168;

    // 0x141699947: mov rdi, rdx
    rdi = v6440;

    // 0x141699954: mov rsi, r13
    rsi = v6037;

    // 0x141699957: xor rsi, rdx
    rsi = t169;

    // 0x14169995a: imul rsi, rdx
    rsi = t170;

    // 0x14169995e: mov rcx, rsi
    rcx = v6455;

    // 0x141699961: shr rcx, 0x3c
    rcx = t171;

    // 0x141699965: mov r8, rsi
    r8 = v6455;

    // 0x141699968: shr r8, 0x20
    r8 = t172;

    // 0x14169996c: shr r8, cl
    r8 = t173;

    // 0x141699980: mov r10, rdi
    r10 = v6497;

    // 0x141699987: xor r8, rsi
    r8 = t174;

    // 0x14169998a: imul r8, rdx
    r8 = t175;

    // 0x14169998e: xor r8, rax
    r8 = t176;

    // 0x141699998: mov rax, r8
    rax = v6528;

    // 0x14169999b: sub rax, rbx
    rax = t177;

    // 0x1416999a5: mov r12, r11
    r12 = v6187;

    // 0x1416999ac: sub rax, r11
    rax = v6548;

    // 0x1416999b9: mov r15, qword ptr [rbp - 8]
    r15 = v2957;

    // 0x1416999bd: mov rdi, r15
    rdi = v6590;

    // 0x1416999c0: xor rdi, rdx
    rdi = t178;

    // 0x1416999c3: imul rdi, rdx
    rdi = t179;

    // 0x1416999c7: mov rcx, rdi
    rcx = v6601;

    // 0x1416999ca: shr rcx, 0x3c
    rcx = t180;

    // 0x1416999ce: mov rsi, rdi
    rsi = v6601;

    // 0x1416999d1: shr rsi, 0x20
    rsi = t181;

    // 0x1416999d5: shr rsi, cl
    rsi = t182;

    // 0x1416999e2: add r9, rax
    r9 = t183;

    // 0x1416999e5: xor rsi, rdi
    rsi = t184;

    // 0x1416999e8: imul rsi, rdx
    rsi = t185;

    // 0x1416999f6: mov rdi, r15
    rdi = v6590;

    // 0x1416999f9: xor rdi, rdx
    rdi = t186;

    // 0x1416999fc: imul rdi, rdx
    rdi = t187;

    // 0x141699a00: mov rcx, rdi
    rcx = v6662;

    // 0x141699a03: shr rcx, 0x3c
    rcx = t188;

    // 0x141699a07: mov rax, rdi
    rax = v6662;

    // 0x141699a0a: shr rax, 0x20
    rax = t189;

    // 0x141699a0e: shr rax, cl
    rax = t190;

    // 0x141699a11: xor rax, rdi
    rax = t191;

    // 0x141699a14: imul rax, rdx
    rax = t192;

    // 0x141699a18: xor rax, rsi
    rax = t193;

    // 0x141699a25: mov rdi, r15
    rdi = v6590;

    // 0x141699a28: xor rdi, rdx
    rdi = t194;

    // 0x141699a2b: imul rdi, rdx
    rdi = t195;

    // 0x141699a2f: mov rcx, rdi
    rcx = v6720;

    // 0x141699a32: shr rcx, 0x3c
    rcx = t196;

    // 0x141699a36: mov r8, rdi
    r8 = v6720;

    // 0x141699a39: shr r8, 0x20
    r8 = t197;

    // 0x141699a3d: shr r8, cl
    r8 = t198;

    // 0x141699a4a: xor rcx, rax
    rcx = t199;

    // 0x141699a4d: xor r8, rdi
    r8 = t200;

    // 0x141699a50: imul r8, rdx
    r8 = t201;

    // 0x141699a54: xor r8, rsi
    r8 = t202;

    // 0x141699a61: xor rax, r8
    rax = t203;

    // 0x141699a64: or rax, rcx
    rax = t204;

    // 0x141699a71: mov rdi, r15
    rdi = v6590;

    // 0x141699a74: xor rdi, rdx
    rdi = t205;

    // 0x141699a77: imul rdi, rdx
    rdi = t206;

    // 0x141699a7b: mov rcx, rdi
    rcx = v6803;

    // 0x141699a7e: shr rcx, 0x3c
    rcx = t207;

    // 0x141699a82: mov r8, rdi
    r8 = v6803;

    // 0x141699a85: shr r8, 0x20
    r8 = t208;

    // 0x141699a89: shr r8, cl
    r8 = t209;

    // 0x141699a8c: xor r8, rdi
    r8 = t210;

    // 0x141699a8f: imul r8, rdx
    r8 = t211;

    // 0x141699a93: xor r8, rsi
    r8 = t212;

    // 0x141699aa0: xor rcx, r8
    rcx = t213;

    // 0x141699aa7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3648;

    // 0x141699aae: mov r11, qword ptr [rbp - 0x38]
    r11 = v5082;

    // 0x141699ab9: add rdi, rbx
    rdi = v6168;

    // 0x141699ac6: sub r10, rdi
    r10 = t214;

    // 0x141699ad5: or rcx, rax
    rcx = t215;

    // 0x141699add: sete al
    rax = t216;

    // 0x141699aec: mov rcx, r11
    rcx = v6867;

    // 0x141699aff: mov r11d, r14d
    r11 = t217;

    // 0x141699b02: or r11b, byte ptr [rbp - 0x18]
    r11 = t218;

    // 0x141699b06: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6299;

    // 0x141699b0a: mov r14d, edx
    r14 = t219;

    // 0x141699b0d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3537;

    // 0x141699b14: or r14b, dl
    r14 = t220;

    // 0x141699b17: or r14b, r11b
    r14 = t221;

    // 0x141699b1e: and r14b, cl
    r14 = t222;

    // 0x141699b21: mov rdx, rax
    rdx = v6924;

    // 0x141699b28: mov r8, rax
    r8 = v6924;

    // 0x141699b2b: or r8, r13
    r8 = v6896;

    // 0x141699b2e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2818;

    // 0x141699b35: sub rcx, r15
    rcx = t223;

    // 0x141699b38: movzx eax, r14b
    rax = t224;

    // 0x141699b3c: or rax, r8
    rax = v7032;

    // 0x141699b3f: imul rax, rcx
    rax = t225;

    // 0x141699b4d: mov r14, r15
    r14 = v6590;

    // 0x141699b50: xor r14, r11
    r14 = t226;

    // 0x141699b53: imul r14, r11
    r14 = t227;

    // 0x141699b57: mov rcx, r14
    rcx = v7056;

    // 0x141699b5a: shr rcx, 0x3c
    rcx = t228;

    // 0x141699b5e: mov r13, r14
    r13 = v7056;

    // 0x141699b61: shr r13, 0x20
    r13 = t229;

    // 0x141699b65: shr r13, cl
    r13 = t230;

    // 0x141699b68: add rax, r15
    rax = t231;

    // 0x141699b7c: mov r15, qword ptr [rbp - 0x90]
    r15 = v4606;

    // 0x141699b83: mov rcx, qword ptr [rcx + r15]
    rcx = v5853;

    // 0x141699b87: xor r13, r14
    r13 = t232;

    // 0x141699b8a: imul r13, r11
    r13 = t233;

    // 0x141699b8e: xor r13, rsi
    r13 = t234;

    // 0x141699b95: mov rsi, r13
    rsi = v7121;

    // 0x141699b98: sub rsi, qword ptr [rbp - 0x118]
    rsi = t235;

    // 0x141699b9f: sub rsi, qword ptr [rbp - 0x60]
    rsi = v7141;

    // 0x141699ba3: sub rsi, r9
    rsi = v7149;

    // 0x141699ba6: sub rsi, r10
    rsi = v7157;

    // 0x141699bb3: add r9, rsi
    r9 = t236;

    // 0x141699bb6: add rdi, qword ptr [rbp - 0x110]
    rdi = t237;

    // 0x141699bbd: add rdi, r10
    rdi = v7183;

    // 0x141699bca: add rsi, rdi
    rsi = t238;

    // 0x141699bd1: add rsi, r9
    rsi = v7201;

    // 0x141699bd8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5766;

    // 0x141699bdc: mov rdx, rdi
    rdx = v7232;

    // 0x141699bdf: mov r11, qword ptr [rbp - 0x40]
    r11 = v6170;

    // 0x141699be3: or rdx, r11
    rdx = v7234;

    // 0x141699be6: mov rax, qword ptr [rbp - 0x30]
    rax = v6497;

    // 0x141699bea: or rdx, rax
    rdx = v7238;

    // 0x141699bed: or rdx, r8
    rdx = v7247;

    // 0x141699bf0: mov r14, r8
    r14 = v7013;

    // 0x141699bf7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5567;

    // 0x141699bfb: mov r9, rsi
    r9 = v7274;

    // 0x141699bfe: mov r10, qword ptr [rbp - 0x48]
    r10 = v5912;

    // 0x141699c02: or r9, r10
    r9 = t239;

    // 0x141699c05: or r9, rdx
    r9 = t240;

    // 0x141699c08: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2959;

    // 0x141699c0f: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2805;

    // 0x141699c16: sub r8, rdx
    r8 = t241;

    // 0x141699c19: imul r8, r9
    r8 = t242;

    // 0x141699c24: add r8, rdx
    r8 = t243;

    // 0x141699c2e: sub rdx, rcx
    rdx = t244;

    // 0x141699c31: imul rdx, rsi
    rdx = t245;

    // 0x141699c35: add rdx, rcx
    rdx = t246;

    // 0x141699c38: mov r8, qword ptr [rbp - 0x58]
    r8 = v2972;

    // 0x141699c3c: mov rcx, r8
    rcx = v7360;

    // 0x141699c3f: sub rcx, rdx
    rcx = t247;

    // 0x141699c42: add rcx, r12
    rcx = t248;

    // 0x141699c45: or r10, rdi
    r10 = t249;

    // 0x141699c4f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3011;

    // 0x141699c56: sub rsi, rdx
    rsi = t250;

    // 0x141699c59: imul rsi, r10
    rsi = t251;

    // 0x141699c5d: sub rcx, rsi
    rcx = t252;

    // 0x141699c6a: add rdi, rcx
    rdi = t253;

    // 0x141699c7f: sub rcx, rdx
    rcx = t254;

    // 0x141699c82: sub rcx, rsi
    rcx = t255;

    // 0x141699c85: sub rcx, rdi
    rcx = v7448;

    // 0x141699c92: add r8, rcx
    r8 = t256;

    // 0x141699c95: sub rbx, rdx
    rbx = t257;

    // 0x141699c98: lea rcx, [rdx + rsi]
    rcx = t258;

    // 0x141699c9c: sub rbx, rsi
    rbx = t259;

    // 0x141699c9f: add rcx, rdi
    rcx = v7482;

    // 0x141699ca2: sub rbx, rdi
    rbx = v7484;

    // 0x141699ca9: add rcx, r8
    rcx = v7492;

    // 0x141699cac: sub rbx, r8
    rbx = v7500;

    // 0x141699cb9: add r12, rbx
    r12 = t260;

    // 0x141699cc0: add r12, rcx
    r12 = v7512;

    // 0x141699ccd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2879;

    // 0x141699d00: imul rcx, r9
    rcx = t261;

    // 0x141699d04: add rdx, rcx
    rdx = t262;

    // 0x141699d0b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3050;

    // 0x141699d12: mov ecx, eax
    rcx = t263;

    // 0x141699d14: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2959;

    // 0x141699d1b: and ecx, edx
    rcx = t264;

    // 0x141699d1d: add ecx, ecx
    rcx = t265;

    // 0x141699d1f: lea r11d, [rax + rdx]
    r11 = t266;

    // 0x141699d23: mov rsi, rax
    rsi = v7607;

    // 0x141699d26: mov eax, r11d
    rax = t266;

    // 0x141699d29: sub r11d, ecx
    r11 = t267;

    // 0x141699d2c: mov r10, rsi
    r10 = v7634;

    // 0x141699d2f: mov r8, rsi
    r8 = v7634;

    // 0x141699d32: shr r10, 0x18
    r10 = t268;

    // 0x141699d36: mov rcx, rdx
    rcx = v7612;

    // 0x141699d39: shr rcx, 0x18
    rcx = t269;

    // 0x141699d3d: and r10d, ecx
    r10 = t270;

    // 0x141699d46: mov esi, edx
    rsi = t271;

    // 0x141699d48: and esi, r13d
    rsi = t272;

    // 0x141699d4b: and eax, r13d
    rax = t273;

    // 0x141699d4e: and r11d, r13d
    r11 = t274;

    // 0x141699d51: mov rcx, rdx
    rcx = v7612;

    // 0x141699d54: shr rcx, 0x19
    rcx = t275;

    // 0x141699d58: mov rdi, r8
    rdi = v7649;

    // 0x141699d5b: mov r15, r8
    r15 = v7649;

    // 0x141699d5e: shr rdi, 0x19
    rdi = t276;

    // 0x141699d62: lea r8d, [rdi + rcx]
    r8 = t277;

    // 0x141699d66: and ecx, r13d
    rcx = t278;

    // 0x141699d6d: seta bl
    rbx = t279;

    // 0x141699d76: seta r14b
    r14 = t280;

    // 0x141699d7a: add r8d, ebx
    r8 = t281;

    // 0x141699d7d: mov r9d, r8d
    r9 = t281;

    // 0x141699d80: and r9d, r13d
    r9 = t282;

    // 0x141699d83: sub r8d, r10d
    r8 = t283;

    // 0x141699d86: sub r8d, r14d
    r8 = t284;

    // 0x141699d89: and r13d, r8d
    r13 = t285;

    // 0x141699d8c: shl r8, 0x19
    r8 = t286;

    // 0x141699d90: or r11, r8
    r11 = t287;

    // 0x141699d93: mov rsi, r15
    rsi = v7715;

    // 0x141699d96: mov r8, r15
    r8 = v7715;

    // 0x141699d99: shr r8, 0x31
    r8 = t288;

    // 0x141699d9d: mov rax, rdx
    rax = v7612;

    // 0x141699da0: mov r15, rdx
    r15 = v7612;

    // 0x141699da3: shr rax, 0x31
    rax = t289;

    // 0x141699da7: and r8d, eax
    r8 = t290;

    // 0x141699daa: shr r15, 0x32
    r15 = t291;

    // 0x141699dae: mov rax, rsi
    rax = v7828;

    // 0x141699db1: shr rax, 0x32
    rax = t292;

    // 0x141699dba: seta dl
    rdx = t293;

    // 0x141699dbd: add edi, ebx
    rdi = t294;

    // 0x141699dc7: sete cl
    rcx = t295;

    // 0x141699dca: and ecx, ebx
    rcx = t296;

    // 0x141699dcc: or ecx, edx
    rcx = t297;

    // 0x141699dd3: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2831;

    // 0x141699dda: mov r9, qword ptr [rbp - 8]
    r9 = v7213;

    // 0x141699de5: mov rsi, qword ptr [rbp - 0x120]
    rsi = v7085;

    // 0x141699df0: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7321;

    // 0x141699dfe: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7588;

    // 0x141699e09: mov r12, rdi
    r12 = v7947;

    // 0x141699e0c: seta dl
    rdx = t298;

    // 0x141699e0f: add r10d, r14d
    r10 = t299;

    // 0x141699e12: neg r10d
    r10 = t300;

    // 0x141699e1e: sete dil
    rdi = t301;

    // 0x141699e22: and edi, r14d
    rdi = t302;

    // 0x141699e25: or edi, edx
    rdi = t303;

    // 0x141699e27: add edi, r8d
    rdi = t304;

    // 0x141699e2a: add eax, r15d
    rax = t305;

    // 0x141699e2d: add eax, ecx
    rax = t306;

    // 0x141699e2f: sub eax, edi
    rax = t307;

    // 0x141699e3b: and rcx, r11
    rcx = t308;

    // 0x141699e3e: shl rax, 0x32
    rax = t309;

    // 0x141699e42: or rcx, rax
    rcx = t310;

    // 0x141699e45: mov rax, rcx
    rax = v8118;

    // 0x141699e48: mov rsi, qword ptr [rbp - 0x138]
    rsi = v2985;

    // 0x141699e4f: sub rax, rsi
    rax = t311;

    // 0x141699e52: mov r14, qword ptr [rbp - 0x40]
    r14 = v6170;

    // 0x141699e64: imul rdx, rcx
    rdx = t312;

    // 0x141699e68: sub rdx, rsi
    rdx = t313;

    // 0x141699e6b: sub rdx, rax
    rdx = v8149;

    // 0x141699e6e: mov r10, qword ptr [rbp - 0x30]
    r10 = v6497;

    // 0x141699e76: add rdx, rax
    rdx = v8139;

    // 0x141699e79: add rsi, rdx
    rsi = v8127;

    // 0x141699e7f: mov r15, qword ptr [rbp - 0x20]
    r15 = v7013;

    // 0x141699e87: add rdx, rsi
    rdx = v8179;

    // 0x141699e9c: mov r13, qword ptr [rbp - 0x58]
    r13 = v2972;

    // 0x141699ea4: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2998;

    // 0x141699eab: add rdx, rax
    rdx = v8224;

    // 0x141699ebc: imul r8, qword ptr [rbp - 0x28]
    r8 = t314;

    // 0x141699ec1: sub rdi, r8
    rdi = t315;

    // 0x141699ec4: add rax, rdi
    rax = t316;

    // 0x141699ec7: add rdi, rdx
    rdi = t317;

    // 0x141699ed8: add r8, rdx
    r8 = t318;

    // 0x141699ee5: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3713;

    // 0x141699ef0: add rsi, rax
    rsi = v8254;

    // 0x141699ef3: add rdx, rax
    rdx = v8254;

    // 0x141699ef6: mov r9, qword ptr [rbp - 0x80]
    r9 = v6427;

    // 0x141699efa: add rax, r9
    rax = t319;

    // 0x141699efd: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7380;

    // 0x141699f04: imul rax, r11
    rax = t320;

    // 0x141699f08: sub rsi, rax
    rsi = t321;

    // 0x141699f0b: sub rdx, rax
    rdx = t322;

    // 0x141699f0e: sub rdi, rax
    rdi = t323;

    // 0x141699f11: add r8, rax
    r8 = t324;

    // 0x141699f18: sub rdx, rsi
    rdx = v8332;

    // 0x141699f1b: sub rdi, rsi
    rdi = v8340;

    // 0x141699f1e: add r8, rsi
    r8 = v8348;

    // 0x141699f25: sub rdi, rdx
    rdi = v8368;

    // 0x141699f28: add r8, rdx
    r8 = v8376;

    // 0x141699f35: add rax, r8
    rax = t325;

    // 0x141699f3c: add rax, rdi
    rax = v8406;

    // 0x141699f47: mov rax, qword ptr [rbp - 0x68]
    rax = v6386;

    // 0x141699f4b: or rax, qword ptr [rbp - 0x18]
    rax = t326;

    // 0x141699f4f: or rax, qword ptr [rbp - 0x50]
    rax = t327;

    // 0x141699f53: or rax, qword ptr [rbp - 0xc8]
    rax = t328;

    // 0x141699f5a: or rax, r15
    rax = v8453;

    // 0x141699f5d: mov rdx, rax
    rdx = v8460;

    // 0x141699f6a: imul rax, rdx
    rax = t329;

    // 0x141699f78: add rdx, rax
    rdx = t330;

    // 0x141699f7b: imul rdx, qword ptr [rbp - 0xd8]
    rdx = t331;

    // 0x141699f8b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3050;

    // 0x141699f92: lea rax, [r9 + rsi]
    rax = t332;

    // 0x141699fa0: and rax, rdx
    rax = t333;

    // 0x141699fa3: mov rdx, rsi
    rdx = v8500;

    // 0x141699fa6: shr rdx, 0x2a
    rdx = t334;

    // 0x141699fad: adc edx, 0
    rdx = t335;

    // 0x141699fb0: shl rdx, 0x2a
    rdx = t336;

    // 0x141699fb4: sub rax, rsi
    rax = t337;

    // 0x141699fb7: add rax, rdx
    rax = t338;

    // 0x141699fba: imul rax, r11
    rax = t339;

    // 0x141699fbe: mov rdi, r11
    rdi = v8318;

    // 0x141699fc1: add rsi, rax
    rsi = t340;

    // 0x141699fce: imul rdx, rcx
    rdx = t341;

    // 0x141699fd2: sub rcx, rsi
    rcx = t342;

    // 0x141699fd9: sub rdx, rsi
    rdx = t343;

    // 0x141699fdc: add rsi, rcx
    rsi = v8568;

    // 0x141699fdf: sub rdx, rcx
    rdx = v8594;

    // 0x141699fe2: add rcx, rax
    rcx = v8562;

    // 0x141699fe9: add rsi, rdx
    rsi = v8602;

    // 0x141699fec: add rcx, rdx
    rcx = v8618;

    // 0x141699fef: neg rcx
    rcx = t344;

    // 0x141699ff6: add rcx, rsi
    rcx = v8630;

    // 0x14169a00b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2879;

    // 0x14169a02e: add rdx, qword ptr [rbp - 0xe8]
    rdx = t345;

    // 0x14169a035: add rdx, rcx
    rdx = t346;

    // 0x14169a038: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t347;

    // 0x14169a04d: add rcx, rdx
    rcx = t348;

    // 0x14169a058: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2911;

    // 0x14169a05f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3076;

    // 0x14169a066: sub r15, r11
    r15 = t349;

    // 0x14169a069: imul r15, rdi
    r15 = t350;

    // 0x14169a07a: add rcx, qword ptr [rbp - 0x128]
    rcx = t351;

    // 0x14169a081: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5567;

    // 0x14169a085: imul rcx, rbx
    rcx = t352;

    // 0x14169a089: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5983;

    // 0x14169a090: sub rdx, rcx
    rdx = t353;

    // 0x14169a09d: add rax, rdx
    rax = t354;

    // 0x14169a0a0: mov r9, qword ptr [rbp - 0x48]
    r9 = v5912;

    // 0x14169a0a4: imul rax, r9
    rax = t355;

    // 0x14169a0a8: add rax, rcx
    rax = t356;

    // 0x14169a0ab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6528;

    // 0x14169a0b2: sub rcx, rax
    rcx = t357;

    // 0x14169a0bf: add rdx, rcx
    rdx = t358;

    // 0x14169a0cc: imul rdi, rbx
    rdi = t359;

    // 0x14169a0da: add rsi, rdi
    rsi = t360;

    // 0x14169a0dd: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8844;

    // 0x14169a0e2: sub rdi, rsi
    rdi = t361;

    // 0x14169a0ef: add r8, rdi
    r8 = t362;

    // 0x14169a0f2: imul r8, r9
    r8 = t363;

    // 0x14169a0f6: mov rcx, r10
    rcx = v8165;

    // 0x14169a0fd: sub rdi, r8
    rdi = t364;

    // 0x14169a10a: add r9, rdi
    r9 = t365;

    // 0x14169a111: sub rdi, r9
    rdi = v8884;

    // 0x14169a11e: add r10, rdi
    r10 = t366;

    // 0x14169a125: or rcx, r14
    rcx = v8137;

    // 0x14169a128: add r11, r15
    r11 = t367;

    // 0x14169a12b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5794;

    // 0x14169a132: sub r14, r11
    r14 = t368;

    // 0x14169a139: add r11, r14
    r11 = v8935;

    // 0x14169a13c: add r14, r15
    r14 = v8754;

    // 0x14169a13f: neg r14
    r14 = t369;

    // 0x14169a142: mov r15, qword ptr [rbp - 0x20]
    r15 = v7013;

    // 0x14169a14a: add r14, r11
    r14 = v8957;

    // 0x14169a15f: imul rcx, rbx
    rcx = t370;

    // 0x14169a163: add rcx, r13
    rcx = t371;

    // 0x14169a166: sub r13, rax
    r13 = t372;

    // 0x14169a169: mov rbx, r13
    rbx = v9020;

    // 0x14169a16c: sub rbx, rdx
    rbx = v9028;

    // 0x14169a179: add r14, rbx
    r14 = t373;

    // 0x14169a181: add r13, qword ptr [rbp - 0x38]
    r13 = t374;

    // 0x14169a185: sub r13, rdx
    r13 = v9052;

    // 0x14169a188: sub r13, r14
    r13 = v9060;

    // 0x14169a195: add rbx, r13
    rbx = t375;

    // 0x14169a19d: add rax, qword ptr [rbp - 0x110]
    rax = t376;

    // 0x14169a1a4: add rax, rdx
    rax = v9090;

    // 0x14169a1a7: add rax, r14
    rax = v9098;

    // 0x14169a1b4: add rdx, rax
    rdx = t377;

    // 0x14169a1b7: add rdx, rbx
    rdx = v9116;

    // 0x14169a1c2: sub rdi, r10
    rdi = v8906;

    // 0x14169a1cf: add rax, rdi
    rax = t378;

    // 0x14169a1d6: add rcx, rsi
    rcx = t379;

    // 0x14169a1d9: add rcx, r8
    rcx = t380;

    // 0x14169a1dc: add rcx, r9
    rcx = v9173;

    // 0x14169a1df: add rcx, r10
    rcx = v9181;

    // 0x14169a1e2: add rcx, rax
    rcx = v9189;

    // 0x14169a1ef: add rax, rcx
    rax = t381;

    // 0x14169a1f2: add rax, qword ptr [rbp - 8]
    rax = t382;

    // 0x14169a1fd: pop rbp
    rbp = v2057;

    // 0x14040e65c: mov rsp, r12
    rsp = v8012;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7542;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7973;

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
    rsi = v7986;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8201;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8418;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8485;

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
    rbx = v8658;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8723;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8987;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v9249;

    // 0x1401b0df3: mov r8, rcx
    r8 = v9249;

    // 0x1401b0df6: imul r8, rax
    r8 = t383;

    // 0x1401b0dfa: mov r14, r8
    r14 = v9401;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t384;

    // 0x1401b0e01: mov rcx, r8
    rcx = v9401;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t385;

    // 0x1401b0e08: mov r15, r14
    r15 = v9407;

    // 0x1401b0e0b: shr r15, cl
    r15 = t386;

    // 0x1401b0e17: xor r15, r8
    r15 = t387;

    // 0x1401b0e1a: imul r15, rax
    r15 = t388;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t389;

    // 0x1401b0e21: shr r14, cl
    r14 = t390;

    // 0x1401b0e24: xor r14, r8
    r14 = t391;

    // 0x1401b0e27: imul r14, rax
    r14 = t392;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t393;

    // 0x1401b0e38: imul rcx, r14
    rcx = t394;

    // 0x1401b0e46: xor rax, rcx
    rax = t395;

    // 0x1401b0e51: sub r8, rcx
    r8 = v9500;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t396;

    // 0x1401b0e69: neg rcx
    rcx = t397;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t398;

    // 0x1401b0e89: xor r8, rcx
    r8 = t399;

    // 0x1401b0e96: imul rcx, r15
    rcx = t400;

    // 0x1401b0ea1: neg rcx
    rcx = t401;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t402;

    // 0x1401b0eba: imul rcx, r14
    rcx = t403;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t404;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v9608;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v9596;

    // 0x14027c200: mov rax, rcx
    rax = v9623;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t405;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t406;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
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
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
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
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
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
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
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
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t442;
    *(uint8_t*)0x7fff001fef2e = t443;
    *(uint8_t*)0x7fff001fef2d = t444;
    *(uint8_t*)0x7fff001fef2c = t445;
    *(uint8_t*)0x7fff001fef2b = t446;
    *(uint8_t*)0x7fff001fef2a = t447;
    *(uint8_t*)0x7fff001fef29 = t448;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t449;
    *(uint8_t*)0x7fff001fef3e = t450;
    *(uint8_t*)0x7fff001fef3d = t451;
    *(uint8_t*)0x7fff001fef3c = t452;
    *(uint8_t*)0x7fff001fef3b = t453;
    *(uint8_t*)0x7fff001fef3a = t454;
    *(uint8_t*)0x7fff001fef39 = t455;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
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
    *(uint8_t*)0x7fff001fef67 = t463;
    *(uint8_t*)0x7fff001fef66 = t464;
    *(uint8_t*)0x7fff001fef65 = t465;
    *(uint8_t*)0x7fff001fef64 = t466;
    *(uint8_t*)0x7fff001fef63 = t467;
    *(uint8_t*)0x7fff001fef62 = t468;
    *(uint8_t*)0x7fff001fef61 = t469;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t470;
    *(uint8_t*)0x7fff001fef96 = t471;
    *(uint8_t*)0x7fff001fef95 = t472;
    *(uint8_t*)0x7fff001fef94 = t473;
    *(uint8_t*)0x7fff001fef93 = t474;
    *(uint8_t*)0x7fff001fef92 = t475;
    *(uint8_t*)0x7fff001fef91 = t476;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t477;
    *(uint8_t*)0x7fff001fef9e = t478;
    *(uint8_t*)0x7fff001fef9d = t479;
    *(uint8_t*)0x7fff001fef9c = t480;
    *(uint8_t*)0x7fff001fef9b = t481;
    *(uint8_t*)0x7fff001fef9a = t482;
    *(uint8_t*)0x7fff001fef99 = t483;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14044e9f9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426285a2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426285b3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141698cf1: push rbp
    *(uint8_t*)0x7fff001fee37 = t463;
    *(uint8_t*)0x7fff001fee36 = t464;
    *(uint8_t*)0x7fff001fee35 = t465;
    *(uint8_t*)0x7fff001fee34 = t466;
    *(uint8_t*)0x7fff001fee33 = t467;
    *(uint8_t*)0x7fff001fee32 = t468;
    *(uint8_t*)0x7fff001fee31 = t469;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141698d00: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xaa;
    *(uint8_t*)0x7fff001fed26 = 0x77;
    *(uint8_t*)0x7fff001fed25 = 0x54;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint8_t*)0x7fff001fed23 = 0xa7;
    *(uint8_t*)0x7fff001fed22 = 0x8b;
    *(uint8_t*)0x7fff001fed21 = 0x97;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x141698d0c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141698d18: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t498;
    *(uint8_t*)0x7fff001fed8e = t499;
    *(uint8_t*)0x7fff001fed8d = t500;
    *(uint8_t*)0x7fff001fed8c = t501;
    *(uint8_t*)0x7fff001fed8b = t502;
    *(uint8_t*)0x7fff001fed8a = t503;
    *(uint8_t*)0x7fff001fed89 = t504;
    *(uint64_t*)0x7fff001fed88 = v2818;

    // 0x141698d41: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1ec09a988888df23;

    // 0x141698d54: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1ec09a988888df24;

    // 0x141698d86: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2911;

    // 0x141698d9a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x141698dac: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t505;
    *(uint8_t*)0x7fff001fed7e = t506;
    *(uint8_t*)0x7fff001fed7d = t507;
    *(uint8_t*)0x7fff001fed7c = t508;
    *(uint8_t*)0x7fff001fed7b = t509;
    *(uint8_t*)0x7fff001fed7a = t510;
    *(uint8_t*)0x7fff001fed79 = t511;
    *(uint64_t*)0x7fff001fed78 = v2959;

    // 0x141698dba: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v2972;

    // 0x141698dc5: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t512;
    *(uint8_t*)0x7fff001fecfe = t513;
    *(uint8_t*)0x7fff001fecfd = t514;
    *(uint8_t*)0x7fff001fecfc = t515;
    *(uint8_t*)0x7fff001fecfb = t516;
    *(uint8_t*)0x7fff001fecfa = t517;
    *(uint8_t*)0x7fff001fecf9 = t518;
    *(uint64_t*)0x7fff001fecf8 = v2985;

    // 0x141698dd3: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2998;

    // 0x141698de1: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t519;
    *(uint8_t*)0x7fff001fed5e = t520;
    *(uint8_t*)0x7fff001fed5d = t521;
    *(uint8_t*)0x7fff001fed5c = t522;
    *(uint8_t*)0x7fff001fed5b = t523;
    *(uint8_t*)0x7fff001fed5a = t524;
    *(uint8_t*)0x7fff001fed59 = t525;
    *(uint64_t*)0x7fff001fed58 = v3011;

    // 0x141698def: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v3024;

    // 0x141698dfa: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t533;
    *(uint8_t*)0x7fff001fee1e = t534;
    *(uint8_t*)0x7fff001fee1d = t535;
    *(uint8_t*)0x7fff001fee1c = t536;
    *(uint8_t*)0x7fff001fee1b = t537;
    *(uint8_t*)0x7fff001fee1a = t538;
    *(uint8_t*)0x7fff001fee19 = t539;
    *(uint64_t*)0x7fff001fee18 = v3037;

    // 0x141698e05: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t540;
    *(uint8_t*)0x7fff001fed66 = t541;
    *(uint8_t*)0x7fff001fed65 = t542;
    *(uint8_t*)0x7fff001fed64 = t543;
    *(uint8_t*)0x7fff001fed63 = t544;
    *(uint8_t*)0x7fff001fed62 = t545;
    *(uint8_t*)0x7fff001fed61 = t546;
    *(uint64_t*)0x7fff001fed60 = v3050;

    // 0x141698e13: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t547;
    *(uint8_t*)0x7fff001fed4e = t548;
    *(uint8_t*)0x7fff001fed4d = t549;
    *(uint8_t*)0x7fff001fed4c = t550;
    *(uint8_t*)0x7fff001fed4b = t551;
    *(uint8_t*)0x7fff001fed4a = t552;
    *(uint8_t*)0x7fff001fed49 = t553;
    *(uint64_t*)0x7fff001fed48 = v3063;

    // 0x141698e21: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t554;
    *(uint8_t*)0x7fff001fed46 = t555;
    *(uint8_t*)0x7fff001fed45 = t556;
    *(uint8_t*)0x7fff001fed44 = t557;
    *(uint8_t*)0x7fff001fed43 = t558;
    *(uint8_t*)0x7fff001fed42 = t559;
    *(uint8_t*)0x7fff001fed41 = t560;
    *(uint64_t*)0x7fff001fed40 = v3076;

    // 0x141698e32: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fed57 = t526;
    *(uint8_t*)0x7fff001fed56 = t527;
    *(uint8_t*)0x7fff001fed55 = t528;
    *(uint8_t*)0x7fff001fed54 = t529;
    *(uint8_t*)0x7fff001fed53 = t530;
    *(uint8_t*)0x7fff001fed52 = t531;
    *(uint8_t*)0x7fff001fed51 = t532;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x141698e6a: mov qword ptr [rdx + rax], r15
    *(uint8_t*)0x7fff001fed57 = t561;
    *(uint8_t*)0x7fff001fed56 = t562;
    *(uint8_t*)0x7fff001fed55 = t563;
    *(uint8_t*)0x7fff001fed54 = t564;
    *(uint8_t*)0x7fff001fed53 = t565;
    *(uint8_t*)0x7fff001fed52 = t566;
    *(uint8_t*)0x7fff001fed51 = t567;
    *(uint64_t*)0x7fff001fed50 = v2957;

    // 0x141698e6e: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t561;
    *(uint8_t*)0x7fff001fee2e = t562;
    *(uint8_t*)0x7fff001fee2d = t563;
    *(uint8_t*)0x7fff001fee2c = t564;
    *(uint8_t*)0x7fff001fee2b = t565;
    *(uint8_t*)0x7fff001fee2a = t566;
    *(uint8_t*)0x7fff001fee29 = t567;
    *(uint64_t*)0x7fff001fee28 = v2957;

    // 0x141698ea6: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001fed57 = t519;
    *(uint8_t*)0x7fff001fed56 = t520;
    *(uint8_t*)0x7fff001fed55 = t521;
    *(uint8_t*)0x7fff001fed54 = t522;
    *(uint8_t*)0x7fff001fed53 = t523;
    *(uint8_t*)0x7fff001fed52 = t524;
    *(uint8_t*)0x7fff001fed51 = t525;
    *(uint64_t*)0x7fff001fed50 = v3011;

    // 0x141698ede: mov qword ptr [rdx + rax], r8
    *(uint64_t*)0x7fff001fed50 = v2911;

    // 0x141698f16: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed57 = t505;
    *(uint8_t*)0x7fff001fed56 = t506;
    *(uint8_t*)0x7fff001fed55 = t507;
    *(uint8_t*)0x7fff001fed54 = t508;
    *(uint8_t*)0x7fff001fed53 = t509;
    *(uint8_t*)0x7fff001fed52 = t510;
    *(uint8_t*)0x7fff001fed51 = t511;
    *(uint64_t*)0x7fff001fed50 = v2959;

    // 0x141698f4e: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fed57 = t547;
    *(uint8_t*)0x7fff001fed56 = t548;
    *(uint8_t*)0x7fff001fed55 = t549;
    *(uint8_t*)0x7fff001fed54 = t550;
    *(uint8_t*)0x7fff001fed53 = t551;
    *(uint8_t*)0x7fff001fed52 = t552;
    *(uint8_t*)0x7fff001fed51 = t553;
    *(uint64_t*)0x7fff001fed50 = v3063;

    // 0x141698f86: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001fed57 = t533;
    *(uint8_t*)0x7fff001fed56 = t534;
    *(uint8_t*)0x7fff001fed55 = t535;
    *(uint8_t*)0x7fff001fed54 = t536;
    *(uint8_t*)0x7fff001fed53 = t537;
    *(uint8_t*)0x7fff001fed52 = t538;
    *(uint8_t*)0x7fff001fed51 = t539;
    *(uint64_t*)0x7fff001fed50 = v3037;

    // 0x141698fbe: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xe716391f4831d81f;

    // 0x141698fc5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3537;

    // 0x141698fd8: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xe716391f4831d820;

    // 0x141698fec: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3571;

    // 0x14169901e: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x8c1eee630655df54;

    // 0x141699025: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3648;

    // 0x141699045: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3713;

    // 0x141699067: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fed57 = t568;
    *(uint8_t*)0x7fff001fed56 = t569;
    *(uint8_t*)0x7fff001fed55 = t570;
    *(uint8_t*)0x7fff001fed54 = t571;
    *(uint8_t*)0x7fff001fed53 = t572;
    *(uint8_t*)0x7fff001fed52 = t573;
    *(uint8_t*)0x7fff001fed51 = t574;
    *(uint64_t*)0x7fff001fed50 = v3740;

    // 0x141699112: mov qword ptr [r9 + r11], r8
    *(uint64_t*)0x7fff001fed50 = v3936;

    // 0x1416991ae: mov qword ptr [rax + r11], r8
    *(uint64_t*)0x7fff001fed50 = v4123;

    // 0x141699222: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4261;

    // 0x141699250: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v2877;

    // 0x14169928e: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2879;

    // 0x14169929e: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4426;

    // 0x1416992da: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v4490;

    // 0x1416992f7: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t575;
    *(uint8_t*)0x7fff001fee1e = t576;
    *(uint8_t*)0x7fff001fee1d = t577;
    *(uint8_t*)0x7fff001fee1c = t578;
    *(uint8_t*)0x7fff001fee1b = t579;
    *(uint8_t*)0x7fff001fee1a = t580;
    *(uint8_t*)0x7fff001fee19 = t581;
    *(uint64_t*)0x7fff001fee18 = v4528;

    // 0x14169933f: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4606;

    // 0x141699363: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4659;

    // 0x1416993a9: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4739;

    // 0x1416993b8: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4762;

    // 0x1416993de: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x10;

    // 0x1416993ec: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4829;

    // 0x14169940a: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4870;

    // 0x141699461: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4847;

    // 0x1416995c3: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t582;
    *(uint8_t*)0x7fff001fed0e = t583;
    *(uint8_t*)0x7fff001fed0d = t584;
    *(uint8_t*)0x7fff001fed0c = t585;
    *(uint8_t*)0x7fff001fed0b = t586;
    *(uint8_t*)0x7fff001fed0a = t587;
    *(uint8_t*)0x7fff001fed09 = t588;
    *(uint64_t*)0x7fff001fed08 = v5376;

    // 0x141699633: cmp r8, rax
    *(bytes<0>*)<sym> = t589;

    // 0x141699670: mov qword ptr [r15 + rcx], rbx
    *(uint64_t*)0x7fff001fed50 = v5553;

    // 0x141699674: and esi, edi
    *(bytes<0>*)<sym> = t590;

    // 0x141699679: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t591;
    *(uint8_t*)0x7fff001fee0e = t592;
    *(uint8_t*)0x7fff001fee0d = t593;
    *(uint8_t*)0x7fff001fee0c = t594;
    *(uint8_t*)0x7fff001fee0b = t595;
    *(uint8_t*)0x7fff001fee0a = t596;
    *(uint8_t*)0x7fff001fee09 = t597;
    *(uint64_t*)0x7fff001fee08 = v5567;

    // 0x141699703: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5082;

    // 0x14169971b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5766;

    // 0x141699732: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x10;
    *(uint8_t*)0x7fff001fed96 = 0x3a;
    *(uint8_t*)0x7fff001fed95 = 0x49;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x27;
    *(uint8_t*)0x7fff001fed92 = 0x66;
    *(uint8_t*)0x7fff001fed91 = 0xc6;
    *(uint64_t*)0x7fff001fed90 = v5794;

    // 0x141699773: mov qword ptr [r11 + rcx], r15
    *(uint8_t*)0x7fff001fed57 = 0x30;
    *(uint8_t*)0x7fff001fed56 = 0x2d;
    *(uint8_t*)0x7fff001fed55 = 0xc6;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x1b;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0xf9;
    *(uint64_t*)0x7fff001fed50 = v5853;

    // 0x14169978e: cmp r8, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x14169979a: movzx ecx, dl
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x14169979d: and esi, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1416997a2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t602;
    *(uint8_t*)0x7fff001fedee = t603;
    *(uint8_t*)0x7fff001feded = t604;
    *(uint8_t*)0x7fff001fedec = t605;
    *(uint8_t*)0x7fff001fedeb = t606;
    *(uint8_t*)0x7fff001fedea = t607;
    *(uint8_t*)0x7fff001fede9 = t608;
    *(uint64_t*)0x7fff001fede8 = v5912;

    // 0x1416997d5: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t609;
    *(uint8_t*)0x7fff001fed9e = t610;
    *(uint8_t*)0x7fff001fed9d = t611;
    *(uint8_t*)0x7fff001fed9c = t612;
    *(uint8_t*)0x7fff001fed9b = t613;
    *(uint8_t*)0x7fff001fed9a = t614;
    *(uint8_t*)0x7fff001fed99 = t615;
    *(uint64_t*)0x7fff001fed98 = v5983;

    // 0x141699878: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6170;

    // 0x141699898: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6212;

    // 0x1416998dd: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6299;

    // 0x141699926: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6386;

    // 0x14169993d: mov ecx, dword ptr [rsi + rcx]
    *(bytes<0>*)<sym> = t616;

    // 0x141699940: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t617;
    *(uint8_t*)0x7fff001fedb6 = t618;
    *(uint8_t*)0x7fff001fedb5 = t619;
    *(uint8_t*)0x7fff001fedb4 = t620;
    *(uint8_t*)0x7fff001fedb3 = v1063;
    *(uint8_t*)0x7fff001fedb2 = v1061;
    *(uint8_t*)0x7fff001fedb1 = v1059;
    *(uint64_t*)0x7fff001fedb0 = v6427;

    // 0x141699979: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v5126;

    // 0x141699983: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6497;

    // 0x141699991: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t621;
    *(uint8_t*)0x7fff001fedae = t622;
    *(uint8_t*)0x7fff001fedad = t623;
    *(uint8_t*)0x7fff001fedac = t624;
    *(uint8_t*)0x7fff001fedab = t625;
    *(uint8_t*)0x7fff001fedaa = t626;
    *(uint8_t*)0x7fff001feda9 = t627;
    *(uint64_t*)0x7fff001feda8 = v6528;

    // 0x14169999e: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t628;
    *(uint8_t*)0x7fff001fed1e = t629;
    *(uint8_t*)0x7fff001fed1d = t630;
    *(uint8_t*)0x7fff001fed1c = t631;
    *(uint8_t*)0x7fff001fed1b = t632;
    *(uint8_t*)0x7fff001fed1a = t633;
    *(uint8_t*)0x7fff001fed19 = t634;
    *(uint64_t*)0x7fff001fed18 = v6168;

    // 0x1416999a8: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6187;

    // 0x141699ad1: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6896;

    // 0x141699aff: mov r11d, r14d
    *(bytes<0>*)<sym> = t635;

    // 0x141699b0a: mov r14d, edx
    *(bytes<0>*)<sym> = t636;

    // 0x141699b24: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6924;

    // 0x141699b38: movzx eax, r14b
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x141699b6b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t639;
    *(uint8_t*)0x7fff001fed16 = t640;
    *(uint8_t*)0x7fff001fed15 = t641;
    *(uint8_t*)0x7fff001fed14 = t642;
    *(uint8_t*)0x7fff001fed13 = t643;
    *(uint8_t*)0x7fff001fed12 = t644;
    *(uint8_t*)0x7fff001fed11 = t645;
    *(uint64_t*)0x7fff001fed10 = v7085;

    // 0x141699b91: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t646;
    *(uint8_t*)0x7fff001fedfe = t647;
    *(uint8_t*)0x7fff001fedfd = t648;
    *(uint8_t*)0x7fff001fedfc = t649;
    *(uint8_t*)0x7fff001fedfb = t650;
    *(uint8_t*)0x7fff001fedfa = t651;
    *(uint8_t*)0x7fff001fedf9 = t652;
    *(uint64_t*)0x7fff001fedf8 = v7121;

    // 0x141699bd4: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t653;
    *(uint8_t*)0x7fff001fee2e = t654;
    *(uint8_t*)0x7fff001fee2d = t655;
    *(uint8_t*)0x7fff001fee2c = t656;
    *(uint8_t*)0x7fff001fee2b = t657;
    *(uint8_t*)0x7fff001fee2a = t658;
    *(uint8_t*)0x7fff001fee29 = t659;
    *(uint64_t*)0x7fff001fee28 = v7213;

    // 0x141699bf3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7013;

    // 0x141699c1d: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t660;
    *(uint8_t*)0x7fff001fed8e = t661;
    *(uint8_t*)0x7fff001fed8d = t662;
    *(uint8_t*)0x7fff001fed8c = t663;
    *(uint8_t*)0x7fff001fed8b = t664;
    *(uint8_t*)0x7fff001fed8a = t665;
    *(uint8_t*)0x7fff001fed89 = t666;
    *(uint64_t*)0x7fff001fed88 = v7287;

    // 0x141699c27: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t667;
    *(uint8_t*)0x7fff001feda6 = t668;
    *(uint8_t*)0x7fff001feda5 = t669;
    *(uint8_t*)0x7fff001feda4 = t670;
    *(uint8_t*)0x7fff001feda3 = t671;
    *(uint8_t*)0x7fff001feda2 = t672;
    *(uint8_t*)0x7fff001feda1 = t673;
    *(uint64_t*)0x7fff001feda0 = v7321;

    // 0x141699c48: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t674;
    *(uint8_t*)0x7fff001fed86 = t675;
    *(uint8_t*)0x7fff001fed85 = t676;
    *(uint8_t*)0x7fff001fed84 = t677;
    *(uint8_t*)0x7fff001fed83 = t678;
    *(uint8_t*)0x7fff001fed82 = t679;
    *(uint8_t*)0x7fff001fed81 = t680;
    *(uint64_t*)0x7fff001fed80 = v7380;

    // 0x141699d07: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t681;
    *(uint8_t*)0x7fff001fedd6 = t682;
    *(uint8_t*)0x7fff001fedd5 = t683;
    *(uint8_t*)0x7fff001fedd4 = t684;
    *(uint8_t*)0x7fff001fedd3 = t685;
    *(uint8_t*)0x7fff001fedd2 = t686;
    *(uint8_t*)0x7fff001fedd1 = t687;
    *(uint64_t*)0x7fff001fedd0 = v7588;

    // 0x141699d12: mov ecx, eax
    *(bytes<0>*)<sym> = t688;

    // 0x141699d1b: and ecx, edx
    *(bytes<0>*)<sym> = t689;

    // 0x141699d1d: add ecx, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x141699d1f: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t691;

    // 0x141699d29: sub r11d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x141699d3d: and r10d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x141699d46: mov esi, edx
    *(bytes<0>*)<sym> = t694;

    // 0x141699d48: and esi, r13d
    *(bytes<0>*)<sym> = t695;

    // 0x141699d4b: and eax, r13d
    *(bytes<0>*)<sym> = t696;

    // 0x141699d4e: and r11d, r13d
    *(bytes<0>*)<sym> = t697;

    // 0x141699d62: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x141699d66: and ecx, r13d
    *(bytes<0>*)<sym> = t699;

    // 0x141699d6b: cmp esi, eax
    *(bytes<0>*)<sym> = t700;

    // 0x141699d73: cmp r11d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x141699d7a: add r8d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x141699d80: and r9d, r13d
    *(bytes<0>*)<sym> = t703;

    // 0x141699d83: sub r8d, r10d
    *(bytes<0>*)<sym> = t704;

    // 0x141699d86: sub r8d, r14d
    *(bytes<0>*)<sym> = t705;

    // 0x141699d89: and r13d, r8d
    *(bytes<0>*)<sym> = t706;

    // 0x141699da7: and r8d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x141699db7: cmp ecx, r9d
    *(bytes<0>*)<sym> = t708;

    // 0x141699dbd: add edi, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x141699dc1: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t710;

    // 0x141699dca: and ecx, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x141699dcc: or ecx, edx
    *(bytes<0>*)<sym> = t712;

    // 0x141699dd0: cmp r13d, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x141699dde: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t714;
    *(uint8_t*)0x7fff001fee46 = t715;
    *(uint8_t*)0x7fff001fee45 = t716;
    *(uint8_t*)0x7fff001fee44 = t717;
    *(uint8_t*)0x7fff001fee43 = t718;
    *(uint8_t*)0x7fff001fee42 = t719;
    *(uint8_t*)0x7fff001fee41 = t720;
    *(uint64_t*)0x7fff001fee40 = v7949;

    // 0x141699de1: mov qword ptr [rdi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t721;
    *(uint8_t*)0x7fff001fee4e = t722;
    *(uint8_t*)0x7fff001fee4d = t723;
    *(uint8_t*)0x7fff001fee4c = t724;
    *(uint8_t*)0x7fff001fee4b = t725;
    *(uint8_t*)0x7fff001fee4a = t726;
    *(uint8_t*)0x7fff001fee49 = t727;
    *(uint64_t*)0x7fff001fee48 = v7542;

    // 0x141699dec: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t728;
    *(uint8_t*)0x7fff001fee76 = t729;
    *(uint8_t*)0x7fff001fee75 = t730;
    *(uint8_t*)0x7fff001fee74 = t731;
    *(uint8_t*)0x7fff001fee73 = t732;
    *(uint8_t*)0x7fff001fee72 = t733;
    *(uint8_t*)0x7fff001fee71 = t734;
    *(uint64_t*)0x7fff001fee70 = v7973;

    // 0x141699df7: mov qword ptr [rdi + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t735;
    *(uint8_t*)0x7fff001feece = t736;
    *(uint8_t*)0x7fff001feecd = t737;
    *(uint8_t*)0x7fff001feecc = t738;
    *(uint8_t*)0x7fff001feecb = t739;
    *(uint8_t*)0x7fff001feeca = t740;
    *(uint8_t*)0x7fff001feec9 = t741;
    *(uint64_t*)0x7fff001feec8 = v7986;

    // 0x141699e02: mov qword ptr [rdi + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t742;
    *(uint8_t*)0x7fff001feeee = t743;
    *(uint8_t*)0x7fff001feeed = t744;
    *(uint8_t*)0x7fff001feeec = t745;
    *(uint8_t*)0x7fff001feeeb = t746;
    *(uint8_t*)0x7fff001feeea = t747;
    *(uint8_t*)0x7fff001feee9 = t748;
    *(uint64_t*)0x7fff001feee8 = v7999;

    // 0x141699e0f: add r10d, r14d
    *(bytes<0>*)<sym> = t749;

    // 0x141699e12: neg r10d
    *(bytes<0>*)<sym> = t750;

    // 0x141699e17: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t751;

    // 0x141699e22: and edi, r14d
    *(bytes<0>*)<sym> = t752;

    // 0x141699e25: or edi, edx
    *(bytes<0>*)<sym> = t753;

    // 0x141699e27: add edi, r8d
    *(bytes<0>*)<sym> = t754;

    // 0x141699e2a: add eax, r15d
    *(bytes<0>*)<sym> = t755;

    // 0x141699e2d: add eax, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x141699e2f: sub eax, edi
    *(bytes<0>*)<sym> = t757;

    // 0x141699e8a: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t758;
    *(uint8_t*)0x7fff001fef2e = t759;
    *(uint8_t*)0x7fff001fef2d = t760;
    *(uint8_t*)0x7fff001fef2c = t761;
    *(uint8_t*)0x7fff001fef2b = t762;
    *(uint8_t*)0x7fff001fef2a = t763;
    *(uint8_t*)0x7fff001fef29 = t764;
    *(uint64_t*)0x7fff001fef28 = v8201;

    // 0x141699f3f: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t765;
    *(uint8_t*)0x7fff001fef36 = t766;
    *(uint8_t*)0x7fff001fef35 = t767;
    *(uint8_t*)0x7fff001fef34 = t768;
    *(uint8_t*)0x7fff001fef33 = t769;
    *(uint8_t*)0x7fff001fef32 = t770;
    *(uint8_t*)0x7fff001fef31 = t771;
    *(uint64_t*)0x7fff001fef30 = v8418;

    // 0x141699f83: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t772;
    *(uint8_t*)0x7fff001fef3e = t773;
    *(uint8_t*)0x7fff001fef3d = t774;
    *(uint8_t*)0x7fff001fef3c = t775;
    *(uint8_t*)0x7fff001fef3b = t776;
    *(uint8_t*)0x7fff001fef3a = t777;
    *(uint8_t*)0x7fff001fef39 = t778;
    *(uint64_t*)0x7fff001fef38 = v8485;

    // 0x141699faa: cmp rax, r9
    *(bytes<0>*)<sym> = t779;

    // 0x141699fad: adc edx, 0
    *(bytes<0>*)<sym> = t780;

    // 0x141699ff9: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t781;
    *(uint8_t*)0x7fff001fef96 = t782;
    *(uint8_t*)0x7fff001fef95 = t783;
    *(uint8_t*)0x7fff001fef94 = t784;
    *(uint8_t*)0x7fff001fef93 = t785;
    *(uint8_t*)0x7fff001fef92 = t786;
    *(uint8_t*)0x7fff001fef91 = t787;
    *(uint64_t*)0x7fff001fef90 = v8658;

    // 0x14169a050: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t788;
    *(uint8_t*)0x7fff001fef9e = t789;
    *(uint8_t*)0x7fff001fef9d = t790;
    *(uint8_t*)0x7fff001fef9c = t791;
    *(uint8_t*)0x7fff001fef9b = t792;
    *(uint8_t*)0x7fff001fef9a = t793;
    *(uint8_t*)0x7fff001fef99 = t794;
    *(uint64_t*)0x7fff001fef98 = v8723;

    // 0x14169a14d: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t795;
    *(uint8_t*)0x7fff001fefb6 = t796;
    *(uint8_t*)0x7fff001fefb5 = t797;
    *(uint8_t*)0x7fff001fefb4 = t798;
    *(uint8_t*)0x7fff001fefb3 = t799;
    *(uint8_t*)0x7fff001fefb2 = t800;
    *(uint8_t*)0x7fff001fefb1 = t801;
    *(uint64_t*)0x7fff001fefb0 = v8987;

    // 0x14169a1ba: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t802;
    *(uint8_t*)0x7fff001fefde = t803;
    *(uint8_t*)0x7fff001fefdd = t804;
    *(uint8_t*)0x7fff001fefdc = t805;
    *(uint8_t*)0x7fff001fefdb = t806;
    *(uint8_t*)0x7fff001fefda = t807;
    *(uint8_t*)0x7fff001fefd9 = t808;
    *(uint64_t*)0x7fff001fefd8 = v9124;

    // 0x14040e65f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14040e664;

    // 0x14040e66c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14040e670;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t809;
    *(uint8_t*)0x7fff001feff6 = t810;
    *(uint8_t*)0x7fff001feff5 = t811;
    *(uint8_t*)0x7fff001feff4 = t812;
    *(uint8_t*)0x7fff001feff3 = t813;
    *(uint8_t*)0x7fff001feff2 = t814;
    *(uint8_t*)0x7fff001feff1 = t815;
    *(uint64_t*)0x7fff001feff0 = v9285;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t816;
    *(uint8_t*)0x7fff001fefee = t817;
    *(uint8_t*)0x7fff001fefed = t818;
    *(uint8_t*)0x7fff001fefec = t819;
    *(uint8_t*)0x7fff001fefeb = t820;
    *(uint8_t*)0x7fff001fefea = t821;
    *(uint8_t*)0x7fff001fefe9 = t822;
    *(uint64_t*)0x7fff001fefe8 = v9261;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t823;
    *(uint8_t*)0x7fff001fefe6 = t824;
    *(uint8_t*)0x7fff001fefe5 = t825;
    *(uint8_t*)0x7fff001fefe4 = t826;
    *(uint8_t*)0x7fff001fefe3 = t827;
    *(uint8_t*)0x7fff001fefe2 = t828;
    *(uint8_t*)0x7fff001fefe1 = t829;
    *(uint64_t*)0x7fff001fefe0 = v9269;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t830;
    *(uint8_t*)0x7fff001fefde = t831;
    *(uint8_t*)0x7fff001fefdd = t832;
    *(uint8_t*)0x7fff001fefdc = t833;
    *(uint8_t*)0x7fff001fefdb = t834;
    *(uint8_t*)0x7fff001fefda = t835;
    *(uint8_t*)0x7fff001fefd9 = t836;
    *(uint64_t*)0x7fff001fefd8 = v9301;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t837;
    *(uint8_t*)0x7fff001fefd6 = t838;
    *(uint8_t*)0x7fff001fefd5 = t839;
    *(uint8_t*)0x7fff001fefd4 = t840;
    *(uint8_t*)0x7fff001fefd3 = t841;
    *(uint8_t*)0x7fff001fefd2 = t842;
    *(uint8_t*)0x7fff001fefd1 = t843;
    *(uint64_t*)0x7fff001fefd0 = v9299;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v9305;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v9507;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t844;
    *(uint8_t*)0xbd3692db420d234d = t845;
    *(uint8_t*)0xbd3692db420d234c = t846;
    *(uint8_t*)0xbd3692db420d234b = t847;
    *(uint8_t*)0xbd3692db420d234a = t848;
    *(uint8_t*)0xbd3692db420d2349 = t849;
    *(uint8_t*)0xbd3692db420d2348 = t850;
    *(uint64_t*)0xbd3692db420d2347 = t851;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t852;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t853;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t854;
    *(uint8_t*)0x7fff001fefa6 = t855;
    *(uint8_t*)0x7fff001fefa5 = t856;
    *(uint8_t*)0x7fff001fefa4 = t857;
    *(uint8_t*)0x7fff001fefa3 = t858;
    *(uint8_t*)0x7fff001fefa2 = t859;
    *(uint8_t*)0x7fff001fefa1 = t860;
    *(uint64_t*)0x7fff001fefa0 = v9596;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v9648;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t861;
    *(uint8_t*)0x7fff001fef8e = t862;
    *(uint8_t*)0x7fff001fef8d = t863;
    *(uint8_t*)0x7fff001fef8c = t864;
    *(uint8_t*)0x7fff001fef8b = t865;
    *(uint8_t*)0x7fff001fef8a = t866;
    *(uint8_t*)0x7fff001fef89 = t867;
    *(uint64_t*)0x7fff001fef88 = v9615;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9650;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t868;
    *(uint8_t*)0x7fff001fef7e = t869;
    *(uint8_t*)0x7fff001fef7d = t870;
    *(uint8_t*)0x7fff001fef7c = t871;
    *(uint8_t*)0x7fff001fef7b = t872;
    *(uint8_t*)0x7fff001fef7a = t873;
    *(uint8_t*)0x7fff001fef79 = t874;
    *(uint64_t*)0x7fff001fef78 = v9623;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t875;
    *(uint8_t*)0x7fff001fef76 = t876;
    *(uint8_t*)0x7fff001fef75 = t877;
    *(uint8_t*)0x7fff001fef74 = t878;
    *(uint8_t*)0x7fff001fef73 = t879;
    *(uint8_t*)0x7fff001fef72 = t880;
    *(uint8_t*)0x7fff001fef71 = t881;
    *(uint64_t*)0x7fff001fef70 = v9644;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9598;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
