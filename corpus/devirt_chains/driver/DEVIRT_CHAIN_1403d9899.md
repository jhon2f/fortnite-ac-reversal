# Devirtualized pseudocode — chain driver_1403d9899

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9899` |
| seed | `0xd63c418dc70d2524` |
| insns_emulated | `4000` |
| expected_insns | `2047` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2548e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1925 |
| raw mem_writes | 5692 |
| stmts after lifting | 3989 |
| constant-only writes before fold | 2161 |
| constant-only writes after fold  | 2161 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 1536 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.02 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25490
```

## CSE common sub-expressions

```
    t1 = (v3346 ^ v2403)
    t2 = (v4681 ^ v4677)
    t3 = (v4683 * v4677)
    t4 = (v4694 >> 0x3c)
    t5 = (v4703 >> 0x20)
    t6 = (v4705 >> (zext<64>(extract<7:0>(v4696)) & 0x3f))
    t7 = (v4712 ^ v4690)
    t8 = (v4727 * v4677)
    t9 = (v4740 ^ v4738)
   t10 = (v4742 * v4738)
   t11 = (v4753 >> 0x3c)
   t12 = (v4762 >> 0x20)
   t13 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
   t14 = (v4771 ^ v4749)
   t15 = (v4778 * v4738)
   t16 = (v4734 ^ v4785)
   t17 = (v4796 ^ v4789)
   t18 = (v4807 ^ v4805)
   t19 = (v4811 * v4805)
   t20 = (v4822 >> 0x3c)
   t21 = (v4831 >> 0x20)
   t22 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t23 = (v4840 ^ v4818)
   t24 = (v4847 * v4805)
   t25 = (v4854 ^ v4785)
   t26 = (v4865 ^ v4858)
   t27 = (v4867 | v4798)
   t28 = concat(extract<63:8>(v4798), ((v4930 == 1) ? 0x1 : 0x0))
   t29 = (v4976 ^ v4974)
   t30 = (v4980 * v4974)
   t31 = (v4991 >> 0x3c)
   t32 = (v5000 >> 0x20)
   t33 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t34 = (v5009 ^ v4987)
   t35 = (v5058 * v4974)
   t36 = concat(0x0, (0x1 & ((v4930 == 1) ? 0x1 : 0x0)))
   t37 = (v5065 ^ v4785)
   t38 = concat(0x0, ((v5091 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5098)
   t40 = zext<?>(v5101)
   t41 = (v4978 ^ v5122)
   t42 = (v5124 * v5122)
   t43 = (v5135 >> 0x3c)
   t44 = (v5144 >> 0x20)
   t45 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t46 = (v5153 ^ v5131)
   t47 = (v5160 * v5122)
   t48 = (v5167 ^ v4785)
   t49 = (v5189 - v4719)
   t50 = (v5191 - v5199)
   t51 = (v5209 + v5201)
   t52 = (v5211 * v5109)
   t53 = (v5199 + v5288)
   t54 = (v4900 - v5303)
   t55 = (v5340 - v5288)
   t56 = (v5364 + v5356)
   t57 = (v5758 - v5288)
   t58 = (v5790 + v5782)
   t59 = (v5802 + v5303)
   t60 = (v5834 + v5826)
   t61 = (v6145 - v6128)
   t62 = (v6155 + v6147)
   t63 = (v6305 | v6307)
   t64 = -(v6448)
   t65 = (v6458 * v6309)
   t66 = (v6448 + v6466)
   t67 = (v6495 - v6444)
   t68 = (v6503 - v6466)
   t69 = (v6466 + v6444)
   t70 = (v6436 - v6519)
   t71 = (v6409 | v6303)
   t72 = (v6539 * v6581)
   t73 = (v6745 * v6581)
   t74 = (v6776 - v6655)
   t75 = (v6786 + v6778)
   t76 = (v6788 * v6581)
   t77 = (v6802 + v6796)
   t78 = (v6829 * v6831)
   t79 = (v6831 - v6837)
   t80 = (v6839 * v6849)
   t81 = (v6833 - v6837)
   t82 = (v6837 + v6856)
   t83 = (v6860 - v6856)
   t84 = (v6203 + v6137)
   t85 = (v7093 + v7101)
   t86 = (v7103 * v6849)
   t87 = (v7109 * v7101)
   t88 = (v7111 + v7093)
   t89 = (v7115 - v7105)
   t90 = (v7105 + v7091)
   t91 = (v7139 + v7131)
   t92 = (v7172 - v7174)
   t93 = (v7176 - v7184)
   t94 = (v7196 + v7194)
   t95 = (v7198 * v7206)
   t96 = (v7184 + v7208)
   t97 = (v7212 + v6329)
   t98 = (v7222 - v7214)
   t99 = (v7244 - v7236)
  t100 = (v7276 - v7208)
  t101 = (v7304 + v7302)
  t102 = (v7334 + v7208)
  t103 = (v7366 + v7358)
  t104 = (v7488 * v7206)
  t105 = (v7478 - v7496)
  t106 = (v7517 + v7509)
  t107 = (v7539 + v7531)
  t108 = (v7569 + v7496)
  t109 = (v7601 + v7593)
  t110 = (v7603 + v5861)
  t111 = zext<?>(v7680)
  t112 = (v7721 * v7681)
  t113 = (v7829 - v7723)
  t114 = (v7845 + v7723)
  t115 = (v7853 + v7870)
  t116 = zext<?>(v8363)
  t117 = (v8373 * v8364)
  t118 = (v8375 - v8383)
  t119 = (v8401 + v8383)
  t120 = (v8409 + v8397)
  t121 = (v8530 * v8387)
  t122 = (v8560 + v8570)
  t123 = (v8709 * v8568)
  t124 = (v8750 + v8758)
  t125 = (v8903 * v8568)
  t126 = (v8933 + v8941)
  t127 = (v9147 ^ v9143)
  t128 = (v9149 * v9143)
  t129 = (v9160 >> 0x3c)
  t130 = (v9169 >> 0x20)
  t131 = (v9171 >> (zext<64>(extract<7:0>(v9162)) & 0x3f))
  t132 = (v9178 ^ v9156)
  t133 = (v9210 * v9143)
  t134 = (v9223 ^ v9221)
  t135 = (v9225 * v9221)
  t136 = (v9236 >> 0x3c)
  t137 = (v9245 >> 0x20)
  t138 = (v9247 >> (zext<64>(extract<7:0>(v9238)) & 0x3f))
  t139 = (v9254 ^ v9232)
  t140 = (v9261 * v9221)
  t141 = (v9268 ^ v9217)
  t142 = (v9281 ^ v9279)
  t143 = (v9283 * v9279)
  t144 = (v9294 >> 0x3c)
  t145 = (v9303 >> 0x20)
  t146 = (v9305 >> (zext<64>(extract<7:0>(v9296)) & 0x3f))
  t147 = (v9319 + v9272)
  t148 = (v9312 ^ v9290)
  t149 = (v9329 * v9279)
  t150 = (v9336 ^ v9217)
  t151 = (v9349 ^ v9347)
  t152 = (v9351 * v9347)
  t153 = (v9362 >> 0x3c)
  t154 = (v9371 >> 0x20)
  t155 = (v9373 >> (zext<64>(extract<7:0>(v9364)) & 0x3f))
  t156 = (v9387 ^ v9340)
  t157 = (v9380 ^ v9358)
  t158 = (v9396 * v9347)
  t159 = (v9403 ^ v9217)
  t160 = (v9414 ^ v9407)
  t161 = (v9416 | v9389)
  t162 = concat(0x0, ((v9460 == 1) ? 0x1 : 0x0))
  t163 = (v9466 ^ v9464)
  t164 = (v9468 * v9464)
  t165 = (v9479 >> 0x3c)
  t166 = (v9488 >> 0x20)
  t167 = (v9490 >> (zext<64>(extract<7:0>(v9481)) & 0x3f))
  t168 = (v9497 ^ v9475)
  t169 = (v9504 * v9464)
  t170 = (v9511 ^ v9217)
  t171 = concat(0x0, ((v9537 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v9541)
  t173 = (v9542 * v9321)
  t174 = (v9836 - v9549)
  t175 = (v9846 + v9549)
  t176 = (v9992 - v9984)
  t177 = (v10002 + v9994)
  t178 = (v10388 - v10338)
  t179 = (v10404 - v10402)
  t180 = (v10426 - v10418)
  t181 = (v10440 ^ v10436)
  t182 = (v10442 * v10436)
  t183 = (v10453 >> 0x3c)
  t184 = (v10462 >> 0x20)
  t185 = (v10464 >> (zext<64>(extract<7:0>(v10455)) & 0x3f))
  t186 = (v10471 ^ v10449)
  t187 = (v10487 ^ v10485)
  t188 = (v10489 * v10485)
  t189 = (v10500 >> 0x3c)
  t190 = (v10509 >> 0x20)
  t191 = (v10511 >> (zext<64>(extract<7:0>(v10502)) & 0x3f))
  t192 = (v10478 * v10436)
  t193 = (v10518 ^ v10496)
  t194 = (v10529 * v10485)
  t195 = (v10525 ^ v10536)
  t196 = (v10549 ^ v10547)
  t197 = (v10551 * v10547)
  t198 = (v10562 >> 0x3c)
  t199 = (v10571 >> 0x20)
  t200 = (v10573 >> (zext<64>(extract<7:0>(v10564)) & 0x3f))
  t201 = (v10587 ^ v10540)
  t202 = (v10580 ^ v10558)
  t203 = (v10596 * v10547)
  t204 = (v10603 ^ v10536)
  t205 = (v10614 ^ v10607)
  t206 = (v10616 | v10589)
  t207 = concat(extract<63:8>(v10662), ((v10667 == 1) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v10662), 0x0)
  t209 = (v10680 ^ v10678)
  t210 = (v10682 * v10678)
  t211 = (v10693 >> 0x3c)
  t212 = (v10702 >> 0x20)
  t213 = (v10704 >> (zext<64>(extract<7:0>(v10695)) & 0x3f))
  t214 = (v10711 ^ v10689)
  t215 = (v10718 * v10678)
  t216 = (v10725 ^ v10536)
  t217 = concat(0x0, ((v10751 == 1) ? 0x1 : 0x0))
  t218 = (v10438 ^ v10755)
  t219 = (v10757 * v10755)
  t220 = (v10768 >> 0x3c)
  t221 = (v10777 >> 0x20)
  t222 = (v10779 >> (zext<64>(extract<7:0>(v10770)) & 0x3f))
  t223 = (v10786 ^ v10764)
  t224 = (v10802 * v10755)
  t225 = (v10809 ^ v10536)
  t226 = (v10831 - v10338)
  t227 = (v10865 + v10857)
  t228 = (v10338 + v7882)
  t229 = (v10907 + v10899)
  t230 = concat(extract<63:8>(v10921), 0x0)
  t231 = concat(extract<63:8>(v10921), 0x2)
  t232 = (v11212 - v11214)
  t233 = (v11341 - v11332)
  t234 = (v11353 & v11351)
  t235 = (v11362 & v11351)
  t236 = (v11371 >> 0x26)
  t237 = zext<?>(v11391)
  t238 = zext<?>(v11407)
  t239 = (v11351 & v11343)
  t240 = zext<?>(v11431)
  t241 = (v11432 << 0x26)
  t242 = (v11440 | v11416)
  t243 = (v11456 - v11447)
  t244 = (v11339 & v11478)
  t245 = (v11496 >> 0x25)
  t246 = zext<?>(v11516)
  t247 = zext<?>(v11532)
  t248 = (v11343 & v11478)
  t249 = zext<?>(v11556)
  t250 = (v11557 << 0x25)
  t251 = (v11541 - v11470)
  t252 = (v11572 + v11565)
  t253 = (v11613 * v11454)
  t254 = zext<?>(v11623)
  t255 = zext<?>(v11631)
  t256 = (v11615 - v11600)
  t257 = zext<?>(v11691)
  t258 = (v11708 >> 0x15)
  t259 = zext<?>(v11735)
  t260 = zext<?>(v11738)
  t261 = concat(0x0, (((~(v11755) & ~(v11759)) == 1) ? 0x1 : 0x0))
  t262 = concat(0x0, (((~(v11772) & ~(v11776)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v11780)
  t264 = zext<?>(v11789)
  t265 = zext<?>(v11794)
  t266 = zext<?>(v11803)
  t267 = (v11804 << 0x15)
  t268 = zext<?>(v11830)
  t269 = zext<?>(v11838)
  t270 = (v11848 >> 0x2a)
  t271 = zext<?>(v11893)
  t272 = zext<?>(v11896)
  t273 = concat(0x0, (((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v11930)
  t275 = concat(0x0, ((v11951 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v11955)
  t277 = zext<?>(v11958)
  t278 = zext<?>(v11966)
  t279 = concat(0x0, (((~(v11983) & ~(v11987)) == 1) ? 0x1 : 0x0))
  t280 = zext<?>(v11998)
  t281 = zext<?>(v12007)
  t282 = concat(0x0, ((v12028 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v12032)
  t284 = zext<?>(v12035)
  t285 = zext<?>(v12043)
  t286 = zext<?>(v12051)
  t287 = zext<?>(v12062)
  t288 = zext<?>(v12071)
  t289 = (v12072 << 0x2a)
  t290 = (v11821 & v12089)
  t291 = (v12091 | v12082)
  t292 = (v11634 >> 0x3f)
  t293 = zext<?>(v12119)
  t294 = concat(extract<63:8>(v12120), extract<7:0>(v12105))
  t295 = concat(extract<63:8>(v12129), (extract<7:0>(v12129) ^ extract<7:0>(v12105)))
  t296 = zext<?>(v12145)
  t297 = zext<?>(v12153)
  t298 = concat(0x0, (((v11951 == 1) ? 0x1 : 0x0) & v11927))
  t299 = concat(0x0, ((((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0) | (((v11951 == 1) ? 0x1 : 0x0) & v11927)))
  t300 = zext<?>(v12204)
  t301 = concat(extract<63:8>(v12205), ((v12218 == 1) ? 0x1 : 0x0))
  t302 = concat(extract<63:8>(v12205), (((v12218 == 1) ? 0x1 : 0x0) & ((((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0) | (((v11951 == 1) ? 0x1 : 0x0) & v11927))))
  t303 = concat(extract<63:8>(v12205), ((((v12218 == 1) ? 0x1 : 0x0) & ((((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0) | (((v11951 == 1) ? 0x1 : 0x0) & v11927))) | (((~(v12163) & ~(v12167)) == 1) ? 0x1 : 0x0)))
  t304 = concat(extract<63:8>(v12205), (((((v12218 == 1) ? 0x1 : 0x0) & ((((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0) | (((v11951 == 1) ? 0x1 : 0x0) & v11927))) | (((~(v12163) & ~(v12167)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12129) ^ extract<7:0>(v12105))))
  t305 = concat(0x7fff001ff0, (((~(v12245) & ~(v12249)) == 1) ? 0x1 : 0x0))
  t306 = concat(0x0, (((v12028 == 1) ? 0x1 : 0x0) & v11995))
  t307 = concat(0x0, ((((~(v11983) & ~(v11987)) == 1) ? 0x1 : 0x0) | (((v12028 == 1) ? 0x1 : 0x0) & v11995)))
  t308 = zext<?>(v12267)
  t309 = zext<?>(v12276)
  t310 = concat(0x0, ((v12290 == 1) ? 0x1 : 0x0))
  t311 = concat(0x0, (((v12290 == 1) ? 0x1 : 0x0) & ((((~(v11983) & ~(v11987)) == 1) ? 0x1 : 0x0) | (((v12028 == 1) ? 0x1 : 0x0) & v11995))))
  t312 = concat(0x0, ((((v12290 == 1) ? 0x1 : 0x0) & ((((~(v11983) & ~(v11987)) == 1) ? 0x1 : 0x0) | (((v12028 == 1) ? 0x1 : 0x0) & v11995))) | (((~(v12245) & ~(v12249)) == 1) ? 0x1 : 0x0)))
  t313 = concat(0x0, (((((v12290 == 1) ? 0x1 : 0x0) & ((((~(v11983) & ~(v11987)) == 1) ? 0x1 : 0x0) | (((v12028 == 1) ? 0x1 : 0x0) & v11995))) | (((~(v12245) & ~(v12249)) == 1) ? 0x1 : 0x0)) ^ (((((v12218 == 1) ? 0x1 : 0x0) & ((((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0) | (((v11951 == 1) ? 0x1 : 0x0) & v11927))) | (((~(v12163) & ~(v12167)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12129) ^ extract<7:0>(v12105)))))
  t314 = zext<?>(v12316)
  t315 = (v12317 << 0x3f)
  t316 = ((extract<0:0>((v12098 >> 0x3f)) == 0) ? v12098 : (v12098 & (v12098 - 0x8000000000000000)))
  t317 = (v12327 - v12329)
  t318 = (v12331 + v12319)
  t319 = (v12427 * v12429)
  t320 = (v12460 - v12462)
  t321 = (v12481 + v12462)
  t322 = -(v12485)
  t323 = (v12567 * v12458)
  t324 = (v12569 - v12485)
  t325 = zext<?>(v12640)
  t326 = zext<?>(v12643)
  t327 = (v12638 >> 0x15)
  t328 = concat(0x0, (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v12693)
  t330 = (v12702 << 0x15)
  t331 = (v12644 | v12712)
  t332 = zext<?>(v12726)
  t333 = (v12752 >> 0x2a)
  t334 = concat(0x0, (((~(v12770) & ~(v12774)) == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, ((v12790 == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v12794)
  t337 = zext<?>(v12797)
  t338 = zext<?>(v12805)
  t339 = zext<?>(v12813)
  t340 = (v12719 & v12822)
  t341 = zext<?>(v12839)
  t342 = (v12831 << 0x2a)
  t343 = (v12824 | v12847)
  t344 = (v12861 >> 0x3f)
  t345 = zext<?>(v12877)
  t346 = concat(extract<63:8>(v12958), (((~(v12887) & ~(v12891)) == 1) ? 0x1 : 0x0))
  t347 = concat(0x0, (((v12790 == 1) ? 0x1 : 0x0) & (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0)))
  t348 = concat(0x0, ((((~(v12770) & ~(v12774)) == 1) ? 0x1 : 0x0) | (((v12790 == 1) ? 0x1 : 0x0) & (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0))))
  t349 = concat(0x0, ((v12992 == 1) ? 0x1 : 0x0))
  t350 = concat(0x0, (((v12992 == 1) ? 0x1 : 0x0) & ((((~(v12770) & ~(v12774)) == 1) ? 0x1 : 0x0) | (((v12790 == 1) ? 0x1 : 0x0) & (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0)))))
  t351 = concat(0x0, ((((v12992 == 1) ? 0x1 : 0x0) & ((((~(v12770) & ~(v12774)) == 1) ? 0x1 : 0x0) | (((v12790 == 1) ? 0x1 : 0x0) & (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0)))) | (((~(v12887) & ~(v12891)) == 1) ? 0x1 : 0x0)))
  t352 = concat(0x0, (((((v12992 == 1) ? 0x1 : 0x0) & ((((~(v12770) & ~(v12774)) == 1) ? 0x1 : 0x0) | (((v12790 == 1) ? 0x1 : 0x0) & (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0)))) | (((~(v12887) & ~(v12891)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v12863)))
  t353 = ((extract<0:0>((v12854 >> 0x3f)) == 0) ? v12854 : (v12854 & (v12854 - 0x8000000000000000)))
  t354 = (v13018 - v12485)
  t355 = zext<?>(v13029)
  t356 = (v13030 << 0x3f)
  t357 = (v13020 + v13032)
  t358 = (v13206 - v13190)
  t359 = (v13226 + v13224)
  t360 = (v13190 + v7882)
  t361 = (v13252 + v13244)
  t362 = (v13441 + v12895)
  t363 = (v13457 + v13449)
  t364 = (v13633 * v13631)
  t365 = (v13639 >> 0x20)
  t366 = (v13648 >> 0x3c)
  t367 = (v13641 >> (zext<64>(extract<7:0>(v13650)) & 0x3f))
  t368 = (v13657 ^ v13635)
  t369 = (v13666 * v13631)
  t370 = (v13673 ^ v13627)
  t371 = (v13698 * v13677)
  t372 = -(v13700)
  t373 = (v13716 * v13677)
  t374 = (v13722 ^ v13627)
  t375 = (v13724 ^ v13718)
  t376 = (v13738 * v13677)
  t377 = (v13744 - v13740)
  t378 = extract<63:56>(v2048)
  t379 = extract<55:48>(v2048)
  t380 = extract<47:40>(v2048)
  t381 = extract<39:32>(v2048)
  t382 = extract<31:24>(v2048)
  t383 = extract<23:16>(v2048)
  t384 = extract<15:8>(v2048)
  t385 = extract<63:56>(v2050)
  t386 = extract<55:48>(v2050)
  t387 = extract<47:40>(v2050)
  t388 = extract<39:32>(v2050)
  t389 = extract<31:24>(v2050)
  t390 = extract<23:16>(v2050)
  t391 = extract<15:8>(v2050)
  t392 = extract<63:56>(v2054)
  t393 = extract<55:48>(v2054)
  t394 = extract<47:40>(v2054)
  t395 = extract<39:32>(v2054)
  t396 = extract<31:24>(v2054)
  t397 = extract<23:16>(v2054)
  t398 = extract<15:8>(v2054)
  t399 = extract<63:56>(v2058)
  t400 = extract<55:48>(v2058)
  t401 = extract<47:40>(v2058)
  t402 = extract<39:32>(v2058)
  t403 = extract<31:24>(v2058)
  t404 = extract<23:16>(v2058)
  t405 = extract<15:8>(v2058)
  t406 = extract<63:56>(v2056)
  t407 = extract<55:48>(v2056)
  t408 = extract<47:40>(v2056)
  t409 = extract<39:32>(v2056)
  t410 = extract<31:24>(v2056)
  t411 = extract<23:16>(v2056)
  t412 = extract<15:8>(v2056)
  t413 = extract<63:56>(v2051)
  t414 = extract<55:48>(v2051)
  t415 = extract<47:40>(v2051)
  t416 = extract<39:32>(v2051)
  t417 = extract<31:24>(v2051)
  t418 = extract<23:16>(v2051)
  t419 = extract<15:8>(v2051)
  t420 = extract<63:56>(v2053)
  t421 = extract<55:48>(v2053)
  t422 = extract<47:40>(v2053)
  t423 = extract<39:32>(v2053)
  t424 = extract<31:24>(v2053)
  t425 = extract<23:16>(v2053)
  t426 = extract<15:8>(v2053)
  t427 = extract<63:56>(v2055)
  t428 = extract<55:48>(v2055)
  t429 = extract<47:40>(v2055)
  t430 = extract<39:32>(v2055)
  t431 = extract<31:24>(v2055)
  t432 = extract<23:16>(v2055)
  t433 = extract<15:8>(v2055)
  t434 = extract<63:56>(v2057)
  t435 = extract<55:48>(v2057)
  t436 = extract<47:40>(v2057)
  t437 = extract<39:32>(v2057)
  t438 = extract<31:24>(v2057)
  t439 = extract<23:16>(v2057)
  t440 = extract<15:8>(v2057)
  t441 = extract<63:56>(v2403)
  t442 = extract<55:48>(v2403)
  t443 = extract<47:40>(v2403)
  t444 = extract<39:32>(v2403)
  t445 = extract<31:24>(v2403)
  t446 = extract<23:16>(v2403)
  t447 = extract<15:8>(v2403)
  t448 = extract<63:56>(v2059)
  t449 = extract<55:48>(v2059)
  t450 = extract<47:40>(v2059)
  t451 = extract<39:32>(v2059)
  t452 = extract<31:24>(v2059)
  t453 = extract<23:16>(v2059)
  t454 = extract<15:8>(v2059)
  t455 = extract<63:56>(v2049)
  t456 = extract<55:48>(v2049)
  t457 = extract<47:40>(v2049)
  t458 = extract<39:32>(v2049)
  t459 = extract<31:24>(v2049)
  t460 = extract<23:16>(v2049)
  t461 = extract<15:8>(v2049)
  t462 = extract<63:56>(v3354)
  t463 = extract<55:48>(v3354)
  t464 = extract<47:40>(v3354)
  t465 = extract<39:32>(v3354)
  t466 = extract<31:24>(v3354)
  t467 = extract<23:16>(v3354)
  t468 = extract<15:8>(v3354)
  t469 = extract<63:56>(v3387)
  t470 = extract<55:48>(v3387)
  t471 = extract<47:40>(v3387)
  t472 = extract<39:32>(v3387)
  t473 = extract<31:24>(v3387)
  t474 = extract<23:16>(v3387)
  t475 = extract<15:8>(v3387)
  t476 = extract<63:56>(v3400)
  t477 = extract<55:48>(v3400)
  t478 = extract<47:40>(v3400)
  t479 = extract<39:32>(v3400)
  t480 = extract<31:24>(v3400)
  t481 = extract<23:16>(v3400)
  t482 = extract<15:8>(v3400)
  t483 = extract<63:56>(v3426)
  t484 = extract<55:48>(v3426)
  t485 = extract<47:40>(v3426)
  t486 = extract<39:32>(v3426)
  t487 = extract<31:24>(v3426)
  t488 = extract<23:16>(v3426)
  t489 = extract<15:8>(v3426)
  t490 = extract<63:56>(v3439)
  t491 = extract<55:48>(v3439)
  t492 = extract<47:40>(v3439)
  t493 = extract<39:32>(v3439)
  t494 = extract<31:24>(v3439)
  t495 = extract<23:16>(v3439)
  t496 = extract<15:8>(v3439)
  t497 = extract<63:56>(v3452)
  t498 = extract<55:48>(v3452)
  t499 = extract<47:40>(v3452)
  t500 = extract<39:32>(v3452)
  t501 = extract<31:24>(v3452)
  t502 = extract<23:16>(v3452)
  t503 = extract<15:8>(v3452)
  t504 = extract<63:56>(v3465)
  t505 = extract<55:48>(v3465)
  t506 = extract<47:40>(v3465)
  t507 = extract<39:32>(v3465)
  t508 = extract<31:24>(v3465)
  t509 = extract<23:16>(v3465)
  t510 = extract<15:8>(v3465)
  t511 = extract<63:56>(v3491)
  t512 = extract<55:48>(v3491)
  t513 = extract<47:40>(v3491)
  t514 = extract<39:32>(v3491)
  t515 = extract<31:24>(v3491)
  t516 = extract<23:16>(v3491)
  t517 = extract<15:8>(v3491)
  t518 = (v5076 - v5083)
  t519 = (0x1 & ((v4930 == 1) ? 0x1 : 0x0))
  t520 = zext<?>(v5097)
  t521 = (extract<31:0>(v5095) & v5098)
  t522 = extract<63:56>(v5102)
  t523 = extract<55:48>(v5102)
  t524 = extract<47:40>(v5102)
  t525 = extract<39:32>(v5102)
  t526 = extract<31:24>(v5101)
  t527 = extract<23:16>(v5101)
  t528 = extract<15:8>(v5101)
  t529 = extract<63:56>(v5171)
  t530 = extract<55:48>(v5171)
  t531 = extract<47:40>(v5171)
  t532 = extract<39:32>(v5171)
  t533 = extract<31:24>(v5171)
  t534 = extract<23:16>(v5171)
  t535 = extract<15:8>(v5171)
  t536 = extract<63:56>(v5861)
  t537 = extract<55:48>(v5861)
  t538 = extract<47:40>(v5861)
  t539 = extract<39:32>(v5861)
  t540 = extract<31:24>(v5861)
  t541 = extract<23:16>(v5861)
  t542 = extract<15:8>(v5861)
  t543 = extract<63:56>(v6203)
  t544 = extract<55:48>(v6203)
  t545 = extract<47:40>(v6203)
  t546 = extract<39:32>(v6203)
  t547 = extract<31:24>(v6203)
  t548 = extract<23:16>(v6203)
  t549 = extract<15:8>(v6203)
  t550 = extract<63:56>((v6203 + v6137))
  t551 = extract<55:48>((v6203 + v6137))
  t552 = extract<47:40>((v6203 + v6137))
  t553 = extract<39:32>((v6203 + v6137))
  t554 = extract<31:24>((v6203 + v6137))
  t555 = extract<23:16>((v6203 + v6137))
  t556 = extract<15:8>((v6203 + v6137))
  t557 = extract<63:56>(v6602)
  t558 = extract<55:48>(v6602)
  t559 = extract<47:40>(v6602)
  t560 = extract<39:32>(v6602)
  t561 = extract<31:24>(v6602)
  t562 = extract<23:16>(v6602)
  t563 = extract<15:8>(v6602)
  t564 = extract<63:56>(v6592)
  t565 = extract<55:48>(v6592)
  t566 = extract<47:40>(v6592)
  t567 = extract<39:32>(v6592)
  t568 = extract<31:24>(v6592)
  t569 = extract<23:16>(v6592)
  t570 = extract<15:8>(v6592)
  t571 = extract<63:56>(v6757)
  t572 = extract<55:48>(v6757)
  t573 = extract<47:40>(v6757)
  t574 = extract<39:32>(v6757)
  t575 = extract<31:24>(v6757)
  t576 = extract<23:16>(v6757)
  t577 = extract<15:8>(v6757)
  t578 = extract<63:56>(v6810)
  t579 = extract<55:48>(v6810)
  t580 = extract<47:40>(v6810)
  t581 = extract<39:32>(v6810)
  t582 = extract<31:24>(v6810)
  t583 = extract<23:16>(v6810)
  t584 = extract<15:8>(v6810)
  t585 = extract<63:56>(v6890)
  t586 = extract<55:48>(v6890)
  t587 = extract<47:40>(v6890)
  t588 = extract<39:32>(v6890)
  t589 = extract<31:24>(v6890)
  t590 = extract<23:16>(v6890)
  t591 = extract<15:8>(v6890)
  t592 = extract<63:56>(v7026)
  t593 = extract<55:48>(v7026)
  t594 = extract<47:40>(v7026)
  t595 = extract<39:32>(v7026)
  t596 = extract<31:24>(v7026)
  t597 = extract<23:16>(v7026)
  t598 = extract<15:8>(v7026)
  t599 = extract<63:56>(v7045)
  t600 = extract<55:48>(v7045)
  t601 = extract<47:40>(v7045)
  t602 = extract<39:32>(v7045)
  t603 = extract<31:24>(v7045)
  t604 = extract<23:16>(v7045)
  t605 = extract<15:8>(v7045)
  t606 = extract<63:56>(v7153)
  t607 = extract<55:48>(v7153)
  t608 = extract<47:40>(v7153)
  t609 = extract<39:32>(v7153)
  t610 = extract<31:24>(v7153)
  t611 = extract<23:16>(v7153)
  t612 = extract<15:8>(v7153)
  t613 = extract<63:56>(v7380)
  t614 = extract<55:48>(v7380)
  t615 = extract<47:40>(v7380)
  t616 = extract<39:32>(v7380)
  t617 = extract<31:24>(v7380)
  t618 = extract<23:16>(v7380)
  t619 = extract<15:8>(v7380)
  t620 = extract<63:56>(v7627)
  t621 = extract<55:48>(v7627)
  t622 = extract<47:40>(v7627)
  t623 = extract<39:32>(v7627)
  t624 = extract<31:24>(v7627)
  t625 = extract<23:16>(v7627)
  t626 = extract<15:8>(v7627)
  t627 = extract<63:56>(v7656)
  t628 = extract<55:48>(v7656)
  t629 = extract<47:40>(v7656)
  t630 = extract<39:32>(v7656)
  t631 = extract<31:24>(v7656)
  t632 = extract<23:16>(v7656)
  t633 = extract<15:8>(v7656)
  t634 = (extract<31:0>(v7656) >> 0x1f)
  t635 = extract<63:56>(v7882)
  t636 = extract<55:48>(v7882)
  t637 = extract<47:40>(v7882)
  t638 = extract<39:32>(v7882)
  t639 = extract<31:24>(v7882)
  t640 = extract<23:16>(v7882)
  t641 = extract<15:8>(v7882)
  t642 = extract<63:56>(v7895)
  t643 = extract<55:48>(v7895)
  t644 = extract<47:40>(v7895)
  t645 = extract<39:32>(v7895)
  t646 = extract<31:24>(v7895)
  t647 = extract<23:16>(v7895)
  t648 = extract<15:8>(v7895)
  t649 = extract<63:56>(v7908)
  t650 = extract<55:48>(v7908)
  t651 = extract<47:40>(v7908)
  t652 = extract<39:32>(v7908)
  t653 = extract<31:24>(v7908)
  t654 = extract<23:16>(v7908)
  t655 = extract<15:8>(v7908)
  t656 = extract<63:56>(v7921)
  t657 = extract<55:48>(v7921)
  t658 = extract<47:40>(v7921)
  t659 = extract<39:32>(v7921)
  t660 = extract<31:24>(v7921)
  t661 = extract<23:16>(v7921)
  t662 = extract<15:8>(v7921)
  t663 = extract<63:56>(v7947)
  t664 = extract<55:48>(v7947)
  t665 = extract<47:40>(v7947)
  t666 = extract<39:32>(v7947)
  t667 = extract<31:24>(v7947)
  t668 = extract<23:16>(v7947)
  t669 = extract<15:8>(v7947)
  t670 = extract<63:56>(v7973)
  t671 = extract<55:48>(v7973)
  t672 = extract<47:40>(v7973)
  t673 = extract<39:32>(v7973)
  t674 = extract<31:24>(v7973)
  t675 = extract<23:16>(v7973)
  t676 = extract<15:8>(v7973)
  t677 = extract<63:56>(v7999)
  t678 = extract<55:48>(v7999)
  t679 = extract<47:40>(v7999)
  t680 = extract<39:32>(v7999)
  t681 = extract<31:24>(v7999)
  t682 = extract<23:16>(v7999)
  t683 = extract<15:8>(v7999)
  t684 = extract<63:56>(v8012)
  t685 = extract<55:48>(v8012)
  t686 = extract<47:40>(v8012)
  t687 = extract<39:32>(v8012)
  t688 = extract<31:24>(v8012)
  t689 = extract<23:16>(v8012)
  t690 = extract<15:8>(v8012)
  t691 = extract<63:56>(v8025)
  t692 = extract<55:48>(v8025)
  t693 = extract<47:40>(v8025)
  t694 = extract<39:32>(v8025)
  t695 = extract<31:24>(v8025)
  t696 = extract<23:16>(v8025)
  t697 = extract<15:8>(v8025)
  t698 = extract<63:56>(v8038)
  t699 = extract<55:48>(v8038)
  t700 = extract<47:40>(v8038)
  t701 = extract<39:32>(v8038)
  t702 = extract<31:24>(v8038)
  t703 = extract<23:16>(v8038)
  t704 = extract<15:8>(v8038)
  t705 = (0x1 | v7680)
  t706 = extract<63:56>(v8568)
  t707 = extract<55:48>(v8568)
  t708 = extract<47:40>(v8568)
  t709 = extract<39:32>(v8568)
  t710 = extract<31:24>(v8363)
  t711 = extract<23:16>(v8363)
  t712 = extract<15:8>(v8363)
  t713 = (v9515 - v9522)
  t714 = (extract<31:0>(v9539) & extract<31:0>(v9462))
  t715 = (v10729 - v10736)
  t716 = extract<63:56>(v10813)
  t717 = extract<55:48>(v10813)
  t718 = extract<47:40>(v10813)
  t719 = extract<39:32>(v10813)
  t720 = extract<31:24>(v10813)
  t721 = extract<23:16>(v10813)
  t722 = extract<15:8>(v10813)
  t723 = extract<63:56>(v10921)
  t724 = extract<55:48>(v10921)
  t725 = extract<47:40>(v10921)
  t726 = extract<39:32>(v10921)
  t727 = extract<31:24>(v10921)
  t728 = extract<23:16>(v10921)
  t729 = extract<15:8>(v10921)
  t730 = extract<63:56>(v11309)
  t731 = extract<55:48>(v11309)
  t732 = extract<47:40>(v11309)
  t733 = extract<39:32>(v11309)
  t734 = extract<31:24>(v11309)
  t735 = extract<23:16>(v11309)
  t736 = extract<15:8>(v11309)
  t737 = extract<31:0>(v11373)
  t738 = (v11364 - v11355)
  t739 = (extract<31:0>(v11373) + zext<?>(v11401))
  t740 = (v11364 - v11416)
  t741 = (v11407 - (v11391 + zext<?>(v11425)))
  t742 = extract<31:0>(v11498)
  t743 = (extract<31:0>(v11498) + zext<?>(v11526))
  t744 = (v11489 - v11541)
  t745 = (v11532 - (v11516 + zext<?>(v11550)))
  t746 = extract<63:56>(v11592)
  t747 = extract<55:48>(v11592)
  t748 = extract<47:40>(v11592)
  t749 = extract<39:32>(v11592)
  t750 = extract<31:24>(v11592)
  t751 = extract<23:16>(v11592)
  t752 = extract<15:8>(v11592)
  t753 = extract<31:0>(v11330)
  t754 = extract<63:56>(v11646)
  t755 = extract<55:48>(v11646)
  t756 = extract<47:40>(v11646)
  t757 = extract<39:32>(v11646)
  t758 = extract<31:24>(v11646)
  t759 = extract<23:16>(v11646)
  t760 = extract<15:8>(v11646)
  t761 = (v11631 & 0x1fffff)
  t762 = extract<31:0>(v11710)
  t763 = -(v11691)
  t764 = (v11735 + extract<31:0>(v11761))
  t765 = extract<31:0>(v11761)
  t766 = (v11780 - v11738)
  t767 = (v11794 - extract<31:0>(v11778))
  t768 = (v11780 & 0x1fffff)
  t769 = (v11803 & 0x1fffff)
  t770 = extract<63:56>(v11850)
  t771 = extract<55:48>(v11850)
  t772 = extract<47:40>(v11850)
  t773 = extract<39:32>(v11850)
  t774 = extract<31:24>(v11850)
  t775 = extract<23:16>(v11850)
  t776 = extract<15:8>(v11850)
  t777 = extract<31:0>(v11850)
  t778 = -(v11830)
  t779 = (extract<31:0>(v11710) + v11789)
  t780 = (v11930 & 0x1fffff)
  t781 = extract<31:0>(v11953)
  t782 = (v11955 & v11789)
  t783 = (v11958 | extract<31:0>(v11919))
  t784 = (v11838 - v11830)
  t785 = extract<31:0>(v11778)
  t786 = (v11738 + extract<31:0>(v11778))
  t787 = -(v11998)
  t788 = (v12007 & 0x1fffff)
  t789 = extract<31:0>(v12030)
  t790 = (v12032 & extract<31:0>(v11778))
  t791 = (v12035 | extract<31:0>(v11989))
  t792 = (v11893 + v11966)
  t793 = (v12051 - v11896)
  t794 = (v12062 - v12043)
  t795 = extract<31:0>(v12105)
  t796 = (v12051 & 0x1fffff)
  t797 = (v12071 & 0x1fffff)
  t798 = -(v12145)
  t799 = (v11966 + extract<31:0>(v11850))
  t800 = (v12204 & 0x1fffff)
  t801 = (v12153 - v12145)
  t802 = (v12043 + v11896)
  t803 = -(v12267)
  t804 = (v12276 & 0x1fffff)
  t805 = (((((v12290 == 1) ? 0x1 : 0x0) & ((((~(v11983) & ~(v11987)) == 1) ? 0x1 : 0x0) | (((v12028 == 1) ? 0x1 : 0x0) & v11995))) | (((~(v12245) & ~(v12249)) == 1) ? 0x1 : 0x0)) ^ (((((v12218 == 1) ? 0x1 : 0x0) & ((((~(v11913) & ~(v11917)) == 1) ? 0x1 : 0x0) | (((v11951 == 1) ? 0x1 : 0x0) & v11927))) | (((~(v12163) & ~(v12167)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v12129) ^ extract<7:0>(v12105))))
  t806 = zext<?>(v12315)
  t807 = extract<63:56>(v12397)
  t808 = extract<55:48>(v12397)
  t809 = extract<47:40>(v12397)
  t810 = extract<39:32>(v12397)
  t811 = extract<31:24>(v12397)
  t812 = extract<23:16>(v12397)
  t813 = extract<15:8>(v12397)
  t814 = extract<63:56>(v12439)
  t815 = extract<55:48>(v12439)
  t816 = extract<47:40>(v12439)
  t817 = extract<39:32>(v12439)
  t818 = extract<31:24>(v12439)
  t819 = extract<23:16>(v12439)
  t820 = extract<15:8>(v12439)
  t821 = extract<63:56>(v12608)
  t822 = extract<55:48>(v12608)
  t823 = extract<47:40>(v12608)
  t824 = extract<39:32>(v12608)
  t825 = extract<31:24>(v12608)
  t826 = extract<23:16>(v12608)
  t827 = extract<15:8>(v12608)
  t828 = extract<31:0>(v12458)
  t829 = (v12640 & 0x1fffff)
  t830 = -(v12643)
  t831 = (extract<31:0>(v12669) + extract<31:0>(v12691))
  t832 = (v12693 & 0x1fffff)
  t833 = -(v12726)
  t834 = extract<31:0>(v12792)
  t835 = (v12794 & extract<31:0>(v12691))
  t836 = (v12797 | extract<31:0>(v12776))
  t837 = (v12805 + extract<31:0>(v12754))
  t838 = (0x1fffff & v12813)
  t839 = extract<31:0>(v12863)
  t840 = -(v12839)
  t841 = extract<63:56>(v12895)
  t842 = extract<55:48>(v12895)
  t843 = extract<47:40>(v12895)
  t844 = extract<39:32>(v12895)
  t845 = extract<31:24>(v12895)
  t846 = extract<23:16>(v12895)
  t847 = extract<15:8>(v12895)
  t848 = extract<63:56>(v12921)
  t849 = extract<55:48>(v12921)
  t850 = extract<47:40>(v12921)
  t851 = extract<39:32>(v12921)
  t852 = extract<31:24>(v12921)
  t853 = extract<23:16>(v12921)
  t854 = extract<15:8>(v12921)
  t855 = extract<63:56>(v12934)
  t856 = extract<55:48>(v12934)
  t857 = extract<47:40>(v12934)
  t858 = extract<39:32>(v12934)
  t859 = extract<31:24>(v12934)
  t860 = extract<23:16>(v12934)
  t861 = extract<15:8>(v12934)
  t862 = extract<63:56>(v12958)
  t863 = extract<55:48>(v12958)
  t864 = extract<47:40>(v12958)
  t865 = extract<39:32>(v12958)
  t866 = extract<31:24>(v12958)
  t867 = extract<23:16>(v12958)
  t868 = extract<15:8>(v12958)
  t869 = (v12813 & 0x1fffff)
  t870 = (((((v12992 == 1) ? 0x1 : 0x0) & ((((~(v12770) & ~(v12774)) == 1) ? 0x1 : 0x0) | (((v12790 == 1) ? 0x1 : 0x0) & (((~(v12685) & ~(v12689)) == 1) ? 0x1 : 0x0)))) | (((~(v12887) & ~(v12891)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v12863))
  t871 = zext<?>(v13028)
  t872 = extract<63:56>(v13103)
  t873 = extract<55:48>(v13103)
  t874 = extract<47:40>(v13103)
  t875 = extract<39:32>(v13103)
  t876 = extract<31:24>(v13103)
  t877 = extract<23:16>(v13103)
  t878 = extract<15:8>(v13103)
  t879 = extract<63:56>(v13266)
  t880 = extract<55:48>(v13266)
  t881 = extract<47:40>(v13266)
  t882 = extract<39:32>(v13266)
  t883 = extract<31:24>(v13266)
  t884 = extract<23:16>(v13266)
  t885 = extract<15:8>(v13266)
  t886 = extract<63:56>(v13505)
  t887 = extract<55:48>(v13505)
  t888 = extract<47:40>(v13505)
  t889 = extract<39:32>(v13505)
  t890 = extract<31:24>(v13505)
  t891 = extract<23:16>(v13505)
  t892 = extract<15:8>(v13505)
  t893 = extract<63:56>(v13513)
  t894 = extract<55:48>(v13513)
  t895 = extract<47:40>(v13513)
  t896 = extract<39:32>(v13513)
  t897 = extract<31:24>(v13513)
  t898 = extract<23:16>(v13513)
  t899 = extract<15:8>(v13513)
  t900 = extract<63:56>(v13545)
  t901 = extract<55:48>(v13545)
  t902 = extract<47:40>(v13545)
  t903 = extract<39:32>(v13545)
  t904 = extract<31:24>(v13545)
  t905 = extract<23:16>(v13545)
  t906 = extract<15:8>(v13545)
  t907 = extract<63:56>(v13543)
  t908 = extract<55:48>(v13543)
  t909 = extract<47:40>(v13543)
  t910 = extract<39:32>(v13543)
  t911 = extract<31:24>(v13543)
  t912 = extract<23:16>(v13543)
  t913 = extract<15:8>(v13543)
  t914 = extract<7:0>(v13691)
  t915 = (0x2 * extract<7:0>(v13691))
  t916 = (0x3 * extract<7:0>(v13691))
  t917 = (0x4 * extract<7:0>(v13691))
  t918 = (0x5 * extract<7:0>(v13691))
  t919 = (0x6 * extract<7:0>(v13691))
  t920 = (0x7 * extract<7:0>(v13691))
  t921 = (0x8 * extract<7:0>(v13691))
  t922 = (0x9 * extract<7:0>(v13691))
  t923 = (0xa * extract<7:0>(v13691))
  t924 = (0xb * extract<7:0>(v13691))
  t925 = (0xc * extract<7:0>(v13691))
  t926 = (0xd * extract<7:0>(v13691))
  t927 = (0xe * extract<7:0>(v13691))
  t928 = (0xf * extract<7:0>(v13691))
  t929 = (0x10 * extract<7:0>(v13691))
  t930 = (0x11 * extract<7:0>(v13691))
  t931 = (0x12 * extract<7:0>(v13691))
  t932 = (0x13 * extract<7:0>(v13691))
  t933 = (0x14 * extract<7:0>(v13691))
  t934 = (0x15 * extract<7:0>(v13691))
  t935 = (0x16 * extract<7:0>(v13691))
  t936 = (0x17 * extract<7:0>(v13691))
  t937 = (0x18 * extract<7:0>(v13691))
  t938 = (0x19 * extract<7:0>(v13691))
  t939 = (0x1a * extract<7:0>(v13691))
  t940 = (0x1b * extract<7:0>(v13691))
  t941 = (0x1c * extract<7:0>(v13691))
  t942 = (0x1d * extract<7:0>(v13691))
  t943 = (0x1e * extract<7:0>(v13691))
  t944 = (0x1f * extract<7:0>(v13691))
  t945 = (0x20 * extract<7:0>(v13691))
  t946 = (0x21 * extract<7:0>(v13691))
  t947 = (0x22 * extract<7:0>(v13691))
  t948 = (0x23 * extract<7:0>(v13691))
  t949 = (0x24 * extract<7:0>(v13691))
  t950 = (0x25 * extract<7:0>(v13691))
  t951 = (0x26 * extract<7:0>(v13691))
  t952 = (0x27 * extract<7:0>(v13691))
  t953 = (0x28 * extract<7:0>(v13691))
  t954 = (0x29 * extract<7:0>(v13691))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141474e11: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a059e2: mov rbp, rsp
    rbp = v2770;

    // 0x140a059ec: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140a059f4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140a059fc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140a05a32: mov r10, rcx
    r10 = v2794;

    // 0x140a05a35: mov rbx, rcx
    rbx = v2794;

    // 0x140a05a38: xor r10, r8
    r10 = v2827;

    // 0x140a05a3f: mov rcx, r10
    rcx = v2840;

    // 0x140a05a46: mov r9, r10
    r9 = v2840;

    // 0x140a05a5d: mov r11, rbx
    r11 = v2831;

    // 0x140a05a60: mov r15, rbx
    r15 = v2831;

    // 0x140a05a63: xor r11, r10
    r11 = v2876;

    // 0x140a05a6a: mov rcx, r11
    rcx = v2889;

    // 0x140a05a71: mov rbx, r11
    rbx = v2889;

    // 0x140a05aa9: mov r11, r15
    r11 = v2880;

    // 0x140a05aac: xor r11, r10
    r11 = v2969;

    // 0x140a05ab3: mov rcx, r11
    rcx = v2980;

    // 0x140a05aba: mov rbx, r11
    rbx = v2980;

    // 0x140a05aeb: or rcx, r8
    rcx = v2949;

    // 0x140a05afb: mov r10, r15
    r10 = v2880;

    // 0x140a05b05: xor r10, r8
    r10 = v3072;

    // 0x140a05b0c: mov rcx, r10
    rcx = v3094;

    // 0x140a05b13: mov r11, r10
    r11 = v3094;

    // 0x140a05b54: imul r10, rcx
    r10 = v3193;

    // 0x140a05b96: imul rdi, r11
    rdi = v3259;

    // 0x140a05baa: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140a05be3: xor r11, qword ptr [r12 + 0x150]
    r11 = t1;

    // 0x140a05bfb: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x140a05c06: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140a05c12: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140a05c27: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140a05c33: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x140a05c42: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140a05c4e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140a05c69: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x140a05cdc: add r10, rsi
    r10 = v3617;

    // 0x140a05cf0: mov rcx, r13
    rcx = v2809;

    // 0x140a05d11: mov rsi, rax
    rsi = v3673;

    // 0x140a05d14: xor rsi, r11
    rsi = v3675;

    // 0x140a05d1b: mov rcx, rsi
    rcx = v3686;

    // 0x140a05d22: mov r10, rsi
    r10 = v3686;

    // 0x140a05d40: mov r12, rax
    r12 = v3673;

    // 0x140a05d43: xor r12, rbx
    r12 = v3722;

    // 0x140a05d4a: mov rcx, r12
    rcx = v3744;

    // 0x140a05d51: mov r15, r12
    r15 = v3744;

    // 0x140a05d73: mov rbx, rax
    rbx = v3673;

    // 0x140a05d7a: xor rbx, r11
    rbx = v3795;

    // 0x140a05d81: mov rcx, rbx
    rcx = v3817;

    // 0x140a05d88: mov r12, rbx
    r12 = v3817;

    // 0x140a05dc2: or r10, rcx
    r10 = v3848;

    // 0x140a05dd2: xor rax, r10
    rax = v3908;

    // 0x140a05dd9: mov rcx, rax
    rcx = v3917;

    // 0x140a05de0: mov r12, rax
    r12 = v3917;

    // 0x140a05e1b: imul r8, rcx
    r8 = v3665;

    // 0x140a05e1f: mov rsi, rcx
    rsi = v3978;

    // 0x140a05e25: mov r11, rax
    r11 = v4009;

    // 0x140a05e39: mov rdi, r13
    rdi = v2809;

    // 0x140a05e60: imul r8, rsi
    r8 = v4051;

    // 0x140a05e98: imul r8, rsi
    r8 = v4130;

    // 0x140a05ea6: mov r14, qword ptr [rbp - 8]
    r14 = v3413;

    // 0x140a05eaa: mov r10, r14
    r10 = v4162;

    // 0x140a05eb4: mov rcx, r10
    rcx = v4173;

    // 0x140a05ebb: mov rdi, r10
    rdi = v4173;

    // 0x140a05ed9: mov r8, r14
    r8 = v4162;

    // 0x140a05edc: mov rdx, r14
    rdx = v4162;

    // 0x140a05ee6: mov rcx, r8
    rcx = v4234;

    // 0x140a05eed: mov r14, r8
    r14 = v4234;

    // 0x140a05f04: mov r12, rdx
    r12 = v4225;

    // 0x140a05f0e: mov rcx, r12
    rcx = v4281;

    // 0x140a05f15: mov r8, r12
    r8 = v4281;

    // 0x140a05f33: mov r12, rdx
    r12 = v4225;

    // 0x140a05f3d: mov rcx, r12
    rcx = v4339;

    // 0x140a05f44: mov r13, r12
    r13 = v4339;

    // 0x140a05f72: mov r8, qword ptr [rbp - 0x20]
    r8 = v3573;

    // 0x140a05f7e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4092;

    // 0x140a05fbd: mov r14, rdx
    r14 = v4225;

    // 0x140a05fc7: mov rcx, r14
    rcx = v4501;

    // 0x140a05fce: mov r12, r14
    r12 = v4501;

    // 0x140a05ffa: mov r10, rcx
    r10 = v4562;

    // 0x140a06004: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2880;

    // 0x140a0600b: xor rdi, rax
    rdi = v4221;

    // 0x140a06012: mov rcx, rdi
    rcx = v4591;

    // 0x140a06019: mov r8, rdi
    r8 = v4591;

    // 0x140a06035: mov rax, r8
    rax = v4631;

    // 0x140a06038: sub rax, r13
    rax = v4653;

    // 0x140a06048: imul r9, qword ptr [rbp - 0x38]
    r9 = v4665;

    // 0x140a06057: mov r14, qword ptr [rbp - 0x40]
    r14 = v3452;

    // 0x140a0605b: mov r10, r14
    r10 = v4679;

    // 0x140a0605e: xor r10, rdi
    r10 = t2;

    // 0x140a06061: imul r10, rdi
    r10 = t3;

    // 0x140a06065: mov rcx, r10
    rcx = v4690;

    // 0x140a06068: shr rcx, 0x3c
    rcx = t4;

    // 0x140a0606c: mov rax, r10
    rax = v4690;

    // 0x140a0606f: shr rax, 0x20
    rax = t5;

    // 0x140a06073: shr rax, cl
    rax = t6;

    // 0x140a06076: add r9, r13
    r9 = v4673;

    // 0x140a06079: xor rax, r10
    rax = t7;

    // 0x140a0607c: imul rax, rdi
    rax = t8;

    // 0x140a0608a: mov r10, r14
    r10 = v4679;

    // 0x140a0608d: xor r10, rdi
    r10 = t9;

    // 0x140a06090: imul r10, rdi
    r10 = t10;

    // 0x140a06094: mov rcx, r10
    rcx = v4749;

    // 0x140a06097: shr rcx, 0x3c
    rcx = t11;

    // 0x140a0609b: mov r13, r10
    r13 = v4749;

    // 0x140a0609e: shr r13, 0x20
    r13 = t12;

    // 0x140a060a2: shr r13, cl
    r13 = t13;

    // 0x140a060a5: xor r13, r10
    r13 = t14;

    // 0x140a060a8: imul r13, rdi
    r13 = t15;

    // 0x140a060ac: xor rax, r13
    rax = t16;

    // 0x140a060b9: xor r10, rax
    r10 = t17;

    // 0x140a060c6: mov rdi, r14
    rdi = v4679;

    // 0x140a060c9: mov r12, r14
    r12 = v4679;

    // 0x140a060cc: xor rdi, rax
    rdi = t18;

    // 0x140a060cf: imul rdi, rax
    rdi = t19;

    // 0x140a060d3: mov rcx, rdi
    rcx = v4818;

    // 0x140a060d6: shr rcx, 0x3c
    rcx = t20;

    // 0x140a060da: mov r14, rdi
    r14 = v4818;

    // 0x140a060dd: shr r14, 0x20
    r14 = t21;

    // 0x140a060e1: shr r14, cl
    r14 = t22;

    // 0x140a060e4: xor r14, rdi
    r14 = t23;

    // 0x140a060e7: imul r14, rax
    r14 = t24;

    // 0x140a060eb: xor r14, r13
    r14 = t25;

    // 0x140a060f8: xor rcx, r14
    rcx = t26;

    // 0x140a060fb: mov r8, qword ptr [rbp - 0x70]
    r8 = v2796;

    // 0x140a06102: mov r11, qword ptr [rbp - 0x30]
    r11 = v3228;

    // 0x140a0611d: mov rdx, rdi
    rdx = v4900;

    // 0x140a06120: imul rdx, rax
    rdx = v4908;

    // 0x140a06128: or rcx, r10
    rcx = t27;

    // 0x140a06135: mov rax, qword ptr [rbp - 0x28]
    rax = v3625;

    // 0x140a0614b: mov rax, qword ptr [rbp - 0x60]
    rax = v4406;

    // 0x140a06153: sete r10b
    r10 = t28;

    // 0x140a06161: mov r14, r12
    r14 = v4809;

    // 0x140a06164: mov rax, r12
    rax = v4809;

    // 0x140a06167: xor r14, rdx
    r14 = t29;

    // 0x140a0616a: imul r14, rdx
    r14 = t30;

    // 0x140a0616e: mov rcx, r14
    rcx = v4987;

    // 0x140a06171: shr rcx, 0x3c
    rcx = t31;

    // 0x140a06175: mov r12, r14
    r12 = v4987;

    // 0x140a06178: shr r12, 0x20
    r12 = t32;

    // 0x140a0617c: shr r12, cl
    r12 = t33;

    // 0x140a0617f: mov rcx, rsi
    rcx = v4949;

    // 0x140a06182: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4423;

    // 0x140a0618e: xor r12, r14
    r12 = t34;

    // 0x140a06191: imul r12, rdx
    r12 = t35;

    // 0x140a06195: and r11b, r10b
    r11 = t36;

    // 0x140a06198: xor r12, r13
    r12 = t37;

    // 0x140a061ad: sete dl
    rdx = t38;

    // 0x140a061b0: movzx ecx, r11b
    rcx = t39;

    // 0x140a061b4: and edx, ecx
    rdx = t40;

    // 0x140a061b6: mov rbx, rdx
    rbx = v5102;

    // 0x140a061c7: xor rax, rdx
    rax = t41;

    // 0x140a061ca: imul rax, rdx
    rax = t42;

    // 0x140a061ce: mov rcx, rax
    rcx = v5131;

    // 0x140a061d1: shr rcx, 0x3c
    rcx = t43;

    // 0x140a061d5: mov r11, rax
    r11 = v5131;

    // 0x140a061d8: shr r11, 0x20
    r11 = t44;

    // 0x140a061dc: shr r11, cl
    r11 = t45;

    // 0x140a061df: xor r11, rax
    r11 = t46;

    // 0x140a061e2: imul r11, rdx
    r11 = t47;

    // 0x140a061e6: xor r11, r13
    r11 = t48;

    // 0x140a061ed: mov rcx, r11
    rcx = v5171;

    // 0x140a061f0: sub rcx, r9
    rcx = t49;

    // 0x140a061f3: mov r11, qword ptr [rbp - 0x18]
    r11 = v4910;

    // 0x140a061f7: sub rcx, r11
    rcx = t50;

    // 0x140a06204: add r13, rcx
    r13 = t51;

    // 0x140a06211: mov rax, qword ptr [rbp - 0x58]
    rax = v3673;

    // 0x140a06215: xor rax, rdx
    rax = v5219;

    // 0x140a0621c: mov rcx, rax
    rcx = v5230;

    // 0x140a06223: mov r10, rax
    r10 = v5230;

    // 0x140a0623b: imul r13, rbx
    r13 = t52;

    // 0x140a06242: mov r8, qword ptr [rbp - 0x20]
    r8 = v3573;

    // 0x140a06249: lea rsi, [r11 + r13]
    rsi = t53;

    // 0x140a0624d: sub rdi, rsi
    rdi = t54;

    // 0x140a0625b: mov rcx, r10
    rcx = v5270;

    // 0x140a06264: sub rcx, r13
    rcx = t55;

    // 0x140a06267: sub rcx, rdi
    rcx = v5348;

    // 0x140a06274: add r15, rcx
    r15 = t56;

    // 0x140a06281: mov rax, qword ptr [rbp - 8]
    rax = v3413;

    // 0x140a06285: mov r11, rax
    r11 = v5376;

    // 0x140a0628f: mov rcx, r11
    rcx = v5387;

    // 0x140a06296: mov rdx, r11
    rdx = v5387;

    // 0x140a062aa: mov r14, rax
    r14 = v5376;

    // 0x140a062b4: mov rcx, r14
    rcx = v5427;

    // 0x140a062bb: mov r12, r14
    r12 = v5427;

    // 0x140a062ed: mov rbx, rax
    rbx = v5376;

    // 0x140a062f7: mov rcx, rbx
    rcx = v5505;

    // 0x140a062fe: mov r14, rbx
    r14 = v5505;

    // 0x140a06329: mov r14, rax
    r14 = v5376;

    // 0x140a06333: mov rcx, r14
    rcx = v5572;

    // 0x140a0633a: mov r12, r14
    r12 = v5572;

    // 0x140a0635e: mov r10, qword ptr [rbp - 0x78]
    r10 = v4007;

    // 0x140a06369: mov r14, r10
    r14 = v5637;

    // 0x140a0637e: mov rbx, rcx
    rbx = v5672;

    // 0x140a06392: mov rcx, rax
    rcx = v5690;

    // 0x140a06399: mov r11, rax
    r11 = v5690;

    // 0x140a063b1: mov rcx, r11
    rcx = v5730;

    // 0x140a063bb: sub rcx, r13
    rcx = t57;

    // 0x140a063be: sub rcx, rdi
    rcx = v5766;

    // 0x140a063c1: sub rcx, r15
    rcx = v5774;

    // 0x140a063ce: add rdx, rcx
    rdx = t58;

    // 0x140a063d1: mov r12, qword ptr [rbp - 0x90]
    r12 = v3374;

    // 0x140a063db: add r9, rsi
    r9 = t59;

    // 0x140a063de: add r9, rdi
    r9 = v5810;

    // 0x140a063e1: add r9, r15
    r9 = v5818;

    // 0x140a063ee: add rax, r9
    rax = t60;

    // 0x140a063f5: mov r8, rbx
    r8 = v5679;

    // 0x140a063ff: add rax, rdx
    rax = v5836;

    // 0x140a06406: mov r11, qword ptr [rbp - 0x88]
    r11 = v2880;

    // 0x140a0641d: mov rdi, rsi
    rdi = v5902;

    // 0x140a0642c: or rax, rdi
    rax = v5912;

    // 0x140a0643d: mov r15, r11
    r15 = v5880;

    // 0x140a0645d: mov r11, qword ptr [rbp - 0x70]
    r11 = v2796;

    // 0x140a0649c: or rcx, rsi
    rcx = v6099;

    // 0x140a064ad: mov rdx, r11
    rdx = v6001;

    // 0x140a064c0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3465;

    // 0x140a064c4: sub rcx, rax
    rcx = t61;

    // 0x140a064d1: add rax, rcx
    rax = t62;

    // 0x140a064de: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3543;

    // 0x140a064e2: or rdx, rcx
    rdx = v6178;

    // 0x140a064e5: mov r13, r14
    r13 = v5648;

    // 0x140a064e8: or r13, r8
    r13 = v5848;

    // 0x140a064eb: or rdx, r13
    rdx = v6180;

    // 0x140a064ee: imul rdx, rax
    rdx = v6157;

    // 0x140a064f6: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4446;

    // 0x140a064fd: mov rax, qword ptr [rbp - 0x50]
    rax = v4631;

    // 0x140a06511: mov rax, qword ptr [rbp - 0x38]
    rax = v3175;

    // 0x140a06515: imul rcx, rax
    rcx = v6232;

    // 0x140a06519: mov r8, rcx
    r8 = v6242;

    // 0x140a0652a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4562;

    // 0x140a0653f: add rcx, r14
    rcx = v6267;

    // 0x140a06542: imul rcx, rax
    rcx = v6269;

    // 0x140a06546: mov r9, rcx
    r9 = v6277;

    // 0x140a0654d: mov rcx, rax
    rcx = v6240;

    // 0x140a06550: or rcx, rsi
    rcx = v6294;

    // 0x140a06553: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5102;

    // 0x140a06557: mov r11, rbx
    r11 = v6303;

    // 0x140a0655a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4880;

    // 0x140a06561: or r11, r10
    r11 = t63;

    // 0x140a06584: imul rax, r10
    rax = v6344;

    // 0x140a0659f: imul rax, r10
    rax = v6377;

    // 0x140a065a7: mov r12, qword ptr [rbp - 0x30]
    r12 = v5313;

    // 0x140a065ab: or r10, r12
    r10 = v6307;

    // 0x140a065bf: mov rdx, r15
    rdx = v5948;

    // 0x140a065c6: add r8, rdi
    r8 = v6137;

    // 0x140a065c9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3452;

    // 0x140a065cd: sub rsi, r15
    rsi = v6434;

    // 0x140a065d0: imul rcx, rsi
    rcx = v6436;

    // 0x140a065d4: add r15, rcx
    r15 = v6444;

    // 0x140a065d7: mov rax, qword ptr [rbp - 0xc8]
    rax = v4936;

    // 0x140a065de: sub rax, r15
    rax = t64;

    // 0x140a065e1: imul rax, r11
    rax = t65;

    // 0x140a065e5: add r15, rax
    r15 = t66;

    // 0x140a065ec: sub rdi, rdx
    rdi = v6137;

    // 0x140a065ef: sub rdi, rcx
    rdi = t67;

    // 0x140a065f2: sub rdi, rax
    rdi = t68;

    // 0x140a065f5: add rax, rcx
    rax = t69;

    // 0x140a065f8: sub rsi, rax
    rsi = t70;

    // 0x140a065fb: mov rax, qword ptr [rbp - 0xd8]
    rax = v3387;

    // 0x140a06602: mov rcx, qword ptr [rbp - 8]
    rcx = v6106;

    // 0x140a06606: sub rax, rcx
    rax = v6535;

    // 0x140a06609: or r10, rbx
    r10 = t71;

    // 0x140a06610: sub rsi, rdi
    rsi = v6527;

    // 0x140a0661b: or r13, r10
    r13 = v6547;

    // 0x140a0661e: imul rax, r13
    rax = t72;

    // 0x140a06622: add rax, rcx
    rax = v6588;

    // 0x140a06625: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x140a0662c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5861;

    // 0x140a06639: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3158;

    // 0x140a06640: or rsi, qword ptr [rbp - 0x118]
    rsi = v3043;

    // 0x140a06647: mov rax, qword ptr [rbp - 0x80]
    rax = v2956;

    // 0x140a0664b: or rax, rsi
    rax = v6628;

    // 0x140a0664e: or rax, r11
    rax = v6309;

    // 0x140a0665b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2796;

    // 0x140a06693: mov rsi, rax
    rsi = v6705;

    // 0x140a066af: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3400;

    // 0x140a066b6: sub rcx, rdx
    rcx = v6743;

    // 0x140a066b9: imul rcx, r13
    rcx = t73;

    // 0x140a066bd: add rcx, rdx
    rcx = v6753;

    // 0x140a066c5: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3426;

    // 0x140a066cc: sub rdx, r11
    rdx = t74;

    // 0x140a066d9: add rcx, rdx
    rcx = t75;

    // 0x140a066dc: imul rcx, r13
    rcx = t76;

    // 0x140a066ed: add rdx, rcx
    rdx = t77;

    // 0x140a066ff: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3439;

    // 0x140a06706: imul rcx, rdx
    rcx = t78;

    // 0x140a0670a: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3354;

    // 0x140a06711: sub rdx, r11
    rdx = t79;

    // 0x140a06714: mov r13, qword ptr [rbp - 0x78]
    r13 = v5637;

    // 0x140a06718: or r10, r13
    r10 = v6547;

    // 0x140a0671b: imul rdx, r10
    rdx = t80;

    // 0x140a0671f: sub rcx, r11
    rcx = t81;

    // 0x140a06722: add r11, rdx
    r11 = t82;

    // 0x140a06725: sub rcx, rdx
    rcx = t83;

    // 0x140a06728: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5679;

    // 0x140a06733: add rcx, r11
    rcx = v6868;

    // 0x140a0673e: add rsi, rbx
    rsi = v6701;

    // 0x140a06741: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6705;

    // 0x140a06753: add r8, rcx
    r8 = v6426;

    // 0x140a06756: mov r11, qword ptr [rbp - 0x30]
    r11 = v5313;

    // 0x140a0675e: add rsi, r8
    rsi = v6935;

    // 0x140a06761: sub rcx, r8
    rcx = v6921;

    // 0x140a06764: add r9, rcx
    r9 = v6947;

    // 0x140a06767: add rax, rcx
    rax = v6947;

    // 0x140a0676e: add rsi, r9
    rsi = v6971;

    // 0x140a06771: sub rax, r9
    rax = v6963;

    // 0x140a06774: mov r9, rdx
    r9 = v6884;

    // 0x140a0677b: add rax, rsi
    rax = v6975;

    // 0x140a06786: add r15, rdi
    r15 = v6470;

    // 0x140a06789: mov rax, qword ptr [rbp - 0x40]
    rax = v6566;

    // 0x140a0678d: add rax, r15
    rax = v7016;

    // 0x140a06798: mov rax, qword ptr [rbp - 0x48]
    rax = t84;

    // 0x140a067ae: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3478;

    // 0x140a067bd: add rax, rdx
    rax = v7060;

    // 0x140a067d2: mov r8, qword ptr [rbp - 8]
    r8 = v6664;

    // 0x140a067d9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3491;

    // 0x140a067e0: lea rcx, [rax + rsi]
    rcx = t85;

    // 0x140a067e4: imul rcx, r10
    rcx = t86;

    // 0x140a067f2: imul rdx, rsi
    rdx = t87;

    // 0x140a067f6: add rdx, rax
    rdx = t88;

    // 0x140a067f9: sub rdx, rcx
    rdx = t89;

    // 0x140a067fc: add rcx, r8
    rcx = t90;

    // 0x140a06809: add rax, rcx
    rax = t91;

    // 0x140a06810: add rax, rdx
    rax = v7141;

    // 0x140a0681b: mov rax, qword ptr [rbp - 0x60]
    rax = v5171;

    // 0x140a0681f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6316;

    // 0x140a06826: sub rax, r8
    rax = t92;

    // 0x140a06829: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6352;

    // 0x140a06830: sub rax, r15
    rax = t93;

    // 0x140a06833: mov rcx, rax
    rcx = v7186;

    // 0x140a06840: add rax, rcx
    rax = t94;

    // 0x140a06843: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5102;

    // 0x140a06847: imul rax, rbx
    rax = t95;

    // 0x140a0684b: lea rcx, [r15 + rax]
    rcx = t96;

    // 0x140a0684f: add rcx, qword ptr [rbp - 0x50]
    rcx = t97;

    // 0x140a0685d: sub rdx, rcx
    rdx = t98;

    // 0x140a06864: add rcx, rdx
    rcx = v7214;

    // 0x140a06871: sub rsi, rcx
    rsi = t99;

    // 0x140a06874: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5730;

    // 0x140a06882: sub rcx, rdx
    rcx = v7268;

    // 0x140a06885: sub rcx, rax
    rcx = t100;

    // 0x140a06888: sub rcx, rsi
    rcx = v7284;

    // 0x140a0688b: mov r10, rsi
    r10 = v7264;

    // 0x140a0688e: mov rsi, rcx
    rsi = v7292;

    // 0x140a0689b: add rcx, rsi
    rcx = t101;

    // 0x140a0689e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3374;

    // 0x140a068a5: mov r8, qword ptr [rbp - 0x98]
    r8 = v4446;

    // 0x140a068b6: add r8, rax
    r8 = t102;

    // 0x140a068b9: add r8, rdx
    r8 = v7342;

    // 0x140a068bc: add r8, r10
    r8 = v7350;

    // 0x140a068c9: add rax, r8
    rax = t103;

    // 0x140a068d0: add rax, rcx
    rax = v7368;

    // 0x140a068f3: add rcx, rax
    rcx = v7405;

    // 0x140a06908: add rax, rsi
    rax = v7314;

    // 0x140a0691c: add rdx, rcx
    rdx = v7439;

    // 0x140a06939: mov r10, qword ptr [rbp - 0x38]
    r10 = v6385;

    // 0x140a0694d: imul rcx, rbx
    rcx = t104;

    // 0x140a06951: mov rdx, r13
    rdx = v6847;

    // 0x140a06954: or rdx, r11
    rdx = v6933;

    // 0x140a06957: sub r14, rcx
    r14 = t105;

    // 0x140a06964: add rsi, r14
    rsi = t106;

    // 0x140a0696b: sub r14, rsi
    r14 = v7509;

    // 0x140a06978: add rdx, r14
    rdx = t107;

    // 0x140a0697f: add rax, qword ptr [rbp - 0x120]
    rax = v3304;

    // 0x140a0698d: add rax, rcx
    rax = t108;

    // 0x140a06990: add rax, rsi
    rax = v7577;

    // 0x140a06993: add rax, rdx
    rax = v7585;

    // 0x140a069a0: add rcx, rax
    rcx = t109;

    // 0x140a069a3: add rcx, qword ptr [rbp - 0x10]
    rcx = t110;

    // 0x140a069ae: pop rbp
    rbp = v2057;

    // 0x1405c12fb: mov rbp, rsp
    rbp = v7632;

    // 0x1405c1305: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1405c130d: mov r10, qword ptr [r12 + 0x100]
    r10 = v7045;

    // 0x1405c1319: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v7451;

    // 0x1405c132e: shr r10d, 0x1f
    r10 = t111;

    // 0x1405c1339: mov rdx, r9
    rdx = v7688;

    // 0x1405c1357: imul rdi, r10
    rdi = t112;

    // 0x1405c1382: mov r14, rsi
    r14 = v7758;

    // 0x1405c13c3: sub rcx, rdi
    rcx = t113;

    // 0x1405c13c9: add rax, rdi
    rax = t114;

    // 0x1405c13d2: imul rcx, rdi
    rcx = v7837;

    // 0x1405c13d6: add rax, rcx
    rax = t115;

    // 0x1405c13d9: mov rcx, qword ptr [r12]
    rcx = v6602;

    // 0x1405c13e4: mov rcx, qword ptr [r12 + 8]
    rcx = v6592;

    // 0x1405c13ed: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6757;

    // 0x1405c13f9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6810;

    // 0x1405c1402: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405c1411: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6890;

    // 0x1405c141d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6997;

    // 0x1405c142c: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7026;

    // 0x1405c144a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1405c1459: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1405c1465: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7153;

    // 0x1405c1474: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7380;

    // 0x1405c149b: mov r14, rdx
    r14 = v8053;

    // 0x1405c149e: xor r14, r15
    r14 = v8055;

    // 0x1405c14a5: mov rcx, r14
    rcx = v8066;

    // 0x1405c14ac: mov rax, r14
    rax = v8066;

    // 0x1405c14c7: mov r14, rdx
    r14 = v8053;

    // 0x1405c14ca: xor r14, r15
    r14 = v8106;

    // 0x1405c14d1: mov rcx, r14
    rcx = v8117;

    // 0x1405c14df: mov r12, r14
    r12 = v8117;

    // 0x1405c150a: mov r14, rdx
    r14 = v8053;

    // 0x1405c150d: xor r14, rax
    r14 = v8184;

    // 0x1405c1514: mov rcx, r14
    rcx = v8195;

    // 0x1405c151b: mov r13, r14
    r13 = v8195;

    // 0x1405c1522: shr r13, cl
    r13 = v8210;

    // 0x1405c1558: or rcx, r15
    rcx = v8177;

    // 0x1405c1568: xor rdx, rsi
    rdx = v8286;

    // 0x1405c156f: mov rcx, rdx
    rcx = v8295;

    // 0x1405c1576: mov r15, rdx
    r15 = v8295;

    // 0x1405c15a1: or ecx, r10d
    rcx = t116;

    // 0x1405c15a4: mov r15, qword ptr [rbp - 0x88]
    r15 = v7692;

    // 0x1405c15b2: imul rax, rcx
    rax = t117;

    // 0x1405c15b6: mov r12, rcx
    r12 = v8364;

    // 0x1405c15b9: sub r13, rax
    r13 = t118;

    // 0x1405c15bc: imul r13, rdi
    r13 = v8389;

    // 0x1405c15c3: add r14, rax
    r14 = t119;

    // 0x1405c15c6: add r14, r13
    r14 = t120;

    // 0x1405c15ec: mov rsi, rcx
    rsi = v8456;

    // 0x1405c15fc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7934;

    // 0x1405c1603: mov rcx, rdx
    rcx = v8469;

    // 0x1405c1630: mov rdx, r9
    rdx = v8510;

    // 0x1405c1643: imul r10, rsi
    r10 = v8493;

    // 0x1405c165a: mov r13, r12
    r13 = v8387;

    // 0x1405c165d: imul r8, r12
    r8 = t121;

    // 0x1405c1661: add rdx, r8
    rdx = t122;

    // 0x1405c167b: mov r12, qword ptr [rbp - 0x18]
    r12 = v7790;

    // 0x1405c1683: add rax, rdx
    rax = v8607;

    // 0x1405c168a: sub r8, rdx
    r8 = v8599;

    // 0x1405c16dc: imul r10, rsi
    r10 = v8682;

    // 0x1405c16f3: imul r8, r13
    r8 = t123;

    // 0x1405c16fb: add r9, r8
    r9 = t124;

    // 0x1405c1719: add rax, r9
    rax = v8806;

    // 0x1405c1720: sub rdx, r9
    rdx = v8798;

    // 0x1405c176d: imul rcx, rsi
    rcx = v8876;

    // 0x1405c1784: imul r8, r13
    r8 = t125;

    // 0x1405c1788: add r9, r8
    r9 = t126;

    // 0x1405c17a5: add rdi, r9
    rdi = v8970;

    // 0x1405c17af: sub rdx, r9
    rdx = v8978;

    // 0x1405c17bf: mov r13, rcx
    r13 = v9019;

    // 0x1405c1807: sub rdx, r9
    rdx = v9089;

    // 0x1405c181e: add rcx, r9
    rcx = v9115;

    // 0x1405c182e: mov r15, rdx
    r15 = v9133;

    // 0x1405c183b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8012;

    // 0x1405c183f: mov rbx, rdi
    rbx = v9145;

    // 0x1405c1842: xor rbx, r9
    rbx = t127;

    // 0x1405c1845: imul rbx, r9
    rbx = t128;

    // 0x1405c1849: mov rcx, rbx
    rcx = v9156;

    // 0x1405c184c: shr rcx, 0x3c
    rcx = t129;

    // 0x1405c1850: mov rdx, rbx
    rdx = v9156;

    // 0x1405c1853: shr rdx, 0x20
    rdx = t130;

    // 0x1405c1857: shr rdx, cl
    rdx = t131;

    // 0x1405c185a: mov rax, qword ptr [rbp - 0x10]
    rax = v7758;

    // 0x1405c1862: add r15, r8
    r15 = v9141;

    // 0x1405c186c: xor rdx, rbx
    rdx = t132;

    // 0x1405c186f: imul rdx, r9
    rdx = t133;

    // 0x1405c187d: mov r9, rdi
    r9 = v9145;

    // 0x1405c1880: xor r9, r8
    r9 = t134;

    // 0x1405c1883: imul r9, r8
    r9 = t135;

    // 0x1405c1887: mov rcx, r9
    rcx = v9232;

    // 0x1405c188a: shr rcx, 0x3c
    rcx = t136;

    // 0x1405c188e: mov rbx, r9
    rbx = v9232;

    // 0x1405c1891: shr rbx, 0x20
    rbx = t137;

    // 0x1405c1895: shr rbx, cl
    rbx = t138;

    // 0x1405c1898: xor rbx, r9
    rbx = t139;

    // 0x1405c189b: imul rbx, r8
    rbx = t140;

    // 0x1405c189f: xor rbx, rdx
    rbx = t141;

    // 0x1405c18ac: mov r12, rdi
    r12 = v9145;

    // 0x1405c18af: xor r12, r15
    r12 = t142;

    // 0x1405c18b2: imul r12, r15
    r12 = t143;

    // 0x1405c18b6: mov rcx, r12
    rcx = v9290;

    // 0x1405c18b9: shr rcx, 0x3c
    rcx = t144;

    // 0x1405c18bd: mov r9, r12
    r9 = v9290;

    // 0x1405c18c0: shr r9, 0x20
    r9 = t145;

    // 0x1405c18c4: shr r9, cl
    r9 = t146;

    // 0x1405c18d1: add r8, rbx
    r8 = t147;

    // 0x1405c18d4: xor r9, r12
    r9 = t148;

    // 0x1405c18d7: imul r9, r15
    r9 = t149;

    // 0x1405c18db: xor r9, rdx
    r9 = t150;

    // 0x1405c18e8: mov r15, rdi
    r15 = v9145;

    // 0x1405c18eb: xor r15, rbx
    r15 = t151;

    // 0x1405c18ee: imul r15, rbx
    r15 = t152;

    // 0x1405c18f2: mov rcx, r15
    rcx = v9358;

    // 0x1405c18f5: shr rcx, 0x3c
    rcx = t153;

    // 0x1405c18f9: mov r12, r15
    r12 = v9358;

    // 0x1405c18fc: shr r12, 0x20
    r12 = t154;

    // 0x1405c1900: shr r12, cl
    r12 = t155;

    // 0x1405c190d: xor rcx, r9
    rcx = t156;

    // 0x1405c1910: xor r12, r15
    r12 = t157;

    // 0x1405c1913: imul r12, rbx
    r12 = t158;

    // 0x1405c1917: xor r12, rdx
    r12 = t159;

    // 0x1405c1924: xor rbx, r12
    rbx = t160;

    // 0x1405c1927: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8644;

    // 0x1405c1941: or rbx, rcx
    rbx = t161;

    // 0x1405c1944: sete r9b
    r9 = t162;

    // 0x1405c1952: mov rax, rdi
    rax = v9145;

    // 0x1405c1955: xor rax, rbx
    rax = t163;

    // 0x1405c1958: imul rax, rbx
    rax = t164;

    // 0x1405c195c: mov rcx, rax
    rcx = v9475;

    // 0x1405c195f: shr rcx, 0x3c
    rcx = t165;

    // 0x1405c1963: mov r15, rax
    r15 = v9475;

    // 0x1405c1966: shr r15, 0x20
    r15 = t166;

    // 0x1405c196a: shr r15, cl
    r15 = t167;

    // 0x1405c196d: xor r15, rax
    r15 = t168;

    // 0x1405c1970: imul r15, rbx
    r15 = t169;

    // 0x1405c1974: xor r15, rdx
    r15 = t170;

    // 0x1405c1986: sete dl
    rdx = t171;

    // 0x1405c1989: and edx, r9d
    rdx = t172;

    // 0x1405c198c: imul rdx, r8
    rdx = t173;

    // 0x1405c199a: mov r12, qword ptr [rbp - 0xc8]
    r12 = v7960;

    // 0x1405c19a1: mov r9, r12
    r9 = v9555;

    // 0x1405c19a4: xor r9, r8
    r9 = v9553;

    // 0x1405c19ab: mov rcx, r9
    rcx = v9566;

    // 0x1405c19b2: mov rdi, r9
    rdi = v9566;

    // 0x1405c19c9: mov r15, r12
    r15 = v9555;

    // 0x1405c19cc: xor r15, rbx
    r15 = v9602;

    // 0x1405c19d3: mov rcx, r15
    rcx = v9613;

    // 0x1405c19da: mov r9, r15
    r9 = v9613;

    // 0x1405c19fc: mov rbx, r12
    rbx = v9555;

    // 0x1405c19ff: xor rbx, r8
    rbx = v9664;

    // 0x1405c1a06: mov rcx, rbx
    rcx = v9675;

    // 0x1405c1a0d: mov r15, rbx
    r15 = v9675;

    // 0x1405c1a48: mov rbx, r12
    rbx = v9555;

    // 0x1405c1a4b: xor rbx, r9
    rbx = v9747;

    // 0x1405c1a52: mov rcx, rbx
    rcx = v9758;

    // 0x1405c1a59: mov r15, rbx
    r15 = v9758;

    // 0x1405c1a60: shr r15, cl
    r15 = v9773;

    // 0x1405c1a7d: mov r11, qword ptr [rbp - 0x50]
    r11 = v8458;

    // 0x1405c1a92: sub r9, rdx
    r9 = t174;

    // 0x1405c1a95: imul r9, rbx
    r9 = v9838;

    // 0x1405c1aae: mov rax, qword ptr [rbp - 0x48]
    rax = v8615;

    // 0x1405c1abd: mov rax, qword ptr [rbp - 0x38]
    rax = v8812;

    // 0x1405c1ad0: mov r15, rax
    r15 = v9895;

    // 0x1405c1ae1: mov rsi, r12
    rsi = v9555;

    // 0x1405c1ae4: xor rsi, rax
    rsi = v9915;

    // 0x1405c1aeb: mov rcx, rsi
    rcx = v9926;

    // 0x1405c1af2: mov r8, rsi
    r8 = v9926;

    // 0x1405c1b0d: add r9, rdx
    r9 = t175;

    // 0x1405c1b10: mov rax, r8
    rax = v9966;

    // 0x1405c1b13: sub rax, r9
    rax = t176;

    // 0x1405c1b20: add rdx, rax
    rdx = t177;

    // 0x1405c1b2d: mov rax, rbx
    rax = v9889;

    // 0x1405c1b30: xor rax, r8
    rax = v10012;

    // 0x1405c1b37: mov rcx, rax
    rcx = v10023;

    // 0x1405c1b3e: mov rdi, rax
    rdi = v10023;

    // 0x1405c1b55: mov r10, rbx
    r10 = v9889;

    // 0x1405c1b58: xor r10, rsi
    r10 = v10059;

    // 0x1405c1b5f: mov rcx, r10
    rcx = v10070;

    // 0x1405c1b66: mov rax, r10
    rax = v10070;

    // 0x1405c1b88: mov r10, rbx
    r10 = v9889;

    // 0x1405c1b8b: mov rsi, rbx
    rsi = v9889;

    // 0x1405c1b95: xor r10, r8
    r10 = v10121;

    // 0x1405c1b9c: mov rcx, r10
    rcx = v10145;

    // 0x1405c1ba3: mov r14, r10
    r14 = v10145;

    // 0x1405c1bba: mov r11, rcx
    r11 = v10176;

    // 0x1405c1bd8: mov rbx, rcx
    rbx = v10216;

    // 0x1405c1be9: mov r8, rsi
    r8 = v10125;

    // 0x1405c1bec: xor r8, rdi
    r8 = v10236;

    // 0x1405c1bf3: mov rcx, r8
    rcx = v10247;

    // 0x1405c1bfa: mov r10, r8
    r10 = v10247;

    // 0x1405c1c23: mov rax, rbx
    rax = v10223;

    // 0x1405c1c34: add rdx, r9
    rdx = v9984;

    // 0x1405c1c37: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7790;

    // 0x1405c1c3d: mov rcx, rax
    rcx = v10348;

    // 0x1405c1c44: mov rax, qword ptr [rbp - 0x20]
    rax = v8568;

    // 0x1405c1c58: sub rsi, rdx
    rsi = t178;

    // 0x1405c1c5f: lea rcx, [rdx + rsi]
    rcx = v10338;

    // 0x1405c1c6d: sub r13, rcx
    r13 = t179;

    // 0x1405c1c74: add rcx, r13
    rcx = v10402;

    // 0x1405c1c81: sub r11, rcx
    r11 = t180;

    // 0x1405c1c8e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7656;

    // 0x1405c1c92: mov r9, rdi
    r9 = v10438;

    // 0x1405c1c95: xor r9, r14
    r9 = t181;

    // 0x1405c1c98: imul r9, r14
    r9 = t182;

    // 0x1405c1c9c: mov rcx, r9
    rcx = v10449;

    // 0x1405c1c9f: shr rcx, 0x3c
    rcx = t183;

    // 0x1405c1ca3: mov r8, r9
    r8 = v10449;

    // 0x1405c1ca6: shr r8, 0x20
    r8 = t184;

    // 0x1405c1caa: shr r8, cl
    r8 = t185;

    // 0x1405c1cad: xor r8, r9
    r8 = t186;

    // 0x1405c1cba: mov r12, rdi
    r12 = v10438;

    // 0x1405c1cbd: xor r12, r15
    r12 = t187;

    // 0x1405c1cc0: imul r12, r15
    r12 = t188;

    // 0x1405c1cc4: mov rcx, r12
    rcx = v10496;

    // 0x1405c1cc7: shr rcx, 0x3c
    rcx = t189;

    // 0x1405c1ccb: mov r9, r12
    r9 = v10496;

    // 0x1405c1cce: shr r9, 0x20
    r9 = t190;

    // 0x1405c1cd2: shr r9, cl
    r9 = t191;

    // 0x1405c1cd5: imul r8, r14
    r8 = t192;

    // 0x1405c1cd9: xor r9, r12
    r9 = t193;

    // 0x1405c1cdc: imul r9, r15
    r9 = t194;

    // 0x1405c1ce0: xor r8, r9
    r8 = t195;

    // 0x1405c1ced: mov r15, rdi
    r15 = v10438;

    // 0x1405c1cf0: xor r15, r14
    r15 = t196;

    // 0x1405c1cf3: imul r15, r14
    r15 = t197;

    // 0x1405c1cf7: mov rcx, r15
    rcx = v10558;

    // 0x1405c1cfa: shr rcx, 0x3c
    rcx = t198;

    // 0x1405c1cfe: mov r12, r15
    r12 = v10558;

    // 0x1405c1d01: shr r12, 0x20
    r12 = t199;

    // 0x1405c1d05: shr r12, cl
    r12 = t200;

    // 0x1405c1d12: xor rcx, r8
    rcx = t201;

    // 0x1405c1d15: xor r12, r15
    r12 = t202;

    // 0x1405c1d18: imul r12, r14
    r12 = t203;

    // 0x1405c1d1c: xor r12, r9
    r12 = t204;

    // 0x1405c1d29: xor r8, r12
    r8 = t205;

    // 0x1405c1d2c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7669;

    // 0x1405c1d3d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7758;

    // 0x1405c1d50: or r8, rcx
    r8 = t206;

    // 0x1405c1d53: sete r8b
    r8 = t207;

    // 0x1405c1d57: and r8b, bl
    r8 = t208;

    // 0x1405c1d64: mov rax, rdi
    rax = v10438;

    // 0x1405c1d67: xor rax, r15
    rax = t209;

    // 0x1405c1d6a: imul rax, r15
    rax = t210;

    // 0x1405c1d6e: mov rcx, rax
    rcx = v10689;

    // 0x1405c1d71: shr rcx, 0x3c
    rcx = t211;

    // 0x1405c1d75: mov r12, rax
    r12 = v10689;

    // 0x1405c1d78: shr r12, 0x20
    r12 = t212;

    // 0x1405c1d7c: shr r12, cl
    r12 = t213;

    // 0x1405c1d7f: xor r12, rax
    r12 = t214;

    // 0x1405c1d82: imul r12, r15
    r12 = t215;

    // 0x1405c1d86: xor r12, r9
    r12 = t216;

    // 0x1405c1d98: sete bl
    rbx = t217;

    // 0x1405c1da5: xor rdi, rax
    rdi = t218;

    // 0x1405c1da8: imul rdi, rax
    rdi = t219;

    // 0x1405c1dac: mov rcx, rdi
    rcx = v10764;

    // 0x1405c1daf: shr rcx, 0x3c
    rcx = t220;

    // 0x1405c1db3: mov r12, rdi
    r12 = v10764;

    // 0x1405c1db6: shr r12, 0x20
    r12 = t221;

    // 0x1405c1dba: shr r12, cl
    r12 = t222;

    // 0x1405c1dc3: xor r12, rdi
    r12 = t223;

    // 0x1405c1dc6: imul r12, rax
    r12 = t224;

    // 0x1405c1dca: xor r12, r9
    r12 = t225;

    // 0x1405c1dd4: mov rax, r12
    rax = v10813;

    // 0x1405c1dd7: sub rax, rdx
    rax = t226;

    // 0x1405c1dda: sub rax, rsi
    rax = v10833;

    // 0x1405c1ddd: sub rax, r13
    rax = v10841;

    // 0x1405c1de0: sub rax, r11
    rax = v10849;

    // 0x1405c1ded: add rcx, rax
    rcx = t227;

    // 0x1405c1df0: add rdx, qword ptr [rbp - 0xd0]
    rdx = t228;

    // 0x1405c1df7: add rdx, rsi
    rdx = v10875;

    // 0x1405c1dfa: add rdx, r13
    rdx = v10883;

    // 0x1405c1dfd: add rdx, r11
    rdx = v10891;

    // 0x1405c1e0a: add rax, rdx
    rax = t229;

    // 0x1405c1e11: add rax, rcx
    rax = v10909;

    // 0x1405c1e24: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9874;

    // 0x1405c1e2b: mov rdx, r15
    rdx = v10957;

    // 0x1405c1e31: mov r8, qword ptr [rbp - 0x80]
    r8 = v7895;

    // 0x1405c1e35: sub r8, rdx
    r8 = v10968;

    // 0x1405c1e38: mov al, byte ptr [rbp - 4]
    rax = t230;

    // 0x1405c1e3b: or al, r14b
    rax = t231;

    // 0x1405c1e44: or rax, qword ptr [rbp - 0x48]
    rax = v9895;

    // 0x1405c1e48: mov rsi, r8
    rsi = v10970;

    // 0x1405c1e53: mov rdi, r15
    rdi = v10957;

    // 0x1405c1e59: add rdx, rsi
    rdx = v11005;

    // 0x1405c1e5c: sub rdi, rdx
    rdi = v11013;

    // 0x1405c1e5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v10348;

    // 0x1405c1e67: add rsi, rdi
    rsi = v11038;

    // 0x1405c1e6a: sub r8, rsi
    r8 = v10970;

    // 0x1405c1e75: mov rsi, r15
    rsi = v10957;

    // 0x1405c1e7e: mov r9, qword ptr [rbp - 0x20]
    r9 = v10370;

    // 0x1405c1e82: mov rcx, r9
    rcx = v11084;

    // 0x1405c1e89: sub rsi, rdx
    rsi = v11077;

    // 0x1405c1e8c: sub rsi, rcx
    rsi = v11092;

    // 0x1405c1e8f: sub rsi, rdi
    rsi = v11100;

    // 0x1405c1e92: add rdi, rdx
    rdi = v11020;

    // 0x1405c1e95: mov rdx, r8
    rdx = v11050;

    // 0x1405c1e98: sub rdx, rcx
    rdx = v11124;

    // 0x1405c1e9b: add rdi, rcx
    rdi = v11088;

    // 0x1405c1ea3: sub rdx, rsi
    rdx = v11126;

    // 0x1405c1ea6: add rdi, rsi
    rdi = v11142;

    // 0x1405c1eb1: add rdi, rdx
    rdi = v11173;

    // 0x1405c1eb8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10296;

    // 0x1405c1ec7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7908;

    // 0x1405c1ece: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7999;

    // 0x1405c1ed5: sub rdx, rsi
    rdx = t232;

    // 0x1405c1f05: mov rcx, rdx
    rcx = v11216;

    // 0x1405c1f0c: add rcx, rsi
    rcx = v11214;

    // 0x1405c1f16: mov rdx, r15
    rdx = v10957;

    // 0x1405c1f19: mov r12, qword ptr [rbp - 0x28]
    r12 = v7921;

    // 0x1405c1f1d: or rdx, r12
    rdx = v11330;

    // 0x1405c1f20: lea rcx, [r15 + r12]
    rcx = v11330;

    // 0x1405c1f24: mov r14, rcx
    r14 = v11339;

    // 0x1405c1f27: sub r14, rdx
    r14 = t233;

    // 0x1405c1f34: mov rsi, r12
    rsi = v11330;

    // 0x1405c1f37: and rsi, rdx
    rsi = t234;

    // 0x1405c1f3a: mov rdi, rcx
    rdi = v11339;

    // 0x1405c1f3d: and rdi, rdx
    rdi = t235;

    // 0x1405c1f40: mov r8, r12
    r8 = v11330;

    // 0x1405c1f43: shr r8, 0x26
    r8 = t236;

    // 0x1405c1f47: mov r9, r15
    r9 = v10957;

    // 0x1405c1f51: or ebx, r8d
    rbx = t237;

    // 0x1405c1f57: adc r9d, r8d
    r9 = t238;

    // 0x1405c1f5a: and rdx, r14
    rdx = t239;

    // 0x1405c1f60: sbb r9d, ebx
    r9 = t240;

    // 0x1405c1f63: shl r9, 0x26
    r9 = t241;

    // 0x1405c1f67: or r9, rdx
    r9 = t242;

    // 0x1405c1f6a: mov r10, qword ptr [rbp - 0x30]
    r10 = v7947;

    // 0x1405c1f6e: mov rdx, r10
    rdx = v11454;

    // 0x1405c1f71: sub rdx, r9
    rdx = t243;

    // 0x1405c1f78: add rdx, r9
    rdx = v11447;

    // 0x1405c1f85: mov rsi, r15
    rsi = v10957;

    // 0x1405c1f8b: and rcx, rax
    rcx = t244;

    // 0x1405c1f8e: mov rdi, r12
    rdi = v11330;

    // 0x1405c1f91: shr rdi, 0x25
    rdi = t245;

    // 0x1405c1f95: mov r8, r15
    r8 = v10957;

    // 0x1405c1f9f: or ebx, edi
    rbx = t246;

    // 0x1405c1fa4: adc r8d, edi
    r8 = t247;

    // 0x1405c1fa7: and r14, rax
    r14 = t248;

    // 0x1405c1fad: sbb r8d, ebx
    r8 = t249;

    // 0x1405c1fb0: shl r8, 0x25
    r8 = t250;

    // 0x1405c1fb4: sub r14, rdx
    r14 = t251;

    // 0x1405c1fb7: add r14, r8
    r14 = t252;

    // 0x1405c1fbe: add r14, rdx
    r14 = v11470;

    // 0x1405c1fc1: mov rdi, r14
    rdi = v11592;

    // 0x1405c1fd2: imul rsi, r10
    rsi = t253;

    // 0x1405c1fd6: mov r13, r15
    r13 = v10957;

    // 0x1405c1fdc: or edx, r12d
    rdx = t254;

    // 0x1405c1fdf: lea ecx, [r15 + r12]
    rcx = t255;

    // 0x1405c1fe3: mov r14, r12
    r14 = v11330;

    // 0x1405c1fe6: mov eax, ecx
    rax = t255;

    // 0x1405c1fea: sub rsi, rdi
    rsi = t256;

    // 0x1405c2007: and eax, edx
    rax = t257;

    // 0x1405c2010: mov rdx, r12
    rdx = v11330;

    // 0x1405c2013: shr rdx, 0x15
    rdx = t258;

    // 0x1405c2017: mov r12, r15
    r12 = v10957;

    // 0x1405c2024: lea r8d, [r12 + rdx]
    r8 = t259;

    // 0x1405c2028: or r12d, edx
    r12 = t260;

    // 0x1405c202f: seta bl
    rbx = t261;

    // 0x1405c2037: seta r15b
    r15 = t262;

    // 0x1405c203b: add r8d, ebx
    r8 = t263;

    // 0x1405c203e: mov edi, ebx
    rdi = t264;

    // 0x1405c2040: mov esi, r8d
    rsi = t263;

    // 0x1405c2043: sub r8d, r12d
    r8 = t265;

    // 0x1405c2046: sub r8d, r15d
    r8 = t266;

    // 0x1405c2049: mov ebx, r8d
    rbx = t266;

    // 0x1405c204c: shl r8, 0x15
    r8 = t267;

    // 0x1405c2050: or rcx, r8
    rcx = v11814;

    // 0x1405c2058: and esi, eax
    rsi = t268;

    // 0x1405c205a: and ebx, eax
    rbx = t269;

    // 0x1405c2062: mov r9, r14
    r9 = v11634;

    // 0x1405c2065: shr r9, 0x2a
    r9 = t270;

    // 0x1405c2070: mov r8, r13
    r8 = v11619;

    // 0x1405c2080: lea eax, [r8 + r9]
    rax = t271;

    // 0x1405c2084: or r8d, r9d
    r8 = t272;

    // 0x1405c208d: seta r11b
    r11 = t273;

    // 0x1405c2091: mov r10d, edi
    r10 = t264;

    // 0x1405c2097: add edx, edi
    rdx = t274;

    // 0x1405c20a1: sete dil
    rdi = t275;

    // 0x1405c20a5: mov edx, edi
    rdx = t276;

    // 0x1405c20a7: and edx, r10d
    rdx = t277;

    // 0x1405c20aa: or edx, r11d
    rdx = t278;

    // 0x1405c20b2: seta r10b
    r10 = t279;

    // 0x1405c20ba: add r12d, r15d
    r12 = t280;

    // 0x1405c20bd: neg r12d
    r12 = t281;

    // 0x1405c20c9: sete bl
    rbx = t282;

    // 0x1405c20cc: mov r12d, ebx
    r12 = t283;

    // 0x1405c20cf: and r12d, r15d
    r12 = t284;

    // 0x1405c20d2: or r12d, r10d
    r12 = t285;

    // 0x1405c20d5: add eax, edx
    rax = t286;

    // 0x1405c20d7: mov r9d, eax
    r9 = t286;

    // 0x1405c20da: sub eax, r8d
    rax = t287;

    // 0x1405c20dd: sub eax, r12d
    rax = t288;

    // 0x1405c20e0: mov esi, eax
    rsi = t288;

    // 0x1405c20e2: shl rax, 0x2a
    rax = t289;

    // 0x1405c20f0: and rcx, r15
    rcx = t290;

    // 0x1405c20f3: or rcx, rax
    rcx = t291;

    // 0x1405c20f6: shr r14, 0x3f
    r14 = t292;

    // 0x1405c20fe: mov eax, r14d
    rax = t293;

    // 0x1405c2101: xor al, r13b
    rax = t294;

    // 0x1405c2104: or r14b, r13b
    r14 = v12105;

    // 0x1405c2107: xor r14b, al
    r14 = t295;

    // 0x1405c210f: and r9d, eax
    r9 = t296;

    // 0x1405c2112: and esi, eax
    rsi = t297;

    // 0x1405c211c: mov rax, qword ptr [rbp - 0x88]
    rax = v8990;

    // 0x1405c2123: mov r13, qword ptr [rbp - 0x108]
    r13 = v9191;

    // 0x1405c212a: mov r15, qword ptr [rbp - 0xf8]
    r15 = v9433;

    // 0x1405c2135: and dil, byte ptr [rbp - 0x70]
    rdi = t298;

    // 0x1405c2139: or r11b, dil
    r11 = t299;

    // 0x1405c213c: add edx, dword ptr [rbp - 0x90]
    rdx = t300;

    // 0x1405c2148: sete dl
    rdx = t301;

    // 0x1405c214b: and dl, r11b
    rdx = t302;

    // 0x1405c214e: or dl, byte ptr [rbp - 0x28]
    rdx = t303;

    // 0x1405c2151: xor dl, r14b
    rdx = t304;

    // 0x1405c2157: seta al
    rax = t305;

    // 0x1405c215a: and bl, byte ptr [rbp - 0x78]
    rbx = t306;

    // 0x1405c215d: or r10b, bl
    r10 = t307;

    // 0x1405c2160: add r12d, r8d
    r12 = t308;

    // 0x1405c2163: neg r12d
    r12 = t309;

    // 0x1405c216d: sete bl
    rbx = t310;

    // 0x1405c2170: and bl, r10b
    rbx = t311;

    // 0x1405c2173: or bl, al
    rbx = t312;

    // 0x1405c2175: xor bl, dl
    rbx = t313;

    // 0x1405c2177: movzx eax, bl
    rax = t314;

    // 0x1405c217a: shl rax, 0x3f
    rax = t315;

    // 0x1405c217e: btr rcx, 0x3f
    rcx = t316;

    // 0x1405c2183: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11592;

    // 0x1405c2187: sub rcx, rsi
    rcx = t317;

    // 0x1405c218a: add rcx, rax
    rcx = t318;

    // 0x1405c218d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11665;

    // 0x1405c2194: lea rax, [rsi + rdx]
    rax = v12329;

    // 0x1405c2198: sub rcx, rdx
    rcx = v12339;

    // 0x1405c219b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11646;

    // 0x1405c219f: sub rsi, rdx
    rsi = v12359;

    // 0x1405c21a2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10645;

    // 0x1405c21aa: add rax, rcx
    rax = v12349;

    // 0x1405c21ad: sub rsi, rcx
    rsi = v12361;

    // 0x1405c21b0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v10795;

    // 0x1405c21b8: add rsi, rax
    rsi = v12375;

    // 0x1405c21bf: mov rax, rcx
    rax = v12391;

    // 0x1405c21c2: mov rdi, rcx
    rdi = v12391;

    // 0x1405c21c5: or rax, rdx
    rax = v12369;

    // 0x1405c21d2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7973;

    // 0x1405c21d9: imul rdx, rcx
    rdx = t319;

    // 0x1405c21e1: add rdx, rcx
    rdx = v12429;

    // 0x1405c21eb: mov r10, qword ptr [rbp - 0x60]
    r10 = v7656;

    // 0x1405c21ef: mov rax, r10
    rax = v12458;

    // 0x1405c21f2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8038;

    // 0x1405c21f9: sub rax, rcx
    rax = t320;

    // 0x1405c21fc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9895;

    // 0x1405c2200: or rsi, qword ptr [rbp - 0x58]
    rsi = v9818;

    // 0x1405c2204: imul rsi, rax
    rsi = v12464;

    // 0x1405c2208: add rsi, rcx
    rsi = t321;

    // 0x1405c220b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10370;

    // 0x1405c220f: mov rax, qword ptr [rbp - 0x10]
    rax = v11260;

    // 0x1405c2226: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7960;

    // 0x1405c2235: add r8, rdx
    r8 = v12524;

    // 0x1405c2238: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9859;

    // 0x1405c223c: sub rcx, rsi
    rcx = t322;

    // 0x1405c2252: imul rax, r10
    rax = t323;

    // 0x1405c2256: sub rax, rsi
    rax = t324;

    // 0x1405c2259: sub rax, rcx
    rax = v12573;

    // 0x1405c225c: mov r11, rax
    r11 = v12581;

    // 0x1405c2267: lea rdi, [rsi + rcx]
    rdi = v12485;

    // 0x1405c226b: add rdi, r11
    rdi = v12606;

    // 0x1405c2280: mov r14, r10
    r14 = v12458;

    // 0x1405c2283: lea r13d, [r10 + rdx]
    r13 = t325;

    // 0x1405c2287: and r13d, edi
    r13 = t326;

    // 0x1405c228a: mov r11, rdx
    r11 = v12524;

    // 0x1405c2297: shr r14, 0x15
    r14 = t327;

    // 0x1405c22a0: seta bl
    rbx = t328;

    // 0x1405c22a3: add r14d, ebx
    r14 = t329;

    // 0x1405c22a6: add r11d, r14d
    r11 = t329;

    // 0x1405c22a9: mov r12d, r11d
    r12 = t329;

    // 0x1405c22ac: shl r11, 0x15
    r11 = t330;

    // 0x1405c22b0: or r13, r11
    r13 = t331;

    // 0x1405c22b3: and r12d, edi
    r12 = t332;

    // 0x1405c22b6: mov r15, rdx
    r15 = v12524;

    // 0x1405c22c3: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7656;

    // 0x1405c22c7: shr rcx, 0x2a
    rcx = t333;

    // 0x1405c22d1: seta r9b
    r9 = t334;

    // 0x1405c22df: sete r10b
    r10 = t335;

    // 0x1405c22e3: mov r14d, r10d
    r14 = t336;

    // 0x1405c22e6: and r14d, ebx
    r14 = t337;

    // 0x1405c22e9: or r14d, r9d
    r14 = t338;

    // 0x1405c22ec: add r14d, ecx
    r14 = t339;

    // 0x1405c22f9: and r13, rcx
    r13 = t340;

    // 0x1405c22fc: add r15d, r14d
    r15 = t339;

    // 0x1405c22ff: and edi, r15d
    rdi = t341;

    // 0x1405c2302: shl r15, 0x2a
    r15 = t342;

    // 0x1405c2306: or r13, r15
    r13 = t343;

    // 0x1405c2309: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7656;

    // 0x1405c230d: shr rcx, 0x3f
    rcx = t344;

    // 0x1405c2315: xor edx, ecx
    rdx = t345;

    // 0x1405c231a: mov r12, qword ptr [rbp - 0x118]
    r12 = v6600;

    // 0x1405c2321: mov r11, qword ptr [rbp - 0xe8]
    r11 = v10921;

    // 0x1405c232c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11177;

    // 0x1405c2335: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11309;

    // 0x1405c2341: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12397;

    // 0x1405c2355: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12439;

    // 0x1405c2364: seta cl
    rcx = t346;

    // 0x1405c2367: and r10b, bl
    r10 = t347;

    // 0x1405c236a: or r9b, r10b
    r9 = t348;

    // 0x1405c2374: sete bl
    rbx = t349;

    // 0x1405c2377: and bl, r9b
    rbx = t350;

    // 0x1405c237a: or bl, cl
    rbx = t351;

    // 0x1405c237c: xor bl, dl
    rbx = t352;

    // 0x1405c237e: btr r13, 0x3f
    r13 = t353;

    // 0x1405c2383: sub r13, rsi
    r13 = t354;

    // 0x1405c2386: movzx ecx, bl
    rcx = t355;

    // 0x1405c2389: shl rcx, 0x3f
    rcx = t356;

    // 0x1405c238d: add r13, rcx
    r13 = t357;

    // 0x1405c2390: sub r13, qword ptr [rbp - 0x40]
    r13 = v13039;

    // 0x1405c2394: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12591;

    // 0x1405c2398: sub r13, rcx
    r13 = v13047;

    // 0x1405c239b: sub rax, rcx
    rax = v12581;

    // 0x1405c239e: mov r10, qword ptr [rbp - 0x18]
    r10 = v10645;

    // 0x1405c23a6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12608;

    // 0x1405c23ad: add rcx, r13
    rcx = v13079;

    // 0x1405c23b0: sub rax, r13
    rax = v13065;

    // 0x1405c23b3: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10795;

    // 0x1405c23bb: add rax, rcx
    rax = v13081;

    // 0x1405c23d0: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7986;

    // 0x1405c23e0: add rax, rcx
    rax = v13124;

    // 0x1405c23eb: mov rax, qword ptr [rbp - 0x128]
    rax = v8025;

    // 0x1405c23f2: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9889;

    // 0x1405c23f9: sub rax, rcx
    rax = v13153;

    // 0x1405c2404: add rax, rcx
    rax = v13155;

    // 0x1405c2419: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9966;

    // 0x1405c2423: mov r8, qword ptr [rbp - 0x20]
    r8 = v10370;

    // 0x1405c242b: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10813;

    // 0x1405c2432: sub rcx, rdx
    rcx = t358;

    // 0x1405c2435: sub rcx, rax
    rcx = v13208;

    // 0x1405c2438: mov rsi, rcx
    rsi = v13216;

    // 0x1405c2445: add rcx, rsi
    rcx = t359;

    // 0x1405c2448: add rdx, qword ptr [rbp - 0xd0]
    rdx = t360;

    // 0x1405c244f: add rdx, rax
    rdx = v13236;

    // 0x1405c245c: add rax, rdx
    rax = t361;

    // 0x1405c2463: add rax, rcx
    rax = v13254;

    // 0x1405c2478: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9818;

    // 0x1405c247c: imul rax, rcx
    rax = v13285;

    // 0x1405c2491: imul r9, rcx
    r9 = v13295;

    // 0x1405c24a7: sub r9, rcx
    r9 = v13303;

    // 0x1405c24bc: sub r9, rdx
    r9 = v13321;

    // 0x1405c24d1: sub r9, rdi
    r9 = v13343;

    // 0x1405c24e5: sub r9, r8
    r9 = v13359;

    // 0x1405c24f6: add rax, rcx
    rax = v13401;

    // 0x1405c24f9: add rax, rdx
    rax = v13409;

    // 0x1405c24fc: add rax, rdi
    rax = v13417;

    // 0x1405c24ff: add rax, r8
    rax = v13425;

    // 0x1405c2502: add rax, r9
    rax = v13433;

    // 0x1405c2505: add rax, r11
    rax = t362;

    // 0x1405c2512: add rcx, rax
    rcx = t363;

    // 0x1405c251c: pop rbp
    rbp = v7627;

    // 0x1403c191d: mov rsp, r12
    rsp = v12893;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12908;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12921;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6810;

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
    r9 = v12934;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12534;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12958;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13103;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13134;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7070;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13169;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13499;

    // 0x14014ff7b: mov rax, rcx
    rax = v13493;

    // 0x14014ff88: mov r10, rsi
    r10 = v13627;

    // 0x14014ff8b: imul r10, r8
    r10 = t364;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13635;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t365;

    // 0x14014ff96: mov rcx, r10
    rcx = v13635;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t366;

    // 0x14014ff9d: shr rbx, cl
    rbx = t367;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13549;

    // 0x14014ffa3: xor rbx, r10
    rbx = t368;

    // 0x14014ffa6: imul rbx, r8
    rbx = t369;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t370;

    // 0x14014ffb1: or rax, r9
    rax = v13523;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t371;

    // 0x14014ffc9: neg rcx
    rcx = t372;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t373;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t374;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t375;

    // 0x14014fff8: imul rdx, rbx
    rdx = t376;

    // 0x140150003: sub r9, rdx
    r9 = t377;

    // 0x140150006: mov rdx, rax
    rdx = v13691;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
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
    *(uint8_t*)0x7fff001fee77 = t385;
    *(uint8_t*)0x7fff001fee76 = t386;
    *(uint8_t*)0x7fff001fee75 = t387;
    *(uint8_t*)0x7fff001fee74 = t388;
    *(uint8_t*)0x7fff001fee73 = t389;
    *(uint8_t*)0x7fff001fee72 = t390;
    *(uint8_t*)0x7fff001fee71 = t391;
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
    *(uint8_t*)0x7fff001fee97 = t392;
    *(uint8_t*)0x7fff001fee96 = t393;
    *(uint8_t*)0x7fff001fee95 = t394;
    *(uint8_t*)0x7fff001fee94 = t395;
    *(uint8_t*)0x7fff001fee93 = t396;
    *(uint8_t*)0x7fff001fee92 = t397;
    *(uint8_t*)0x7fff001fee91 = t398;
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
    *(uint8_t*)0x7fff001feecf = t399;
    *(uint8_t*)0x7fff001feece = t400;
    *(uint8_t*)0x7fff001feecd = t401;
    *(uint8_t*)0x7fff001feecc = t402;
    *(uint8_t*)0x7fff001feecb = t403;
    *(uint8_t*)0x7fff001feeca = t404;
    *(uint8_t*)0x7fff001feec9 = t405;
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
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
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
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t420;
    *(uint8_t*)0x7fff001fef3e = t421;
    *(uint8_t*)0x7fff001fef3d = t422;
    *(uint8_t*)0x7fff001fef3c = t423;
    *(uint8_t*)0x7fff001fef3b = t424;
    *(uint8_t*)0x7fff001fef3a = t425;
    *(uint8_t*)0x7fff001fef39 = t426;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t427;
    *(uint8_t*)0x7fff001fef46 = t428;
    *(uint8_t*)0x7fff001fef45 = t429;
    *(uint8_t*)0x7fff001fef44 = t430;
    *(uint8_t*)0x7fff001fef43 = t431;
    *(uint8_t*)0x7fff001fef42 = t432;
    *(uint8_t*)0x7fff001fef41 = t433;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t434;
    *(uint8_t*)0x7fff001fef66 = t435;
    *(uint8_t*)0x7fff001fef65 = t436;
    *(uint8_t*)0x7fff001fef64 = t437;
    *(uint8_t*)0x7fff001fef63 = t438;
    *(uint8_t*)0x7fff001fef62 = t439;
    *(uint8_t*)0x7fff001fef61 = t440;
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
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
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

    // 0x1403d98b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141474e22: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141474e33: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a059e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a05a9b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2956;

    // 0x140a05ae2: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3043;

    // 0x140a05afe: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v2880;

    // 0x140a05b34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a05b3b: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3158;

    // 0x140a05b4c: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3175;

    // 0x140a05b62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x21dbd7a4516523f3;

    // 0x140a05b75: cmp r14, r8
    *(bytes<0>*)<sym> = 0x21dbd7a4516523f4;

    // 0x140a05b7c: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3228;

    // 0x140a05bb2: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v3304;

    // 0x140a05beb: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t462;
    *(uint8_t*)0x7fff001fed3e = t463;
    *(uint8_t*)0x7fff001fed3d = t464;
    *(uint8_t*)0x7fff001fed3c = t465;
    *(uint8_t*)0x7fff001fed3b = t466;
    *(uint8_t*)0x7fff001fed3a = t467;
    *(uint8_t*)0x7fff001fed39 = t468;
    *(uint64_t*)0x7fff001fed38 = v3354;

    // 0x140a05bff: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3374;

    // 0x140a05c0b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v3387;

    // 0x140a05c17: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v3400;

    // 0x140a05c23: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3413;

    // 0x140a05c2c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t483;
    *(uint8_t*)0x7fff001fed4e = t484;
    *(uint8_t*)0x7fff001fed4d = t485;
    *(uint8_t*)0x7fff001fed4c = t486;
    *(uint8_t*)0x7fff001fed4b = t487;
    *(uint8_t*)0x7fff001fed4a = t488;
    *(uint8_t*)0x7fff001fed49 = t489;
    *(uint64_t*)0x7fff001fed48 = v3426;

    // 0x140a05c3b: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t490;
    *(uint8_t*)0x7fff001fed46 = t491;
    *(uint8_t*)0x7fff001fed45 = t492;
    *(uint8_t*)0x7fff001fed44 = t493;
    *(uint8_t*)0x7fff001fed43 = t494;
    *(uint8_t*)0x7fff001fed42 = t495;
    *(uint8_t*)0x7fff001fed41 = t496;
    *(uint64_t*)0x7fff001fed40 = v3439;

    // 0x140a05c4a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v3452;

    // 0x140a05c56: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t504;
    *(uint8_t*)0x7fff001fedce = t505;
    *(uint8_t*)0x7fff001fedcd = t506;
    *(uint8_t*)0x7fff001fedcc = t507;
    *(uint8_t*)0x7fff001fedcb = t508;
    *(uint8_t*)0x7fff001fedca = t509;
    *(uint8_t*)0x7fff001fedc9 = t510;
    *(uint64_t*)0x7fff001fedc8 = v3465;

    // 0x140a05c62: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v3478;

    // 0x140a05c71: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t511;
    *(uint8_t*)0x7fff001fed26 = t512;
    *(uint8_t*)0x7fff001fed25 = t513;
    *(uint8_t*)0x7fff001fed24 = t514;
    *(uint8_t*)0x7fff001fed23 = t515;
    *(uint8_t*)0x7fff001fed22 = t516;
    *(uint8_t*)0x7fff001fed21 = t517;
    *(uint64_t*)0x7fff001fed20 = v3491;

    // 0x140a05c82: mov qword ptr [rdi + rsi], r10
    *(uint64_t*)0x7fff001fed00 = v3327;

    // 0x140a05c9f: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x9dd1449d75562b55;

    // 0x140a05ca6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3543;

    // 0x140a05cb6: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x9dd1449d75562b56;

    // 0x140a05cbc: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3573;

    // 0x140a05cdf: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3625;

    // 0x140a05d39: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140a05d76: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3673;

    // 0x140a05dfe: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a05e32: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x140a05e5c: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4007;

    // 0x140a05e67: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4092;

    // 0x140a05f7a: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4406;

    // 0x140a05f86: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4423;

    // 0x140a05f95: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v4446;

    // 0x140a05fec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x50bfd50fdb5eb887;

    // 0x140a05ffd: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4562;

    // 0x140a0602d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4631;

    // 0x140a06109: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4880;

    // 0x140a06124: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x140a0613d: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4936;

    // 0x140a0618a: movups xmmword ptr [rbx + rcx], xmm0
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x140a061a5: cmp r12, rcx
    *(bytes<0>*)<sym> = t518;

    // 0x140a061b0: movzx ecx, r11b
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x140a061b4: and edx, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x140a061b9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t522;
    *(uint8_t*)0x7fff001fee0e = t523;
    *(uint8_t*)0x7fff001fee0d = t524;
    *(uint8_t*)0x7fff001fee0c = t525;
    *(uint8_t*)0x7fff001fee0b = t526;
    *(uint8_t*)0x7fff001fee0a = t527;
    *(uint8_t*)0x7fff001fee09 = t528;
    *(uint64_t*)0x7fff001fee08 = v5102;

    // 0x140a061e9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v5171;

    // 0x140a06237: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v5270;

    // 0x140a06253: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5313;

    // 0x140a0636c: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5637;

    // 0x140a063ad: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v5730;

    // 0x140a063f8: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v5679;

    // 0x140a06402: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t536;
    *(uint8_t*)0x7fff001fee26 = t537;
    *(uint8_t*)0x7fff001fee25 = t538;
    *(uint8_t*)0x7fff001fee24 = t539;
    *(uint8_t*)0x7fff001fee23 = t540;
    *(uint8_t*)0x7fff001fee22 = t541;
    *(uint8_t*)0x7fff001fee21 = t542;
    *(uint64_t*)0x7fff001fee20 = v5861;

    // 0x140a06446: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x140a06457: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffffff1;

    // 0x140a06473: cmp edx, 0x849d5c
    *(bytes<0>*)<sym> = 0x738c7;

    // 0x140a06483: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xf;

    // 0x140a0649f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6106;

    // 0x140a064f2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t543;
    *(uint8_t*)0x7fff001fedee = t544;
    *(uint8_t*)0x7fff001feded = t545;
    *(uint8_t*)0x7fff001fedec = t546;
    *(uint8_t*)0x7fff001fedeb = t547;
    *(uint8_t*)0x7fff001fedea = t548;
    *(uint8_t*)0x7fff001fede9 = t549;
    *(uint64_t*)0x7fff001fede8 = v6203;

    // 0x140a0651c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6242;

    // 0x140a06549: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6277;

    // 0x140a06568: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6316;

    // 0x140a06573: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6329;

    // 0x140a06588: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6352;

    // 0x140a065a3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6385;

    // 0x140a065e8: add qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t550;
    *(uint8_t*)0x7fff001fedee = t551;
    *(uint8_t*)0x7fff001feded = t552;
    *(uint8_t*)0x7fff001fedec = t553;
    *(uint8_t*)0x7fff001fedeb = t554;
    *(uint8_t*)0x7fff001fedea = t555;
    *(uint8_t*)0x7fff001fede9 = t556;
    *(uint64_t*)0x7fff001fede8 = t84;

    // 0x140a06617: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6566;

    // 0x140a06630: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t557;
    *(uint8_t*)0x7fff001fee46 = t558;
    *(uint8_t*)0x7fff001fee45 = t559;
    *(uint8_t*)0x7fff001fee44 = t560;
    *(uint8_t*)0x7fff001fee43 = t561;
    *(uint8_t*)0x7fff001fee42 = t562;
    *(uint8_t*)0x7fff001fee41 = t563;
    *(uint64_t*)0x7fff001fee40 = v6602;

    // 0x140a06634: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t564;
    *(uint8_t*)0x7fff001fee4e = t565;
    *(uint8_t*)0x7fff001fee4d = t566;
    *(uint8_t*)0x7fff001fee4c = t567;
    *(uint8_t*)0x7fff001fee4b = t568;
    *(uint8_t*)0x7fff001fee4a = t569;
    *(uint8_t*)0x7fff001fee49 = t570;
    *(uint64_t*)0x7fff001fee48 = v6592;

    // 0x140a0666f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2b = 0xb3;
    *(uint8_t*)0x7fff001fee2a = 0x6a;
    *(uint8_t*)0x7fff001fee29 = 0xb9;
    *(uint64_t*)0x7fff001fee28 = v6664;

    // 0x140a0668f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v6705;

    // 0x140a066c0: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t571;
    *(uint8_t*)0x7fff001fee76 = t572;
    *(uint8_t*)0x7fff001fee75 = t573;
    *(uint8_t*)0x7fff001fee74 = t574;
    *(uint8_t*)0x7fff001fee73 = t575;
    *(uint8_t*)0x7fff001fee72 = t576;
    *(uint8_t*)0x7fff001fee71 = t577;
    *(uint64_t*)0x7fff001fee70 = v6757;

    // 0x140a066f0: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t578;
    *(uint8_t*)0x7fff001fee96 = t579;
    *(uint8_t*)0x7fff001fee95 = t580;
    *(uint8_t*)0x7fff001fee94 = t581;
    *(uint8_t*)0x7fff001fee93 = t582;
    *(uint8_t*)0x7fff001fee92 = t583;
    *(uint8_t*)0x7fff001fee91 = t584;
    *(uint64_t*)0x7fff001fee90 = v6810;

    // 0x140a06736: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t585;
    *(uint8_t*)0x7fff001fef2e = t586;
    *(uint8_t*)0x7fff001fef2d = t587;
    *(uint8_t*)0x7fff001fef2c = t588;
    *(uint8_t*)0x7fff001fef2b = t589;
    *(uint8_t*)0x7fff001fef2a = t590;
    *(uint8_t*)0x7fff001fef29 = t591;
    *(uint64_t*)0x7fff001fef28 = v6890;

    // 0x140a0677e: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6997;

    // 0x140a06790: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t592;
    *(uint8_t*)0x7fff001fef3e = t593;
    *(uint8_t*)0x7fff001fef3d = t594;
    *(uint8_t*)0x7fff001fef3c = t595;
    *(uint8_t*)0x7fff001fef3b = t596;
    *(uint8_t*)0x7fff001fef3a = t597;
    *(uint8_t*)0x7fff001fef39 = t598;
    *(uint64_t*)0x7fff001fef38 = v7026;

    // 0x140a0679c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t599;
    *(uint8_t*)0x7fff001fef46 = t600;
    *(uint8_t*)0x7fff001fef45 = t601;
    *(uint8_t*)0x7fff001fef44 = t602;
    *(uint8_t*)0x7fff001fef43 = t603;
    *(uint8_t*)0x7fff001fef42 = t604;
    *(uint8_t*)0x7fff001fef41 = t605;
    *(uint64_t*)0x7fff001fef40 = v7045;

    // 0x140a067c0: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7070;

    // 0x140a06813: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t606;
    *(uint8_t*)0x7fff001fefb6 = t607;
    *(uint8_t*)0x7fff001fefb5 = t608;
    *(uint8_t*)0x7fff001fefb4 = t609;
    *(uint8_t*)0x7fff001fefb3 = t610;
    *(uint8_t*)0x7fff001fefb2 = t611;
    *(uint8_t*)0x7fff001fefb1 = t612;
    *(uint64_t*)0x7fff001fefb0 = v7153;

    // 0x140a068d3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint8_t*)0x7fff001fefdc = t616;
    *(uint8_t*)0x7fff001fefdb = t617;
    *(uint8_t*)0x7fff001fefda = t618;
    *(uint8_t*)0x7fff001fefd9 = t619;
    *(uint64_t*)0x7fff001fefd8 = v7380;

    // 0x140a0691f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7451;

    // 0x1405c12fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t620;
    *(uint8_t*)0x7fff001fee36 = t621;
    *(uint8_t*)0x7fff001fee35 = t622;
    *(uint8_t*)0x7fff001fee34 = t623;
    *(uint8_t*)0x7fff001fee33 = t624;
    *(uint8_t*)0x7fff001fee32 = t625;
    *(uint8_t*)0x7fff001fee31 = t626;
    *(uint64_t*)0x7fff001fee30 = v7627;

    // 0x1405c1315: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t627;
    *(uint8_t*)0x7fff001fedd6 = t628;
    *(uint8_t*)0x7fff001fedd5 = t629;
    *(uint8_t*)0x7fff001fedd4 = t630;
    *(uint8_t*)0x7fff001fedd3 = t631;
    *(uint8_t*)0x7fff001fedd2 = t632;
    *(uint8_t*)0x7fff001fedd1 = t633;
    *(uint64_t*)0x7fff001fedd0 = v7656;

    // 0x1405c132e: shr r10d, 0x1f
    *(bytes<0>*)<sym> = t634;

    // 0x1405c133f: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7692;

    // 0x1405c1365: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb3ad3b3f3d55f0c3;

    // 0x1405c137b: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xb3ad3b3f3d55f0c4;

    // 0x1405c1385: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7758;

    // 0x1405c1395: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe0933c73322918a0;

    // 0x1405c139c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7790;

    // 0x1405c13aa: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xe0933c733229189f;

    // 0x1405c13dd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t635;
    *(uint8_t*)0x7fff001fed66 = t636;
    *(uint8_t*)0x7fff001fed65 = t637;
    *(uint8_t*)0x7fff001fed64 = t638;
    *(uint8_t*)0x7fff001fed63 = t639;
    *(uint8_t*)0x7fff001fed62 = t640;
    *(uint8_t*)0x7fff001fed61 = t641;
    *(uint64_t*)0x7fff001fed60 = v7882;

    // 0x1405c13e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t642;
    *(uint8_t*)0x7fff001fedb6 = t643;
    *(uint8_t*)0x7fff001fedb5 = t644;
    *(uint8_t*)0x7fff001fedb4 = t645;
    *(uint8_t*)0x7fff001fedb3 = t646;
    *(uint8_t*)0x7fff001fedb2 = t647;
    *(uint8_t*)0x7fff001fedb1 = t648;
    *(uint64_t*)0x7fff001fedb0 = v7895;

    // 0x1405c13f2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t649;
    *(uint8_t*)0x7fff001fed7e = t650;
    *(uint8_t*)0x7fff001fed7d = t651;
    *(uint8_t*)0x7fff001fed7c = t652;
    *(uint8_t*)0x7fff001fed7b = t653;
    *(uint8_t*)0x7fff001fed7a = t654;
    *(uint8_t*)0x7fff001fed79 = t655;
    *(uint64_t*)0x7fff001fed78 = v7908;

    // 0x1405c13fe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t656;
    *(uint8_t*)0x7fff001fee0e = t657;
    *(uint8_t*)0x7fff001fee0d = t658;
    *(uint8_t*)0x7fff001fee0c = t659;
    *(uint8_t*)0x7fff001fee0b = t660;
    *(uint8_t*)0x7fff001fee0a = t661;
    *(uint8_t*)0x7fff001fee09 = t662;
    *(uint64_t*)0x7fff001fee08 = v7921;

    // 0x1405c140a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v7934;

    // 0x1405c1419: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t663;
    *(uint8_t*)0x7fff001fee06 = t664;
    *(uint8_t*)0x7fff001fee05 = t665;
    *(uint8_t*)0x7fff001fee04 = t666;
    *(uint8_t*)0x7fff001fee03 = t667;
    *(uint8_t*)0x7fff001fee02 = t668;
    *(uint8_t*)0x7fff001fee01 = t669;
    *(uint64_t*)0x7fff001fee00 = v7947;

    // 0x1405c1425: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7960;

    // 0x1405c1434: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t670;
    *(uint8_t*)0x7fff001fed8e = t671;
    *(uint8_t*)0x7fff001fed8d = t672;
    *(uint8_t*)0x7fff001fed8c = t673;
    *(uint8_t*)0x7fff001fed8b = t674;
    *(uint8_t*)0x7fff001fed8a = t675;
    *(uint8_t*)0x7fff001fed89 = t676;
    *(uint64_t*)0x7fff001fed88 = v7973;

    // 0x1405c1443: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7986;

    // 0x1405c1452: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t677;
    *(uint8_t*)0x7fff001feda6 = t678;
    *(uint8_t*)0x7fff001feda5 = t679;
    *(uint8_t*)0x7fff001feda4 = t680;
    *(uint8_t*)0x7fff001feda3 = t681;
    *(uint8_t*)0x7fff001feda2 = t682;
    *(uint8_t*)0x7fff001feda1 = t683;
    *(uint64_t*)0x7fff001feda0 = v7999;

    // 0x1405c1461: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t684;
    *(uint8_t*)0x7fff001fedf6 = t685;
    *(uint8_t*)0x7fff001fedf5 = t686;
    *(uint8_t*)0x7fff001fedf4 = t687;
    *(uint8_t*)0x7fff001fedf3 = t688;
    *(uint8_t*)0x7fff001fedf2 = t689;
    *(uint8_t*)0x7fff001fedf1 = t690;
    *(uint64_t*)0x7fff001fedf0 = v8012;

    // 0x1405c146d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t691;
    *(uint8_t*)0x7fff001fed0e = t692;
    *(uint8_t*)0x7fff001fed0d = t693;
    *(uint8_t*)0x7fff001fed0c = t694;
    *(uint8_t*)0x7fff001fed0b = t695;
    *(uint8_t*)0x7fff001fed0a = t696;
    *(uint8_t*)0x7fff001fed09 = t697;
    *(uint64_t*)0x7fff001fed08 = v8025;

    // 0x1405c147c: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t698;
    *(uint8_t*)0x7fff001fed86 = t699;
    *(uint8_t*)0x7fff001fed85 = t700;
    *(uint8_t*)0x7fff001fed84 = t701;
    *(uint8_t*)0x7fff001fed83 = t702;
    *(uint8_t*)0x7fff001fed82 = t703;
    *(uint8_t*)0x7fff001fed81 = t704;
    *(uint64_t*)0x7fff001fed80 = v8038;

    // 0x1405c14d8: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v6600;

    // 0x1405c1594: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405c15a1: or ecx, r10d
    *(bytes<0>*)<sym> = t705;

    // 0x1405c15d3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x25f15199131a59a7;

    // 0x1405c15e6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x25f15199131a59a8;

    // 0x1405c1686: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8615;

    // 0x1405c169a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8644;

    // 0x1405c16d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8458;

    // 0x1405c16f7: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t706;
    *(uint8_t*)0x7fff001fee16 = t707;
    *(uint8_t*)0x7fff001fee15 = t708;
    *(uint8_t*)0x7fff001fee14 = t709;
    *(uint8_t*)0x7fff001fee13 = t710;
    *(uint8_t*)0x7fff001fee12 = t711;
    *(uint8_t*)0x7fff001fee11 = t712;
    *(uint64_t*)0x7fff001fee10 = v8568;

    // 0x1405c171c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8812;

    // 0x1405c17a8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v8990;

    // 0x1405c17fd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x5d;
    *(uint8_t*)0x7fff001fed5e = 0xcd;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0xa7;
    *(uint8_t*)0x7fff001fed5b = 0xb7;
    *(uint8_t*)0x7fff001fed5a = 0xd1;
    *(uint8_t*)0x7fff001fed59 = 0x61;
    *(uint64_t*)0x7fff001fed58 = v7669;

    // 0x1405c1865: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint64_t*)0x7fff001fed28 = v9191;

    // 0x1405c1937: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9433;

    // 0x1405c1983: cmp r15, rcx
    *(bytes<0>*)<sym> = t713;

    // 0x1405c1989: and edx, r9d
    *(bytes<0>*)<sym> = t714;

    // 0x1405c1a84: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9818;

    // 0x1405c1aaa: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9859;

    // 0x1405c1ab6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9874;

    // 0x1405c1ad3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9895;

    // 0x1405c1b06: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xdf;
    *(uint8_t*)0x7fff001fed26 = 0xd1;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0xf1;
    *(uint8_t*)0x7fff001fed23 = 0x31;
    *(uint8_t*)0x7fff001fed22 = 0x16;
    *(uint8_t*)0x7fff001fed21 = 0x6b;
    *(uint64_t*)0x7fff001fed20 = v9966;

    // 0x1405c1b8e: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9889;

    // 0x1405c1bbd: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x78;
    *(uint8_t*)0x7fff001fedbe = 0x62;
    *(uint8_t*)0x7fff001fedbd = 0x9e;
    *(uint8_t*)0x7fff001fedbc = 0x67;
    *(uint64_t*)0x7fff001fedb8 = v10176;

    // 0x1405c1bdb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x4;
    *(uint8_t*)0x7fff001fedc6 = 0x76;
    *(uint8_t*)0x7fff001fedc5 = 0xd5;
    *(uint8_t*)0x7fff001fedc4 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v10216;

    // 0x1405c1c1b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v10296;

    // 0x1405c1c40: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10348;

    // 0x1405c1c4a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10370;

    // 0x1405c1d48: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10645;

    // 0x1405c1d95: cmp r12, rax
    *(bytes<0>*)<sym> = t715;

    // 0x1405c1dcd: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = t716;
    *(uint8_t*)0x7fff001fed46 = t717;
    *(uint8_t*)0x7fff001fed45 = t718;
    *(uint8_t*)0x7fff001fed44 = t719;
    *(uint8_t*)0x7fff001fed43 = t720;
    *(uint8_t*)0x7fff001fed42 = t721;
    *(uint8_t*)0x7fff001fed41 = t722;
    *(uint64_t*)0x7fff001fed40 = v10813;

    // 0x1405c1e14: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t723;
    *(uint8_t*)0x7fff001fed4e = t724;
    *(uint8_t*)0x7fff001fed4d = t725;
    *(uint8_t*)0x7fff001fed4c = t726;
    *(uint8_t*)0x7fff001fed4b = t727;
    *(uint8_t*)0x7fff001fed4a = t728;
    *(uint8_t*)0x7fff001fed49 = t729;
    *(uint64_t*)0x7fff001fed48 = v10921;

    // 0x1405c1ea9: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10795;

    // 0x1405c1eb4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11177;

    // 0x1405c1ef6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11260;

    // 0x1405c1efe: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11285;

    // 0x1405c1f0f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t730;
    *(uint8_t*)0x7fff001fed7e = t731;
    *(uint8_t*)0x7fff001fed7d = t732;
    *(uint8_t*)0x7fff001fed7c = t733;
    *(uint8_t*)0x7fff001fed7b = t734;
    *(uint8_t*)0x7fff001fed7a = t735;
    *(uint8_t*)0x7fff001fed79 = t736;
    *(uint64_t*)0x7fff001fed78 = v11309;

    // 0x1405c1f51: or ebx, r8d
    *(bytes<0>*)<sym> = t737;

    // 0x1405c1f54: cmp rdi, rsi
    *(bytes<0>*)<sym> = t738;

    // 0x1405c1f57: adc r9d, r8d
    *(bytes<0>*)<sym> = t739;

    // 0x1405c1f5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t740;

    // 0x1405c1f60: sbb r9d, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x1405c1f9f: or ebx, edi
    *(bytes<0>*)<sym> = t742;

    // 0x1405c1fa1: cmp rcx, rsi
    *(bytes<0>*)<sym> = v11489;

    // 0x1405c1fa4: adc r8d, edi
    *(bytes<0>*)<sym> = t743;

    // 0x1405c1faa: cmp rcx, r14
    *(bytes<0>*)<sym> = t744;

    // 0x1405c1fad: sbb r8d, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x1405c1fc4: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t746;
    *(uint8_t*)0x7fff001fedce = t747;
    *(uint8_t*)0x7fff001fedcd = t748;
    *(uint8_t*)0x7fff001fedcc = t749;
    *(uint8_t*)0x7fff001fedcb = t750;
    *(uint8_t*)0x7fff001fedca = t751;
    *(uint8_t*)0x7fff001fedc9 = t752;
    *(uint64_t*)0x7fff001fedc8 = v11592;

    // 0x1405c1fdc: or edx, r12d
    *(bytes<0>*)<sym> = t753;

    // 0x1405c1fdf: lea ecx, [r15 + r12]
    *(bytes<0>*)<sym> = t753;

    // 0x1405c1fed: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t754;
    *(uint8_t*)0x7fff001fee06 = t755;
    *(uint8_t*)0x7fff001fee05 = t756;
    *(uint8_t*)0x7fff001fee04 = t757;
    *(uint8_t*)0x7fff001fee03 = t758;
    *(uint8_t*)0x7fff001fee02 = t759;
    *(uint8_t*)0x7fff001fee01 = t760;
    *(uint64_t*)0x7fff001fee00 = v11646;

    // 0x1405c1ff6: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11665;

    // 0x1405c2007: and eax, edx
    *(bytes<0>*)<sym> = t761;

    // 0x1405c2024: lea r8d, [r12 + rdx]
    *(bytes<0>*)<sym> = t762;

    // 0x1405c2028: or r12d, edx
    *(bytes<0>*)<sym> = t762;

    // 0x1405c202d: cmp edi, eax
    *(bytes<0>*)<sym> = t763;

    // 0x1405c2035: cmp ecx, eax
    *(bytes<0>*)<sym> = t763;

    // 0x1405c203b: add r8d, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x1405c203e: mov edi, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x1405c2043: sub r8d, r12d
    *(bytes<0>*)<sym> = t766;

    // 0x1405c2046: sub r8d, r15d
    *(bytes<0>*)<sym> = t767;

    // 0x1405c2058: and esi, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1405c205a: and ebx, eax
    *(bytes<0>*)<sym> = t769;

    // 0x1405c2069: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t770;
    *(uint8_t*)0x7fff001feda6 = t771;
    *(uint8_t*)0x7fff001feda5 = t772;
    *(uint8_t*)0x7fff001feda4 = t773;
    *(uint8_t*)0x7fff001feda3 = t774;
    *(uint8_t*)0x7fff001feda2 = t775;
    *(uint8_t*)0x7fff001feda1 = t776;
    *(uint64_t*)0x7fff001feda0 = v11850;

    // 0x1405c207d: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1405c2080: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t777;

    // 0x1405c2084: or r8d, r9d
    *(bytes<0>*)<sym> = t777;

    // 0x1405c208a: cmp r10d, esi
    *(bytes<0>*)<sym> = t778;

    // 0x1405c2094: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = v11789;

    // 0x1405c2097: add edx, edi
    *(bytes<0>*)<sym> = t779;

    // 0x1405c209b: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t780;

    // 0x1405c20a5: mov edx, edi
    *(bytes<0>*)<sym> = t781;

    // 0x1405c20a7: and edx, r10d
    *(bytes<0>*)<sym> = t782;

    // 0x1405c20aa: or edx, r11d
    *(bytes<0>*)<sym> = t783;

    // 0x1405c20b0: cmp ebx, esi
    *(bytes<0>*)<sym> = t784;

    // 0x1405c20b6: mov dword ptr [rbp - 0x78], r15d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t785;

    // 0x1405c20ba: add r12d, r15d
    *(bytes<0>*)<sym> = t786;

    // 0x1405c20bd: neg r12d
    *(bytes<0>*)<sym> = t787;

    // 0x1405c20c2: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t788;

    // 0x1405c20cc: mov r12d, ebx
    *(bytes<0>*)<sym> = t789;

    // 0x1405c20cf: and r12d, r15d
    *(bytes<0>*)<sym> = t790;

    // 0x1405c20d2: or r12d, r10d
    *(bytes<0>*)<sym> = t791;

    // 0x1405c20d5: add eax, edx
    *(bytes<0>*)<sym> = t792;

    // 0x1405c20da: sub eax, r8d
    *(bytes<0>*)<sym> = t793;

    // 0x1405c20dd: sub eax, r12d
    *(bytes<0>*)<sym> = t794;

    // 0x1405c20fe: mov eax, r14d
    *(bytes<0>*)<sym> = t795;

    // 0x1405c210f: and r9d, eax
    *(bytes<0>*)<sym> = t796;

    // 0x1405c2112: and esi, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1405c2114: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = t798;

    // 0x1405c2131: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12175;

    // 0x1405c213c: add edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t799;

    // 0x1405c2142: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t800;

    // 0x1405c2154: cmp esi, r9d
    *(bytes<0>*)<sym> = t801;

    // 0x1405c2160: add r12d, r8d
    *(bytes<0>*)<sym> = t802;

    // 0x1405c2163: neg r12d
    *(bytes<0>*)<sym> = t803;

    // 0x1405c2166: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t804;

    // 0x1405c2177: movzx eax, bl
    *(bytes<0>*)<sym> = t805;
    *(bytes<0>*)<sym> = t806;

    // 0x1405c21bb: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t807;
    *(uint8_t*)0x7fff001fee06 = t808;
    *(uint8_t*)0x7fff001fee05 = t809;
    *(uint8_t*)0x7fff001fee04 = t810;
    *(uint8_t*)0x7fff001fee03 = t811;
    *(uint8_t*)0x7fff001fee02 = t812;
    *(uint8_t*)0x7fff001fee01 = t813;
    *(uint64_t*)0x7fff001fee00 = v12397;

    // 0x1405c21e4: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t814;
    *(uint8_t*)0x7fff001fed8e = t815;
    *(uint8_t*)0x7fff001fed8d = t816;
    *(uint8_t*)0x7fff001fed8c = t817;
    *(uint8_t*)0x7fff001fed8b = t818;
    *(uint8_t*)0x7fff001fed8a = t819;
    *(uint8_t*)0x7fff001fed89 = t820;
    *(uint64_t*)0x7fff001fed88 = v12439;

    // 0x1405c2218: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12504;

    // 0x1405c2244: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12552;

    // 0x1405c2263: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12591;

    // 0x1405c226e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t821;
    *(uint8_t*)0x7fff001fed86 = t822;
    *(uint8_t*)0x7fff001fed85 = t823;
    *(uint8_t*)0x7fff001fed84 = t824;
    *(uint8_t*)0x7fff001fed83 = t825;
    *(uint8_t*)0x7fff001fed82 = t826;
    *(uint8_t*)0x7fff001fed81 = t827;
    *(uint64_t*)0x7fff001fed80 = v12608;

    // 0x1405c2283: lea r13d, [r10 + rdx]
    *(bytes<0>*)<sym> = t828;

    // 0x1405c2287: and r13d, edi
    *(bytes<0>*)<sym> = t829;

    // 0x1405c229d: cmp r9d, r13d
    *(bytes<0>*)<sym> = t830;

    // 0x1405c22a3: add r14d, ebx
    *(bytes<0>*)<sym> = t831;

    // 0x1405c22b3: and r12d, edi
    *(bytes<0>*)<sym> = t832;

    // 0x1405c22ce: cmp r10d, r12d
    *(bytes<0>*)<sym> = t833;

    // 0x1405c22d8: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t832;

    // 0x1405c22e3: mov r14d, r10d
    *(bytes<0>*)<sym> = t834;

    // 0x1405c22e6: and r14d, ebx
    *(bytes<0>*)<sym> = t835;

    // 0x1405c22e9: or r14d, r9d
    *(bytes<0>*)<sym> = t836;

    // 0x1405c22ec: add r14d, ecx
    *(bytes<0>*)<sym> = t837;

    // 0x1405c22ff: and edi, r15d
    *(bytes<0>*)<sym> = t838;

    // 0x1405c2315: xor edx, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x1405c2317: cmp r11d, edi
    *(bytes<0>*)<sym> = t840;

    // 0x1405c2328: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t841;
    *(uint8_t*)0x7fff001fee46 = t842;
    *(uint8_t*)0x7fff001fee45 = t843;
    *(uint8_t*)0x7fff001fee44 = t844;
    *(uint8_t*)0x7fff001fee43 = t845;
    *(uint8_t*)0x7fff001fee42 = t846;
    *(uint8_t*)0x7fff001fee41 = t847;
    *(uint64_t*)0x7fff001fee40 = v12895;

    // 0x1405c2330: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12908;

    // 0x1405c233c: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t848;
    *(uint8_t*)0x7fff001fee76 = t849;
    *(uint8_t*)0x7fff001fee75 = t850;
    *(uint8_t*)0x7fff001fee74 = t851;
    *(uint8_t*)0x7fff001fee73 = t852;
    *(uint8_t*)0x7fff001fee72 = t853;
    *(uint8_t*)0x7fff001fee71 = t854;
    *(uint64_t*)0x7fff001fee70 = v12921;

    // 0x1405c2345: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t855;
    *(uint8_t*)0x7fff001fef2e = t856;
    *(uint8_t*)0x7fff001fef2d = t857;
    *(uint8_t*)0x7fff001fef2c = t858;
    *(uint8_t*)0x7fff001fef2b = t859;
    *(uint8_t*)0x7fff001fef2a = t860;
    *(uint8_t*)0x7fff001fef29 = t861;
    *(uint64_t*)0x7fff001fef28 = v12934;

    // 0x1405c234d: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12534;

    // 0x1405c235c: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t862;
    *(uint8_t*)0x7fff001fef3e = t863;
    *(uint8_t*)0x7fff001fef3d = t864;
    *(uint8_t*)0x7fff001fef3c = t865;
    *(uint8_t*)0x7fff001fef3b = t866;
    *(uint8_t*)0x7fff001fef3a = t867;
    *(uint8_t*)0x7fff001fef39 = t868;
    *(uint64_t*)0x7fff001fef38 = v12958;

    // 0x1405c236d: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t869;

    // 0x1405c2386: movzx ecx, bl
    *(bytes<0>*)<sym> = t870;
    *(bytes<0>*)<sym> = t871;

    // 0x1405c23be: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t872;
    *(uint8_t*)0x7fff001fef46 = t873;
    *(uint8_t*)0x7fff001fef45 = t874;
    *(uint8_t*)0x7fff001fef44 = t875;
    *(uint8_t*)0x7fff001fef43 = t876;
    *(uint8_t*)0x7fff001fef42 = t877;
    *(uint8_t*)0x7fff001fef41 = t878;
    *(uint64_t*)0x7fff001fef40 = v13103;

    // 0x1405c23e3: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13134;

    // 0x1405c2407: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13169;

    // 0x1405c2466: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t879;
    *(uint8_t*)0x7fff001fefde = t880;
    *(uint8_t*)0x7fff001fefdd = t881;
    *(uint8_t*)0x7fff001fefdc = t882;
    *(uint8_t*)0x7fff001fefdb = t883;
    *(uint8_t*)0x7fff001fefda = t884;
    *(uint8_t*)0x7fff001fefd9 = t885;
    *(uint64_t*)0x7fff001fefd8 = v13266;

    // 0x1403c1920: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403c1925;

    // 0x1403c192d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403c1931;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t886;
    *(uint8_t*)0x7fff001feff6 = t887;
    *(uint8_t*)0x7fff001feff5 = t888;
    *(uint8_t*)0x7fff001feff4 = t889;
    *(uint8_t*)0x7fff001feff3 = t890;
    *(uint8_t*)0x7fff001feff2 = t891;
    *(uint8_t*)0x7fff001feff1 = t892;
    *(uint64_t*)0x7fff001feff0 = v13505;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t893;
    *(uint8_t*)0x7fff001fefee = t894;
    *(uint8_t*)0x7fff001fefed = t895;
    *(uint8_t*)0x7fff001fefec = t896;
    *(uint8_t*)0x7fff001fefeb = t897;
    *(uint8_t*)0x7fff001fefea = t898;
    *(uint8_t*)0x7fff001fefe9 = t899;
    *(uint64_t*)0x7fff001fefe8 = v13513;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t900;
    *(uint8_t*)0x7fff001fefe6 = t901;
    *(uint8_t*)0x7fff001fefe5 = t902;
    *(uint8_t*)0x7fff001fefe4 = t903;
    *(uint8_t*)0x7fff001fefe3 = t904;
    *(uint8_t*)0x7fff001fefe2 = t905;
    *(uint8_t*)0x7fff001fefe1 = t906;
    *(uint64_t*)0x7fff001fefe0 = v13545;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t907;
    *(uint8_t*)0x7fff001fefde = t908;
    *(uint8_t*)0x7fff001fefdd = t909;
    *(uint8_t*)0x7fff001fefdc = t910;
    *(uint8_t*)0x7fff001fefdb = t911;
    *(uint8_t*)0x7fff001fefda = t912;
    *(uint8_t*)0x7fff001fefd9 = t913;
    *(uint64_t*)0x7fff001fefd8 = v13543;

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
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;
```
