# Devirtualized pseudocode — chain driver_14048290e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048290e` |
| seed | `0xdf475ca0fb5364c6` |
| insns_emulated | `4000` |
| expected_insns | `1496` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14038d0e0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3598 |
| raw mem_writes | 3991 |
| stmts after lifting | 7589 |
| constant-only writes before fold | 4776 |
| constant-only writes after fold  | 4776 |
| byte-stores coalesced | 441 |
| stmts killed by DCE | 3972 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x30d863cd83859f9e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee30
   rip = 0x14038d0e8
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2833)
    t2 = (v2932 - v2839)
    t3 = (v2948 + v2940)
    t4 = (v2839 + v2833)
    t5 = (v3110 + v3264)
    t6 = (v4797 - v4735)
    t7 = (v4809 - v2991)
    t8 = (v4819 + v4799)
    t9 = (0x8 + v2991)
   t10 = (v2991 >> 0x22)
   t11 = (v4858 & v4867)
   t12 = zext<?>(v4884)
   t13 = (v4885 << 0x22)
   t14 = (v4900 | v4869)
   t15 = (v5018 - v4907)
   t16 = (v4907 - v4735)
   t17 = (v5719 + v5030)
   t18 = (v6782 ^ v6778)
   t19 = (v6784 * v6778)
   t20 = (v6795 >> 0x3c)
   t21 = (v6804 >> 0x20)
   t22 = (v6806 >> (zext<64>(extract<7:0>(v6797)) & 0x3f))
   t23 = (v6813 ^ v6791)
   t24 = (v6830 * v6778)
   t25 = (v6843 ^ v6841)
   t26 = (v6847 * v6841)
   t27 = (v6858 >> 0x3c)
   t28 = (v6867 >> 0x20)
   t29 = (v6869 >> (zext<64>(extract<7:0>(v6860)) & 0x3f))
   t30 = (v6876 ^ v6854)
   t31 = (v6883 * v6841)
   t32 = (v6837 ^ v6890)
   t33 = concat(extract<63:8>(v6780), ((v6933 == 1) ? 0x1 : 0x0))
   t34 = (v6945 ^ v6941)
   t35 = (v6947 * v6941)
   t36 = (v6958 >> 0x3c)
   t37 = (v6967 >> 0x20)
   t38 = (v6969 >> (zext<64>(extract<7:0>(v6960)) & 0x3f))
   t39 = (v6976 ^ v6954)
   t40 = (v6983 * v6941)
   t41 = (v6990 ^ v6890)
   t42 = concat(0x1ae6952594e8e5, ((v7009 == 1) ? 0x1 : 0x0))
   t43 = (v7019 ^ v7017)
   t44 = (v7021 * v7017)
   t45 = (v7032 >> 0x3c)
   t46 = (v7041 >> 0x20)
   t47 = (v7043 >> (zext<64>(extract<7:0>(v7034)) & 0x3f))
   t48 = (v7050 ^ v7028)
   t49 = (v7089 * v7017)
   t50 = (v7096 ^ v6890)
   t51 = zext<?>(v7107)
   t52 = concat(extract<63:8>(v7108), (((v7009 == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)))
   t53 = concat(0x6932ef07f1ec2e, ((v7125 == 1) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v7108), ((((v7009 == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)) & ((v7125 == 1) ? 0x1 : 0x0)))
   t55 = zext<?>(v7183)
   t56 = zext<?>(v7186)
   t57 = (v7352 * v7354)
   t58 = (v7356 - v7360)
   t59 = (v7378 + v7354)
   t60 = (v7469 * v7354)
   t61 = (v7471 + v7378)
   t62 = (v7710 - v7702)
   t63 = (v7712 + v7731)
   t64 = -(v8939)
   t65 = (v9041 - v9037)
   t66 = (v9043 - v9037)
   t67 = (v8945 - v9021)
   t68 = (v9188 - v9174)
   t69 = concat(0xb7e75c77e0fffb, ((v6933 == 1) ? 0x1 : 0x0))
   t70 = concat(0xb7e75c77e0fffb, (((v6933 == 1) ? 0x1 : 0x0) & ((v7125 == 1) ? 0x1 : 0x0)))
   t71 = concat(0xb7e75c77e0fffb, ((((v6933 == 1) ? 0x1 : 0x0) & ((v7125 == 1) ? 0x1 : 0x0)) & ((v7009 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, (0x1 | ((((v6933 == 1) ? 0x1 : 0x0) & ((v7125 == 1) ? 0x1 : 0x0)) & ((v7009 == 1) ? 0x1 : 0x0))))
   t73 = zext<?>(v9463)
   t74 = (v9606 - v9608)
   t75 = (v9810 - v9608)
   t76 = (v9812 - v9804)
   t77 = (v9808 + v9834)
   t78 = -(v9834)
   t79 = (v13326 ^ v13322)
   t80 = (v13328 * v13322)
   t81 = (v13339 >> 0x3c)
   t82 = (v13348 >> 0x20)
   t83 = (v13350 >> (zext<64>(extract<7:0>(v13341)) & 0x3f))
   t84 = (v13357 ^ v13335)
   t85 = (v13374 * v13322)
   t86 = (v13387 ^ v13385)
   t87 = (v13389 * v13385)
   t88 = (v13400 >> 0x3c)
   t89 = (v13409 >> 0x20)
   t90 = (v13411 >> (zext<64>(extract<7:0>(v13402)) & 0x3f))
   t91 = (v13418 ^ v13396)
   t92 = (v13425 * v13385)
   t93 = (v13381 ^ v13432)
   t94 = (v13445 ^ v13443)
   t95 = (v13447 * v13443)
   t96 = (v13458 >> 0x3c)
   t97 = (v13467 >> 0x20)
   t98 = (v13469 >> (zext<64>(extract<7:0>(v13460)) & 0x3f))
   t99 = (v13483 ^ v13436)
  t100 = (v13476 ^ v13454)
  t101 = (v13492 * v13443)
  t102 = (v13499 ^ v13432)
  t103 = (v13510 ^ v13503)
  t104 = (v13512 | v13485)
  t105 = (v13528 ^ v13526)
  t106 = (v13530 * v13526)
  t107 = (v13541 >> 0x3c)
  t108 = (v13550 >> 0x20)
  t109 = (v13552 >> (zext<64>(extract<7:0>(v13543)) & 0x3f))
  t110 = (v13559 ^ v13537)
  t111 = (v13566 * v13526)
  t112 = (v13573 ^ v13432)
  t113 = (v13584 ^ v13577)
  t114 = (v13586 | v13519)
  t115 = concat(0x0, ((v13662 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v13662 == 0) ? 0x1 : 0x0))
  t117 = (v13681 ^ v13679)
  t118 = (v13683 * v13679)
  t119 = (v13694 >> 0x3c)
  t120 = (v13703 >> 0x20)
  t121 = (v13705 >> (zext<64>(extract<7:0>(v13696)) & 0x3f))
  t122 = (v13712 ^ v13690)
  t123 = (v13752 * v13679)
  t124 = (v13759 ^ v13432)
  t125 = (v13794 + v13786)
  t126 = (v13843 ^ v13845)
  t127 = (v13847 * v13845)
  t128 = (v13858 >> 0x3c)
  t129 = (v13867 >> 0x20)
  t130 = (v13869 >> (zext<64>(extract<7:0>(v13860)) & 0x3f))
  t131 = (v13876 ^ v13854)
  t132 = (v13892 ^ v13890)
  t133 = (v13894 * v13890)
  t134 = (v13905 >> 0x3c)
  t135 = (v13914 >> 0x20)
  t136 = (v13916 >> (zext<64>(extract<7:0>(v13907)) & 0x3f))
  t137 = (v13883 * v13845)
  t138 = (v13923 ^ v13901)
  t139 = (v13934 * v13890)
  t140 = (v13930 ^ v13941)
  t141 = (v13954 ^ v13952)
  t142 = (v13956 * v13952)
  t143 = (v13967 >> 0x3c)
  t144 = (v13976 >> 0x20)
  t145 = (v13978 >> (zext<64>(extract<7:0>(v13969)) & 0x3f))
  t146 = (v13992 ^ v13945)
  t147 = (v13985 ^ v13963)
  t148 = (v14001 * v13952)
  t149 = (v14008 ^ v13941)
  t150 = (v14019 ^ v14012)
  t151 = (v14021 | v13994)
  t152 = (v14037 ^ v14035)
  t153 = (v14039 * v14035)
  t154 = (v14050 >> 0x3c)
  t155 = (v14059 >> 0x20)
  t156 = (v14061 >> (zext<64>(extract<7:0>(v14052)) & 0x3f))
  t157 = (v14068 ^ v14046)
  t158 = (v14075 * v14035)
  t159 = (v14082 ^ v13941)
  t160 = (v14093 ^ v14086)
  t161 = (v14095 | v14028)
  t162 = concat(0x0, ((v14131 == 1) ? 0x1 : 0x0))
  t163 = (v13841 ^ v14146)
  t164 = (v14148 * v14146)
  t165 = (v14159 >> 0x3c)
  t166 = (v14168 >> 0x20)
  t167 = (v14170 >> (zext<64>(extract<7:0>(v14161)) & 0x3f))
  t168 = (v14177 ^ v14155)
  t169 = (v14184 * v14146)
  t170 = (v14191 ^ v13941)
  t171 = (v14242 + v14234)
  t172 = zext<?>(v14294)
  t173 = zext<?>(v14604)
  t174 = zext<?>(v14612)
  t175 = zext<?>(v14658)
  t176 = (v14686 * v14679)
  t177 = (v14692 + v14688)
  t178 = (v14694 * v11274)
  t179 = (v14782 * v11450)
  t180 = (v15151 * v14679)
  t181 = (v15157 + v15153)
  t182 = (v15159 * v11515)
  t183 = zext<?>(v15382)
  t184 = (v15406 * v15399)
  t185 = (v15414 * v15412)
  t186 = extract<127:64>((zext<?>(v15414) * 0xb71df22ca5255bf0))
  t187 = (v15417 + v15408)
  t188 = (v15421 + v15431)
  t189 = ((v15441 + v15423) + zext<?>(v15435))
  t190 = zext<?>(v15656)
  t191 = (v15666 * v15490)
  t192 = (v15696 * v15399)
  t193 = (v15704 * v15702)
  t194 = extract<127:64>((zext<?>(v15704) * 0x42116b2d4c6f17e0))
  t195 = (v15707 + v15698)
  t196 = (v15711 + v15721)
  t197 = ((v15731 + v15713) + zext<?>(v15725))
  t198 = (v16158 & v16156)
  t199 = (0x18 + v16096)
  t200 = (v16178 & v16156)
  t201 = (v16198 >> 0x29)
  t202 = zext<?>(v16226)
  t203 = (v16227 << 0x29)
  t204 = (v16235 | v16191)
  t205 = (v16269 - v16242)
  t206 = (v16285 - v16242)
  t207 = (v18140 - v17338)
  t208 = (v18142 + v18131)
  t209 = (v18150 - v18100)
  t210 = (v18174 + v18166)
  t211 = (v18192 + v18200)
  t212 = -(v18229)
  t213 = (v18239 + v18229)
  t214 = (v18270 & v18266)
  t215 = (0x10 + v18268)
  t216 = (v18292 & v18266)
  t217 = (v18268 >> 0x21)
  t218 = zext<?>(v18327)
  t219 = (v18328 << 0x21)
  t220 = (v18294 - v17267)
  t221 = (v18345 + v18336)
  t222 = (v18367 & v18266)
  t223 = (0x8 + v18365)
  t224 = (v18376 & v18266)
  t225 = (v18385 >> 0x21)
  t226 = zext<?>(v18402)
  t227 = zext<?>(v18405)
  t228 = (v18406 << 0x21)
  t229 = (v18414 | v18378)
  t230 = (v18290 & v18428)
  t231 = (v18437 - v18343)
  t232 = zext<?>(v18463)
  t233 = (v18464 << 0x29)
  t234 = (v18472 | v18430)
  t235 = (v18501 - v18479)
  t236 = -(v18479)
  t237 = (v18479 + v18520)
  t238 = (v18530 - v18520)
  t239 = (v18138 - v18571)
  t240 = -(v18600)
  t241 = (v18602 & v18266)
  t242 = -(v18365)
  t243 = (v18630 & v18591)
  t244 = zext<?>(v18673)
  t245 = zext<?>(v18690)
  t246 = zext<?>(v18699)
  t247 = (v18700 << 0x21)
  t248 = (v18708 | v18658)
  t249 = (v18724 ^ v18722)
  t250 = (v18726 * v18722)
  t251 = (v18737 >> 0x3c)
  t252 = (v18746 >> 0x20)
  t253 = (v18748 >> (zext<64>(extract<7:0>(v18739)) & 0x3f))
  t254 = (v18755 ^ v18733)
  t255 = (v18771 ^ v18769)
  t256 = (v18773 * v18769)
  t257 = (v18784 >> 0x3c)
  t258 = (v18793 >> 0x20)
  t259 = (v18795 >> (zext<64>(extract<7:0>(v18786)) & 0x3f))
  t260 = (v18762 * v18722)
  t261 = (v18802 ^ v18780)
  t262 = (v18813 * v18769)
  t263 = (v18809 ^ v18820)
  t264 = concat(0x0, ((v18846 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v18850)
  t266 = (v18862 ^ v18860)
  t267 = (v18864 * v18860)
  t268 = (v18875 >> 0x3c)
  t269 = (v18884 >> 0x20)
  t270 = (v18886 >> (zext<64>(extract<7:0>(v18877)) & 0x3f))
  t271 = (v18893 ^ v18871)
  t272 = (v18900 * v18860)
  t273 = (v18907 ^ v18820)
  t274 = concat(0x0, ((v18946 == 1) ? 0x1 : 0x0))
  t275 = (v18963 ^ v18961)
  t276 = (v18965 * v18961)
  t277 = (v18976 >> 0x3c)
  t278 = (v18985 >> 0x20)
  t279 = (v18987 >> (zext<64>(extract<7:0>(v18978)) & 0x3f))
  t280 = (v18994 ^ v18972)
  t281 = (v19001 * v18961)
  t282 = zext<?>(v19012)
  t283 = concat(extract<63:8>(v19013), (((v18946 == 1) ? 0x1 : 0x0) & ((v18846 == 1) ? 0x1 : 0x0)))
  t284 = (v19008 ^ v18918)
  t285 = concat(0x0, ((v19037 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v19051)
  t287 = zext<?>(v19054)
  t288 = (v18581 * v19055)
  t289 = (v19062 + v18573)
  t290 = (v19118 + v19110)
  t291 = (v19120 + v19099)
  t292 = (v19128 * v19066)
  t293 = (v19136 + v18573)
  t294 = (v19165 & v19167)
  t295 = (v19176 * v19066)
  t296 = (v19184 + v18573)
  t297 = (v18421 - v19108)
  t298 = (v19200 * v19066)
  t299 = (v19208 + v18573)
  t300 = zext<?>(v19236)
  t301 = (v19224 - v19108)
  t302 = (v19237 << 0x21)
  t303 = (v19245 + v19253)
  t304 = (v19260 * v19066)
  t305 = (v19268 + v18573)
  t306 = (v19341 * v19066)
  t307 = (v19373 + v19369)
  t308 = (v19399 + v19407)
  t309 = concat(extract<63:8>(v19734), 0x1)
  t310 = (v18715 ^ v20237)
  t311 = (v20239 * v20237)
  t312 = (v20250 >> 0x3c)
  t313 = (v20259 >> 0x20)
  t314 = (v20261 >> (zext<64>(extract<7:0>(v20252)) & 0x3f))
  t315 = (v20268 ^ v20246)
  t316 = (v20275 * v20237)
  t317 = (v20282 ^ v18820)
  t318 = (v20376 + v20286)
  t319 = zext<?>(v20498)
  t320 = (v20426 * v20499)
  t321 = concat(extract<63:8>(v20701), 0x0)
  t322 = (v20808 - v20517)
  t323 = (v20824 + v20816)
  t324 = (v20864 + v20517)
  t325 = (v20880 + v20872)
  t326 = (v21102 + v21001)
  t327 = (v21168 - v21194)
  t328 = (v21198 * v21222)
  t329 = (v21206 - v21224)
  t330 = (v21214 + v21224)
  t331 = (v21355 * v21357)
  t332 = (v21413 * v21222)
  t333 = -(v21439)
  t334 = (v21484 | v21437)
  t335 = (v21531 | v21538)
  t336 = (v21552 * v21545)
  t337 = (v21558 + v21554)
  t338 = (v21560 * v16354)
  t339 = (v21353 * v21357)
  t340 = (v21583 * v21538)
  t341 = (v21587 + v21357)
  t342 = (v21642 - v21633)
  t343 = (v21644 + v21652)
  t344 = zext<?>(v21722)
  t345 = concat(extract<63:8>(v21723), (extract<7:0>((0x1 + v21720)) & 0x1f))
  t346 = concat(extract<63:8>(v20701), zext<?>(v21741))
  t347 = concat(extract<63:8>(v20701), (zext<?>(v21741) << 0x5))
  t348 = concat(extract<63:8>(v20701), ((zext<?>(v21741) << 0x5) | (extract<7:0>((0x1 + v21720)) & 0x1f)))
  t349 = (v21640 & 0xffffffffffffff00)
  t350 = (v21769 - v21668)
  t351 = (v21784 - v21716)
  t352 = (v21792 + v21652)
  t353 = zext<?>(v21809)
  t354 = (v21800 + v21810)
  t355 = (v21706 - v21716)
  t356 = (v21820 + v21716)
  t357 = (v21812 * v21844)
  t358 = (v21828 - v21846)
  t359 = (v21836 + v21846)
  t360 = (v21866 + v21858)
  t361 = (v22031 | v22035)
  t362 = (v22060 * v22037)
  t363 = (v22104 - v22068)
  t364 = (v22161 * v21545)
  t365 = (v22167 + v22163)
  t366 = (v22169 * v16419)
  t367 = (v22223 * v21538)
  t368 = (v22235 + v22231)
  t369 = zext<?>(v22666)
  t370 = zext<?>(v22674)
  t371 = zext<?>(v22679)
  t372 = zext<?>(v22687)
  t373 = (v22688 | v22710)
  t374 = (v22756 * v22740)
  t375 = extract<127:64>((zext<?>(v22756) * 0x8a508e60f160fefe))
  t376 = (v22764 + v22648)
  t377 = ((v22769 + v22656) + zext<?>(v22778))
  t378 = (v22827 - v22820)
  t379 = (v22829 + v22837)
  t380 = (v22861 - v22853)
  t381 = (v22863 + v22837)
  t382 = (v22924 - v22912)
  t383 = (v22942 + v22932)
  t384 = (v22893 - v22940)
  t385 = (v22952 + v22940)
  t386 = (v22944 * v22976)
  t387 = (v22960 - v22978)
  t388 = (v22968 + v22978)
  t389 = (v22998 + v22990)
  t390 = (v23040 | v22762)
  t391 = (v23054 * v23047)
  t392 = (v23047 * v23060)
  t393 = extract<127:64>((zext<?>(v23047) * 0x9b932fac11e76420))
  t394 = (v23063 | v23056)
  t395 = (v23062 + v23074)
  t396 = ((v23084 + v23067) + zext<?>(v23078))
  t397 = (v23394 * v22976)
  t398 = (v23384 - v23402)
  t399 = (v23414 + v23406)
  t400 = (v23452 + v23402)
  t401 = (v23468 + v20907)
  t402 = (v23484 + v23476)
  t403 = zext<?>(v23574)
  t404 = extract<63:56>(v2048)
  t405 = extract<55:48>(v2048)
  t406 = extract<47:40>(v2048)
  t407 = extract<39:32>(v2048)
  t408 = extract<31:24>(v2048)
  t409 = extract<23:16>(v2048)
  t410 = extract<15:8>(v2048)
  t411 = extract<63:56>(v2050)
  t412 = extract<55:48>(v2050)
  t413 = extract<47:40>(v2050)
  t414 = extract<39:32>(v2050)
  t415 = extract<31:24>(v2050)
  t416 = extract<23:16>(v2050)
  t417 = extract<15:8>(v2050)
  t418 = extract<63:56>(v2054)
  t419 = extract<55:48>(v2054)
  t420 = extract<47:40>(v2054)
  t421 = extract<39:32>(v2054)
  t422 = extract<31:24>(v2054)
  t423 = extract<23:16>(v2054)
  t424 = extract<15:8>(v2054)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2056)
  t433 = extract<55:48>(v2056)
  t434 = extract<47:40>(v2056)
  t435 = extract<39:32>(v2056)
  t436 = extract<31:24>(v2056)
  t437 = extract<23:16>(v2056)
  t438 = extract<15:8>(v2056)
  t439 = extract<63:56>(v2051)
  t440 = extract<55:48>(v2051)
  t441 = extract<47:40>(v2051)
  t442 = extract<39:32>(v2051)
  t443 = extract<31:24>(v2051)
  t444 = extract<23:16>(v2051)
  t445 = extract<15:8>(v2051)
  t446 = extract<63:56>(v2053)
  t447 = extract<55:48>(v2053)
  t448 = extract<47:40>(v2053)
  t449 = extract<39:32>(v2053)
  t450 = extract<31:24>(v2053)
  t451 = extract<23:16>(v2053)
  t452 = extract<15:8>(v2053)
  t453 = extract<63:56>(v2055)
  t454 = extract<55:48>(v2055)
  t455 = extract<47:40>(v2055)
  t456 = extract<39:32>(v2055)
  t457 = extract<31:24>(v2055)
  t458 = extract<23:16>(v2055)
  t459 = extract<15:8>(v2055)
  t460 = extract<63:56>(v2057)
  t461 = extract<55:48>(v2057)
  t462 = extract<47:40>(v2057)
  t463 = extract<39:32>(v2057)
  t464 = extract<31:24>(v2057)
  t465 = extract<23:16>(v2057)
  t466 = extract<15:8>(v2057)
  t467 = extract<63:56>(v2403)
  t468 = extract<55:48>(v2403)
  t469 = extract<47:40>(v2403)
  t470 = extract<39:32>(v2403)
  t471 = extract<31:24>(v2403)
  t472 = extract<23:16>(v2403)
  t473 = extract<15:8>(v2403)
  t474 = extract<63:56>(v2059)
  t475 = extract<55:48>(v2059)
  t476 = extract<47:40>(v2059)
  t477 = extract<39:32>(v2059)
  t478 = extract<31:24>(v2059)
  t479 = extract<23:16>(v2059)
  t480 = extract<15:8>(v2059)
  t481 = extract<63:56>(v2049)
  t482 = extract<55:48>(v2049)
  t483 = extract<47:40>(v2049)
  t484 = extract<39:32>(v2049)
  t485 = extract<31:24>(v2049)
  t486 = extract<23:16>(v2049)
  t487 = extract<15:8>(v2049)
  t488 = extract<63:56>(v2805)
  t489 = extract<55:48>(v2805)
  t490 = extract<47:40>(v2805)
  t491 = extract<39:32>(v2805)
  t492 = extract<31:24>(v2805)
  t493 = extract<23:16>(v2805)
  t494 = extract<15:8>(v2805)
  t495 = extract<63:56>(v2818)
  t496 = extract<55:48>(v2818)
  t497 = extract<47:40>(v2818)
  t498 = extract<39:32>(v2818)
  t499 = extract<31:24>(v2818)
  t500 = extract<23:16>(v2818)
  t501 = extract<15:8>(v2818)
  t502 = extract<63:56>(v2833)
  t503 = extract<55:48>(v2833)
  t504 = extract<47:40>(v2833)
  t505 = extract<39:32>(v2833)
  t506 = extract<31:24>(v2833)
  t507 = extract<23:16>(v2833)
  t508 = extract<15:8>(v2833)
  t509 = extract<63:56>(v2958)
  t510 = extract<55:48>(v2958)
  t511 = extract<47:40>(v2958)
  t512 = extract<39:32>(v2958)
  t513 = extract<31:24>(v2958)
  t514 = extract<23:16>(v2958)
  t515 = extract<15:8>(v2958)
  t516 = extract<63:56>(v3032)
  t517 = extract<55:48>(v3032)
  t518 = extract<47:40>(v3032)
  t519 = extract<39:32>(v3032)
  t520 = extract<31:24>(v3032)
  t521 = extract<23:16>(v3032)
  t522 = extract<15:8>(v3032)
  t523 = extract<63:56>(v3071)
  t524 = extract<55:48>(v3071)
  t525 = extract<47:40>(v3071)
  t526 = extract<39:32>(v3071)
  t527 = extract<31:24>(v3071)
  t528 = extract<23:16>(v3071)
  t529 = extract<15:8>(v3071)
  t530 = extract<63:56>(v3283)
  t531 = extract<55:48>(v3283)
  t532 = extract<47:40>(v3283)
  t533 = extract<39:32>(v3283)
  t534 = extract<31:24>(v3283)
  t535 = extract<23:16>(v3283)
  t536 = extract<15:8>(v3283)
  t537 = (v4869 - 0x8)
  t538 = (extract<31:0>(v4860) + zext<?>(v4878))
  t539 = (v6918 - v6925)
  t540 = ((v6933 == 1) ? 0x1 : 0x0)
  t541 = (v6994 - v7001)
  t542 = ((v7009 == 1) ? 0x1 : 0x0)
  t543 = extract<31:0>(v7011)
  t544 = (v7100 - v7117)
  t545 = ((((v7009 == 1) ? 0x1 : 0x0) & ((v6933 == 1) ? 0x1 : 0x0)) & ((v7125 == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v7182)
  t547 = (v7183 | 0x1)
  t548 = extract<63:56>(v8597)
  t549 = extract<55:48>(v8597)
  t550 = extract<47:40>(v8597)
  t551 = extract<39:32>(v8597)
  t552 = extract<31:24>(v8597)
  t553 = extract<23:16>(v8597)
  t554 = extract<15:8>(v8597)
  t555 = (0x1 | ((((v6933 == 1) ? 0x1 : 0x0) & ((v7125 == 1) ? 0x1 : 0x0)) & ((v7009 == 1) ? 0x1 : 0x0)))
  t556 = zext<?>(v9462)
  t557 = extract<63:56>(v9694)
  t558 = extract<55:48>(v9694)
  t559 = extract<47:40>(v9694)
  t560 = extract<39:32>(v9694)
  t561 = extract<31:24>(v9694)
  t562 = extract<23:16>(v9694)
  t563 = extract<15:8>(v9694)
  t564 = extract<63:56>(v9127)
  t565 = extract<55:48>(v9127)
  t566 = extract<47:40>(v9127)
  t567 = extract<39:32>(v9127)
  t568 = extract<31:24>(v9127)
  t569 = extract<23:16>(v9127)
  t570 = extract<15:8>(v9127)
  t571 = extract<63:56>(v9862)
  t572 = extract<55:48>(v9862)
  t573 = extract<47:40>(v9862)
  t574 = extract<39:32>(v9862)
  t575 = extract<31:24>(v9862)
  t576 = extract<23:16>(v9862)
  t577 = extract<15:8>(v9862)
  t578 = extract<63:56>(v10429)
  t579 = extract<55:48>(v10429)
  t580 = extract<47:40>(v10429)
  t581 = extract<39:32>(v10429)
  t582 = extract<31:24>(v10429)
  t583 = extract<23:16>(v10429)
  t584 = extract<15:8>(v10429)
  t585 = extract<63:56>(v10437)
  t586 = extract<55:48>(v10437)
  t587 = extract<47:40>(v10437)
  t588 = extract<39:32>(v10437)
  t589 = extract<31:24>(v10437)
  t590 = extract<23:16>(v10437)
  t591 = extract<15:8>(v10437)
  t592 = extract<63:56>(v10467)
  t593 = extract<55:48>(v10467)
  t594 = extract<47:40>(v10467)
  t595 = extract<39:32>(v10467)
  t596 = extract<31:24>(v10467)
  t597 = extract<23:16>(v10467)
  t598 = extract<15:8>(v10467)
  t599 = extract<63:56>(v10447)
  t600 = extract<55:48>(v10447)
  t601 = extract<47:40>(v10447)
  t602 = extract<39:32>(v10447)
  t603 = extract<31:24>(v10447)
  t604 = extract<23:16>(v10447)
  t605 = extract<15:8>(v10447)
  t606 = extract<63:56>(v10451)
  t607 = extract<55:48>(v10451)
  t608 = extract<47:40>(v10451)
  t609 = extract<39:32>(v10451)
  t610 = extract<31:24>(v10451)
  t611 = extract<23:16>(v10451)
  t612 = extract<15:8>(v10451)
  t613 = extract<63:56>(v10859)
  t614 = extract<55:48>(v10859)
  t615 = extract<47:40>(v10859)
  t616 = extract<39:32>(v10859)
  t617 = extract<31:24>(v10859)
  t618 = extract<23:16>(v10859)
  t619 = extract<15:8>(v10859)
  t620 = extract<63:56>(v10469)
  t621 = extract<55:48>(v10469)
  t622 = extract<47:40>(v10469)
  t623 = extract<39:32>(v10469)
  t624 = extract<31:24>(v10469)
  t625 = extract<23:16>(v10469)
  t626 = extract<15:8>(v10469)
  t627 = extract<63:56>(v10473)
  t628 = extract<55:48>(v10473)
  t629 = extract<47:40>(v10473)
  t630 = extract<39:32>(v10473)
  t631 = extract<31:24>(v10473)
  t632 = extract<23:16>(v10473)
  t633 = extract<15:8>(v10473)
  t634 = extract<63:56>(v11450)
  t635 = extract<55:48>(v11450)
  t636 = extract<47:40>(v11450)
  t637 = extract<39:32>(v11450)
  t638 = extract<31:24>(v11450)
  t639 = extract<23:16>(v11450)
  t640 = extract<15:8>(v11450)
  t641 = extract<63:56>(v11463)
  t642 = extract<55:48>(v11463)
  t643 = extract<47:40>(v11463)
  t644 = extract<39:32>(v11463)
  t645 = extract<31:24>(v11463)
  t646 = extract<23:16>(v11463)
  t647 = extract<15:8>(v11463)
  t648 = extract<63:56>(v11515)
  t649 = extract<55:48>(v11515)
  t650 = extract<47:40>(v11515)
  t651 = extract<39:32>(v11515)
  t652 = extract<31:24>(v11515)
  t653 = extract<23:16>(v11515)
  t654 = extract<15:8>(v11515)
  t655 = extract<63:56>(v11567)
  t656 = extract<55:48>(v11567)
  t657 = extract<47:40>(v11567)
  t658 = extract<39:32>(v11567)
  t659 = extract<31:24>(v11567)
  t660 = extract<23:16>(v11567)
  t661 = extract<15:8>(v11567)
  t662 = extract<31:0>(v14133)
  t663 = (extract<31:0>(v14602) | 0x1)
  t664 = (v14604 & 0x79)
  t665 = (v14612 & 0x1)
  t666 = extract<63:56>(v14659)
  t667 = extract<55:48>(v14659)
  t668 = extract<47:40>(v14659)
  t669 = extract<39:32>(v14659)
  t670 = extract<31:24>(v14658)
  t671 = extract<23:16>(v14658)
  t672 = extract<15:8>(v14658)
  t673 = extract<63:56>(v14702)
  t674 = extract<55:48>(v14702)
  t675 = extract<47:40>(v14702)
  t676 = extract<39:32>(v14702)
  t677 = extract<31:24>(v14702)
  t678 = extract<23:16>(v14702)
  t679 = extract<15:8>(v14702)
  t680 = extract<63:56>(v14790)
  t681 = extract<55:48>(v14790)
  t682 = extract<47:40>(v14790)
  t683 = extract<39:32>(v14790)
  t684 = extract<31:24>(v14790)
  t685 = extract<23:16>(v14790)
  t686 = extract<15:8>(v14790)
  t687 = (extract<31:0>(v15380) | 0x11d5b679)
  t688 = extract<63:56>(v15538)
  t689 = extract<55:48>(v15538)
  t690 = extract<47:40>(v15538)
  t691 = extract<39:32>(v15538)
  t692 = extract<31:24>(v15538)
  t693 = extract<23:16>(v15538)
  t694 = extract<15:8>(v15538)
  t695 = extract<63:56>(v15551)
  t696 = extract<55:48>(v15551)
  t697 = extract<47:40>(v15551)
  t698 = extract<39:32>(v15551)
  t699 = extract<31:24>(v15551)
  t700 = extract<23:16>(v15551)
  t701 = extract<15:8>(v15551)
  t702 = extract<63:56>(v15167)
  t703 = extract<55:48>(v15167)
  t704 = extract<47:40>(v15167)
  t705 = extract<39:32>(v15167)
  t706 = extract<31:24>(v15167)
  t707 = extract<23:16>(v15167)
  t708 = extract<15:8>(v15167)
  t709 = (0x1 & v14658)
  t710 = extract<63:56>(v15677)
  t711 = extract<55:48>(v15677)
  t712 = extract<47:40>(v15677)
  t713 = extract<39:32>(v15677)
  t714 = extract<31:24>(v15677)
  t715 = extract<23:16>(v15677)
  t716 = extract<15:8>(v15677)
  t717 = extract<63:56>(v16096)
  t718 = extract<55:48>(v16096)
  t719 = extract<47:40>(v16096)
  t720 = extract<39:32>(v16096)
  t721 = extract<31:24>(v16096)
  t722 = extract<23:16>(v16096)
  t723 = extract<15:8>(v16096)
  t724 = extract<63:56>(v16160)
  t725 = extract<55:48>(v16160)
  t726 = extract<47:40>(v16160)
  t727 = extract<39:32>(v16160)
  t728 = extract<31:24>(v16160)
  t729 = extract<23:16>(v16160)
  t730 = extract<15:8>(v16160)
  t731 = extract<63:56>(v16178)
  t732 = extract<55:48>(v16178)
  t733 = extract<47:40>(v16178)
  t734 = extract<39:32>(v16178)
  t735 = extract<31:24>(v16178)
  t736 = extract<23:16>(v16178)
  t737 = extract<15:8>(v16178)
  t738 = extract<63:56>(v16200)
  t739 = extract<55:48>(v16200)
  t740 = extract<47:40>(v16200)
  t741 = extract<39:32>(v16200)
  t742 = extract<31:24>(v16200)
  t743 = extract<23:16>(v16200)
  t744 = extract<15:8>(v16200)
  t745 = (v16191 - v16160)
  t746 = (extract<31:0>(v16200) + zext<?>(v16220))
  t747 = extract<63:56>(v16354)
  t748 = extract<55:48>(v16354)
  t749 = extract<47:40>(v16354)
  t750 = extract<39:32>(v16354)
  t751 = extract<31:24>(v16354)
  t752 = extract<23:16>(v16354)
  t753 = extract<15:8>(v16354)
  t754 = extract<63:56>(v16367)
  t755 = extract<55:48>(v16367)
  t756 = extract<47:40>(v16367)
  t757 = extract<39:32>(v16367)
  t758 = extract<31:24>(v16367)
  t759 = extract<23:16>(v16367)
  t760 = extract<15:8>(v16367)
  t761 = extract<63:56>(v16406)
  t762 = extract<55:48>(v16406)
  t763 = extract<47:40>(v16406)
  t764 = extract<39:32>(v16406)
  t765 = extract<31:24>(v16406)
  t766 = extract<23:16>(v16406)
  t767 = extract<15:8>(v16406)
  t768 = extract<63:56>(v16419)
  t769 = extract<55:48>(v16419)
  t770 = extract<47:40>(v16419)
  t771 = extract<39:32>(v16419)
  t772 = extract<31:24>(v16419)
  t773 = extract<23:16>(v16419)
  t774 = extract<15:8>(v16419)
  t775 = extract<63:56>(v16458)
  t776 = extract<55:48>(v16458)
  t777 = extract<47:40>(v16458)
  t778 = extract<39:32>(v16458)
  t779 = extract<31:24>(v16458)
  t780 = extract<23:16>(v16458)
  t781 = extract<15:8>(v16458)
  t782 = extract<63:56>(v16471)
  t783 = extract<55:48>(v16471)
  t784 = extract<47:40>(v16471)
  t785 = extract<39:32>(v16471)
  t786 = extract<31:24>(v16471)
  t787 = extract<23:16>(v16471)
  t788 = extract<15:8>(v16471)
  t789 = extract<63:56>(v16510)
  t790 = extract<55:48>(v16510)
  t791 = extract<47:40>(v16510)
  t792 = extract<39:32>(v16510)
  t793 = extract<31:24>(v16510)
  t794 = extract<23:16>(v16510)
  t795 = extract<15:8>(v16510)
  t796 = extract<63:56>(v18245)
  t797 = extract<55:48>(v18245)
  t798 = extract<47:40>(v18245)
  t799 = extract<39:32>(v18245)
  t800 = extract<31:24>(v18245)
  t801 = extract<23:16>(v18245)
  t802 = extract<15:8>(v18245)
  t803 = extract<63:56>(v18272)
  t804 = extract<55:48>(v18272)
  t805 = extract<47:40>(v18272)
  t806 = extract<39:32>(v18272)
  t807 = extract<31:24>(v18272)
  t808 = extract<23:16>(v18272)
  t809 = extract<15:8>(v18272)
  t810 = extract<63:56>(v18301)
  t811 = extract<55:48>(v18301)
  t812 = extract<47:40>(v18301)
  t813 = extract<39:32>(v18301)
  t814 = extract<31:24>(v18301)
  t815 = extract<23:16>(v18301)
  t816 = extract<15:8>(v18301)
  t817 = (v18294 - v18272)
  t818 = (extract<31:0>(v18301) + zext<?>(v18321))
  t819 = (v18378 - v18369)
  t820 = extract<31:0>(v18387)
  t821 = (v18402 + zext<?>(v18396))
  t822 = (v18430 - v16160)
  t823 = (extract<31:0>(v18461) + zext<?>(v18455))
  t824 = extract<63:56>(v18365)
  t825 = extract<55:48>(v18365)
  t826 = extract<47:40>(v18365)
  t827 = extract<39:32>(v18365)
  t828 = extract<31:24>(v18365)
  t829 = extract<23:16>(v18365)
  t830 = extract<15:8>(v18365)
  t831 = zext<?>(v18667)
  t832 = (v18610 - 0x1)
  t833 = ((v18673 + 0xffffffff) + zext<?>(v18684))
  t834 = (v18690 - extract<31:0>(v18387))
  t835 = (v18824 - v18831)
  t836 = extract<31:0>(v18848)
  t837 = ((v18846 == 1) ? 0x1 : 0x0)
  t838 = extract<63:56>(v18820)
  t839 = extract<55:48>(v18820)
  t840 = extract<47:40>(v18820)
  t841 = extract<39:32>(v18820)
  t842 = extract<31:24>(v18820)
  t843 = extract<23:16>(v18820)
  t844 = extract<15:8>(v18820)
  t845 = (v18911 - v18931)
  t846 = extract<31:0>(v18948)
  t847 = (v19022 - v19029)
  t848 = extract<31:0>(v19041)
  t849 = (((v18946 == 1) ? 0x1 : 0x0) & ((v18846 == 1) ? 0x1 : 0x0))
  t850 = zext<?>(v19050)
  t851 = (v19051 & extract<31:0>(v19041))
  t852 = (v19169 - v18272)
  t853 = (extract<31:0>(v19234) + zext<?>(v19228))
  t854 = extract<63:56>(v19140)
  t855 = extract<55:48>(v19140)
  t856 = extract<47:40>(v19140)
  t857 = extract<39:32>(v19140)
  t858 = extract<31:24>(v19054)
  t859 = extract<23:16>(v19054)
  t860 = extract<15:8>(v19054)
  t861 = extract<63:56>(v19283)
  t862 = extract<55:48>(v19283)
  t863 = extract<47:40>(v19283)
  t864 = extract<39:32>(v19283)
  t865 = extract<31:24>(v19283)
  t866 = extract<23:16>(v19283)
  t867 = extract<15:8>(v19283)
  t868 = extract<63:56>(v19411)
  t869 = extract<55:48>(v19411)
  t870 = extract<47:40>(v19411)
  t871 = extract<39:32>(v19411)
  t872 = extract<31:24>(v19411)
  t873 = extract<23:16>(v19411)
  t874 = extract<15:8>(v19411)
  t875 = extract<63:56>(v19734)
  t876 = extract<55:48>(v19734)
  t877 = extract<47:40>(v19734)
  t878 = extract<39:32>(v19734)
  t879 = extract<31:24>(v19734)
  t880 = extract<23:16>(v19734)
  t881 = extract<15:8>(v19734)
  t882 = extract<63:56>(v19989)
  t883 = extract<55:48>(v19989)
  t884 = extract<47:40>(v19989)
  t885 = extract<39:32>(v19989)
  t886 = extract<31:24>(v19989)
  t887 = extract<23:16>(v19989)
  t888 = extract<15:8>(v19989)
  t889 = (v19054 & 0x1)
  t890 = extract<63:56>(v20499)
  t891 = extract<55:48>(v20499)
  t892 = extract<47:40>(v20499)
  t893 = extract<39:32>(v20499)
  t894 = extract<31:24>(v20498)
  t895 = extract<23:16>(v20498)
  t896 = extract<15:8>(v20498)
  t897 = extract<63:56>(v20701)
  t898 = extract<55:48>(v20701)
  t899 = extract<47:40>(v20701)
  t900 = extract<39:32>(v20701)
  t901 = extract<31:24>(v20701)
  t902 = extract<23:16>(v20701)
  t903 = extract<15:8>(v20701)
  t904 = extract<63:56>(v20907)
  t905 = extract<55:48>(v20907)
  t906 = extract<47:40>(v20907)
  t907 = extract<39:32>(v20907)
  t908 = extract<31:24>(v20907)
  t909 = extract<23:16>(v20907)
  t910 = extract<15:8>(v20907)
  t911 = extract<63:56>(v21258)
  t912 = extract<55:48>(v21258)
  t913 = extract<47:40>(v21258)
  t914 = extract<39:32>(v21258)
  t915 = extract<31:24>(v21258)
  t916 = extract<23:16>(v21258)
  t917 = extract<15:8>(v21258)
  t918 = extract<63:56>(v21248)
  t919 = extract<55:48>(v21248)
  t920 = extract<47:40>(v21248)
  t921 = extract<39:32>(v21248)
  t922 = extract<31:24>(v21248)
  t923 = extract<23:16>(v21248)
  t924 = extract<15:8>(v21248)
  t925 = extract<63:56>(v21465)
  t926 = extract<55:48>(v21465)
  t927 = extract<47:40>(v21465)
  t928 = extract<39:32>(v21465)
  t929 = extract<31:24>(v21465)
  t930 = extract<23:16>(v21465)
  t931 = extract<15:8>(v21465)
  t932 = extract<63:56>(v21568)
  t933 = extract<55:48>(v21568)
  t934 = extract<47:40>(v21568)
  t935 = extract<39:32>(v21568)
  t936 = extract<31:24>(v21568)
  t937 = extract<23:16>(v21568)
  t938 = extract<15:8>(v21568)
  t939 = extract<63:56>(v21591)
  t940 = extract<55:48>(v21591)
  t941 = extract<47:40>(v21591)
  t942 = extract<39:32>(v21591)
  t943 = extract<31:24>(v21591)
  t944 = extract<23:16>(v21591)
  t945 = extract<15:8>(v21591)
  t946 = extract<31:0>((0x1 + v21720))
  t947 = ((extract<7:0>((0x1 + v21720)) & 0x1f) - 0x1)
  t948 = ((zext<?>(v21741) << 0x5) | (extract<7:0>((0x1 + v21720)) & 0x1f))
  t949 = zext<?>(v21808)
  t950 = extract<63:56>(v21882)
  t951 = extract<55:48>(v21882)
  t952 = extract<47:40>(v21882)
  t953 = extract<39:32>(v21882)
  t954 = extract<31:24>(v21882)
  t955 = extract<23:16>(v21882)
  t956 = extract<15:8>(v21882)
  t957 = extract<63:56>(v22140)
  t958 = extract<55:48>(v22140)
  t959 = extract<47:40>(v22140)
  t960 = extract<39:32>(v22140)
  t961 = extract<31:24>(v22140)
  t962 = extract<23:16>(v22140)
  t963 = extract<15:8>(v22140)
  t964 = extract<63:56>(v22177)
  t965 = extract<55:48>(v22177)
  t966 = extract<47:40>(v22177)
  t967 = extract<39:32>(v22177)
  t968 = extract<31:24>(v22177)
  t969 = extract<23:16>(v22177)
  t970 = extract<15:8>(v22177)
  t971 = extract<63:56>(v22243)
  t972 = extract<55:48>(v22243)
  t973 = extract<47:40>(v22243)
  t974 = extract<39:32>(v22243)
  t975 = extract<31:24>(v22243)
  t976 = extract<23:16>(v22243)
  t977 = extract<15:8>(v22243)
  t978 = (extract<31:0>(v22664) & extract<31:0>(v18848))
  t979 = (v22674 & 0x1)
  t980 = (v22666 & v22679)
  t981 = extract<63:56>(v22784)
  t982 = extract<55:48>(v22784)
  t983 = extract<47:40>(v22784)
  t984 = extract<39:32>(v22784)
  t985 = extract<31:24>(v22784)
  t986 = extract<23:16>(v22784)
  t987 = extract<15:8>(v22784)
  t988 = extract<63:56>(v22776)
  t989 = extract<55:48>(v22776)
  t990 = extract<47:40>(v22776)
  t991 = extract<39:32>(v22776)
  t992 = extract<31:24>(v22776)
  t993 = extract<23:16>(v22776)
  t994 = extract<15:8>(v22776)
  t995 = extract<63:56>(v23012)
  t996 = extract<55:48>(v23012)
  t997 = extract<47:40>(v23012)
  t998 = extract<39:32>(v23012)
  t999 = extract<31:24>(v23012)
  t1000 = extract<23:16>(v23012)
  t1001 = extract<15:8>(v23012)
  t1002 = concat(v22795, v22796, v22797, v22798, v22799, v22800, v22801, v22802, v22806, v22807, v22808, v22809, v22810, v22811, v22812, v22813)
  t1003 = extract<63:56>(v23520)
  t1004 = extract<55:48>(v23520)
  t1005 = extract<47:40>(v23520)
  t1006 = extract<39:32>(v23520)
  t1007 = extract<31:24>(v23520)
  t1008 = extract<23:16>(v23520)
  t1009 = extract<15:8>(v23520)
  t1010 = extract<63:56>(v23526)
  t1011 = extract<55:48>(v23526)
  t1012 = extract<47:40>(v23526)
  t1013 = extract<39:32>(v23526)
  t1014 = extract<31:24>(v23526)
  t1015 = extract<23:16>(v23526)
  t1016 = extract<15:8>(v23526)
  t1017 = extract<63:56>(v23530)
  t1018 = extract<55:48>(v23530)
  t1019 = extract<47:40>(v23530)
  t1020 = extract<39:32>(v23530)
  t1021 = extract<31:24>(v23530)
  t1022 = extract<23:16>(v23530)
  t1023 = extract<15:8>(v23530)
  t1024 = extract<63:56>(v23532)
  t1025 = extract<55:48>(v23532)
  t1026 = extract<47:40>(v23532)
  t1027 = extract<39:32>(v23532)
  t1028 = extract<31:24>(v23532)
  t1029 = extract<23:16>(v23532)
  t1030 = extract<15:8>(v23532)
  t1031 = extract<63:56>(v23540)
  t1032 = extract<55:48>(v23540)
  t1033 = extract<47:40>(v23540)
  t1034 = extract<39:32>(v23540)
  t1035 = extract<31:24>(v23540)
  t1036 = extract<23:16>(v23540)
  t1037 = extract<15:8>(v23540)
  t1038 = extract<63:56>(v23552)
  t1039 = extract<55:48>(v23552)
  t1040 = extract<47:40>(v23552)
  t1041 = extract<39:32>(v23552)
  t1042 = extract<31:24>(v23552)
  t1043 = extract<23:16>(v23552)
  t1044 = extract<15:8>(v23552)
  t1045 = extract<63:56>(v23821)
  t1046 = extract<55:48>(v23821)
  t1047 = extract<47:40>(v23821)
  t1048 = extract<39:32>(v23821)
  t1049 = extract<31:24>(v23821)
  t1050 = extract<23:16>(v23821)
  t1051 = extract<15:8>(v23821)
  t1052 = extract<63:56>(v23868)
  t1053 = extract<55:48>(v23868)
  t1054 = extract<47:40>(v23868)
  t1055 = extract<39:32>(v23868)
  t1056 = extract<31:24>(v23868)
  t1057 = extract<23:16>(v23868)
  t1058 = extract<15:8>(v23868)
  t1059 = extract<63:56>(v23570)
  t1060 = extract<55:48>(v23570)
  t1061 = extract<47:40>(v23570)
  t1062 = extract<39:32>(v23570)
  t1063 = extract<31:24>(v23570)
  t1064 = extract<23:16>(v23570)
  t1065 = extract<15:8>(v23570)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14241b8be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c48b69: mov rbp, rsp
    rbp = v2770;

    // 0x140c48b73: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c48b7e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c48b87: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c48b95: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x140c48b9d: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140c48be1: mov rsi, rdx
    rsi = v2904;

    // 0x140c48bf9: sub rcx, rdi
    rcx = t1;

    // 0x140c48bfc: sub rcx, rax
    rcx = t2;

    // 0x140c48c09: add rdx, rcx
    rdx = t3;

    // 0x140c48c0c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c48c1c: add rax, rdi
    rax = t4;

    // 0x140c48c1f: add rax, rdx
    rax = v2975;

    // 0x140c48c22: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x140c48c2a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140c48c36: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c48c45: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140c48c51: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c48c7e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c48cab: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140c48cdb: mov rsi, rcx
    rsi = v3129;

    // 0x140c48cde: mov r14, rcx
    r14 = v3129;

    // 0x140c48ce1: xor rsi, rax
    rsi = v3136;

    // 0x140c48ce8: mov rcx, rsi
    rcx = v3149;

    // 0x140c48cef: mov rdx, rsi
    rdx = v3149;

    // 0x140c48d03: mov r10, r14
    r10 = v3140;

    // 0x140c48d06: xor r10, rdi
    r10 = v3178;

    // 0x140c48d0d: mov rcx, r10
    rcx = v3189;

    // 0x140c48d14: mov r9, r10
    r9 = v3189;

    // 0x140c48d2c: mov rsi, r9
    rsi = v3236;

    // 0x140c48d57: add r8, rax
    r8 = t5;

    // 0x140c48d61: mov rax, r13
    rax = v2831;

    // 0x140c48d78: mov r10, rsi
    r10 = v3240;

    // 0x140c48d91: mov r8, rcx
    r8 = v3369;

    // 0x140c48da5: mov rsi, r14
    rsi = v3140;

    // 0x140c48da8: xor rsi, rdx
    rsi = v3384;

    // 0x140c48daf: mov rcx, rsi
    rcx = v3395;

    // 0x140c48db6: mov rdi, rsi
    rdi = v3395;

    // 0x140c48dc7: mov rax, r10
    rax = v3340;

    // 0x140c48df0: mov r10, rsi
    r10 = v3492;

    // 0x140c48e04: mov rsi, r14
    rsi = v3140;

    // 0x140c48e07: xor rsi, rdx
    rsi = v3507;

    // 0x140c48e0e: mov rcx, rsi
    rcx = v3518;

    // 0x140c48e15: mov rdi, rsi
    rdi = v3518;

    // 0x140c48e26: mov rcx, r10
    rcx = v3494;

    // 0x140c48e2c: mov r8, rcx
    r8 = v3560;

    // 0x140c48e59: mov rdi, r14
    rdi = v3140;

    // 0x140c48e5c: xor rdi, rsi
    rdi = v3616;

    // 0x140c48e63: mov rcx, rdi
    rcx = v3627;

    // 0x140c48e6a: mov rdx, rdi
    rdx = v3627;

    // 0x140c48e7e: mov rax, r14
    rax = v3140;

    // 0x140c48e81: xor rax, r10
    rax = v3656;

    // 0x140c48e88: mov rcx, rax
    rcx = v3667;

    // 0x140c48e8f: mov r11, rax
    r11 = v3667;

    // 0x140c48ec8: mov rdi, r14
    rdi = v3140;

    // 0x140c48ecb: xor rdi, rdx
    rdi = v3734;

    // 0x140c48ed2: mov rcx, rdi
    rcx = v3756;

    // 0x140c48ed9: mov r10, rdi
    r10 = v3756;

    // 0x140c48f21: mov rdi, r14
    rdi = v3140;

    // 0x140c48f24: xor rdi, rsi
    rdi = v3868;

    // 0x140c48f2b: mov rcx, rdi
    rcx = v3879;

    // 0x140c48f32: mov r10, rdi
    r10 = v3879;

    // 0x140c48f64: mov rax, rcx
    rax = v3950;

    // 0x140c48f67: mov rsi, rcx
    rsi = v3950;

    // 0x140c48f6e: or rax, r8
    rax = v3823;

    // 0x140c48f71: imul r9, rax
    r9 = v3325;

    // 0x140c48f75: mov rdi, rax
    rdi = v3972;

    // 0x140c48f7f: mov rcx, r10
    rcx = v3985;

    // 0x140c48f8f: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2904;

    // 0x140c48f9a: mov r11, qword ptr [rbp - 0x80]
    r11 = v2835;

    // 0x140c48fab: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2993;

    // 0x140c48faf: mov rcx, rdx
    rcx = v4053;

    // 0x140c48fcc: mov r8, rcx
    r8 = v4059;

    // 0x140c48fe0: mov rax, r10
    rax = v3985;

    // 0x140c48fe6: mov rsi, rax
    rsi = v4102;

    // 0x140c48fe9: sub rsi, rcx
    rsi = v4110;

    // 0x140c48fec: add rcx, r13
    rcx = v4057;

    // 0x140c4901b: mov rcx, rdi
    rcx = v3983;

    // 0x140c49025: imul rsi, rdi
    rsi = v4164;

    // 0x140c49062: imul rdi, rcx
    rdi = v4252;

    // 0x140c4909a: mov rsi, r13
    rsi = v4057;

    // 0x140c490a7: mov r11, rdx
    r11 = v4053;

    // 0x140c490b7: mov r10, qword ptr [rbp - 0x78]
    r10 = v3019;

    // 0x140c490bb: mov rax, r10
    rax = v4352;

    // 0x140c490be: xor rax, r8
    rax = v4350;

    // 0x140c490c5: mov rcx, rax
    rcx = v4363;

    // 0x140c490cc: mov rdx, rax
    rdx = v4363;

    // 0x140c490f4: mov r8, r10
    r8 = v4352;

    // 0x140c490f7: xor r8, rax
    r8 = v4413;

    // 0x140c490fe: mov rcx, r8
    rcx = v4424;

    // 0x140c49105: mov rsi, r8
    rsi = v4424;

    // 0x140c49123: mov rax, r10
    rax = v4352;

    // 0x140c49126: xor rax, r9
    rax = v4471;

    // 0x140c4912d: mov rcx, rax
    rcx = v4482;

    // 0x140c49134: mov r8, rax
    r8 = v4482;

    // 0x140c49155: mov r9, rsi
    r9 = v4460;

    // 0x140c49173: mov rsi, rbx
    rsi = v4024;

    // 0x140c4917a: mov r8, r10
    r8 = v4352;

    // 0x140c4917d: mov rdx, r10
    rdx = v4352;

    // 0x140c49180: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4209;

    // 0x140c49187: sub rdx, rbx
    rdx = v4578;

    // 0x140c49195: mov r10, rsi
    r10 = v4570;

    // 0x140c49198: add rdx, rbx
    rdx = v4580;

    // 0x140c4919d: or rax, rcx
    rax = v4513;

    // 0x140c491b3: mov rsi, r8
    rsi = v4576;

    // 0x140c491b6: xor rsi, rax
    rsi = v4638;

    // 0x140c491bd: mov rcx, rsi
    rcx = v4649;

    // 0x140c491c4: mov r8, rsi
    r8 = v4649;

    // 0x140c49214: imul r13, rcx
    r13 = v4394;

    // 0x140c49218: mov rdi, rcx
    rdi = v4765;

    // 0x140c49222: mov rdx, r15
    rdx = v2991;

    // 0x140c49225: sub rdx, r12
    rdx = t6;

    // 0x140c4922f: mov rcx, rbx
    rcx = v4807;

    // 0x140c49232: sub rcx, r15
    rcx = t7;

    // 0x140c49235: imul rcx, rdi
    rcx = v4811;

    // 0x140c49239: add rcx, rdx
    rcx = t8;

    // 0x140c49240: mov r11, qword ptr [rbp - 0x80]
    r11 = v2835;

    // 0x140c49257: lea rsi, [r15 + 8]
    rsi = t9;

    // 0x140c4925b: shr r15, 0x22
    r15 = t10;

    // 0x140c49269: and rsi, rdi
    rsi = t11;

    // 0x140c49270: adc r15d, 0
    r15 = t12;

    // 0x140c49278: shl r15, 0x22
    r15 = t13;

    // 0x140c4927c: or r15, rsi
    r15 = t14;

    // 0x140c4928e: mov r14, r9
    r14 = v4914;

    // 0x140c49298: mov rcx, r14
    rcx = v4927;

    // 0x140c4929f: mov rdi, r14
    rdi = v4927;

    // 0x140c492b3: mov rsi, r9
    rsi = v4914;

    // 0x140c492bd: mov rcx, rsi
    rcx = v4967;

    // 0x140c492c4: mov r8, rsi
    r8 = v4967;

    // 0x140c492dc: mov r10, rbx
    r10 = v4807;

    // 0x140c492df: mov r14, rbx
    r14 = v4807;

    // 0x140c492e2: sub r10, r15
    r10 = t15;

    // 0x140c492e5: sub r15, r12
    r15 = t16;

    // 0x140c4930f: mov rdx, r9
    rdx = v4914;

    // 0x140c49319: mov rcx, rdx
    rcx = v5084;

    // 0x140c49320: mov rsi, rdx
    rsi = v5084;

    // 0x140c4934d: mov r8, rcx
    r8 = v5159;

    // 0x140c49361: mov rdx, r9
    rdx = v4914;

    // 0x140c4936b: mov rcx, rdx
    rcx = v5185;

    // 0x140c49372: mov rsi, rdx
    rsi = v5185;

    // 0x140c493af: mov r12, r9
    r12 = v4914;

    // 0x140c493b9: mov rcx, r12
    rcx = v5280;

    // 0x140c493c0: mov r13, r12
    r13 = v5280;

    // 0x140c493d4: mov rsi, r9
    rsi = v4914;

    // 0x140c493de: mov rcx, rsi
    rcx = v5320;

    // 0x140c493e5: mov r8, rsi
    r8 = v5320;

    // 0x140c49430: mov rsi, r9
    rsi = v4914;

    // 0x140c4943a: mov rcx, rsi
    rcx = v5445;

    // 0x140c49441: mov r8, rsi
    r8 = v5445;

    // 0x140c49462: mov rbx, rcx
    rbx = v5494;

    // 0x140c49476: mov rsi, r9
    rsi = v4914;

    // 0x140c49480: mov rcx, rsi
    rcx = v5525;

    // 0x140c49487: mov r8, rsi
    r8 = v5525;

    // 0x140c494ff: mov r13, rax
    r13 = v5703;

    // 0x140c49502: imul r10, r12
    r10 = v5022;

    // 0x140c49506: add r10, r15
    r10 = t17;

    // 0x140c49516: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4084;

    // 0x140c4952d: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v5752;

    // 0x140c49542: mov rax, qword ptr [rbp - 0xb0]
    rax = v4321;

    // 0x140c49559: imul rsi, r12
    rsi = v5785;

    // 0x140c495bb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2904;

    // 0x140c495c6: add rax, rsi
    rax = v5896;

    // 0x140c495da: mov rax, qword ptr [rbp - 0x118]
    rax = v3140;

    // 0x140c495e1: mov rsi, rax
    rsi = v5931;

    // 0x140c495e4: xor rsi, rdx
    rsi = v5929;

    // 0x140c495eb: mov rcx, rsi
    rcx = v5942;

    // 0x140c495f2: mov r8, rsi
    r8 = v5942;

    // 0x140c4960a: mov rdx, r8
    rdx = v5982;

    // 0x140c4962f: mov r14, rdi
    r14 = v5904;

    // 0x140c49641: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3585;

    // 0x140c4964c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3479;

    // 0x140c49660: mov r15, qword ptr [rbp - 0x78]
    r15 = v3019;

    // 0x140c49664: mov r11, r15
    r11 = v6091;

    // 0x140c49667: xor r11, rdx
    r11 = v6089;

    // 0x140c4966e: mov rcx, r11
    rcx = v6102;

    // 0x140c49675: mov r10, r11
    r10 = v6102;

    // 0x140c49689: mov rbx, r15
    rbx = v6091;

    // 0x140c4968c: xor rbx, rsi
    rbx = v6131;

    // 0x140c49693: mov rcx, rbx
    rcx = v6142;

    // 0x140c4969a: mov r12, rbx
    r12 = v6142;

    // 0x140c496cc: mov r11, r15
    r11 = v6091;

    // 0x140c496cf: xor r11, rdx
    r11 = v6209;

    // 0x140c496d6: mov rcx, r11
    rcx = v6220;

    // 0x140c496dd: mov rbx, r11
    rbx = v6220;

    // 0x140c4971b: mov r11, r15
    r11 = v6091;

    // 0x140c4971e: xor r11, rsi
    r11 = v6307;

    // 0x140c49725: mov rcx, r11
    rcx = v6318;

    // 0x140c4972c: mov rbx, r11
    rbx = v6318;

    // 0x140c49759: mov rbx, rcx
    rbx = v6392;

    // 0x140c49766: mov r11, r15
    r11 = v6091;

    // 0x140c49769: xor r11, rsi
    r11 = v6396;

    // 0x140c49770: mov rcx, r11
    rcx = v6407;

    // 0x140c49777: mov r15, r11
    r15 = v6407;

    // 0x140c49798: mov rdx, r15
    rdx = v6465;

    // 0x140c4979b: sub rdx, r8
    rdx = v6483;

    // 0x140c497a8: xor rax, rsi
    rax = v6493;

    // 0x140c497af: mov rcx, rax
    rcx = v6502;

    // 0x140c497b6: mov r11, rax
    r11 = v6502;

    // 0x140c497dc: add rcx, r8
    rcx = v6276;

    // 0x140c497df: sub r11, rcx
    r11 = v6552;

    // 0x140c497ef: mov rax, qword ptr [rbp - 0x30]
    rax = v3950;

    // 0x140c497f7: add r8, rcx
    r8 = v6563;

    // 0x140c497fa: mov rax, qword ptr [rbp - 0x80]
    rax = v2835;

    // 0x140c497fe: mov r10, r14
    r10 = v6039;

    // 0x140c49812: sub rbx, r8
    rbx = v6625;

    // 0x140c49823: sub r14, r8
    r14 = v6639;

    // 0x140c49826: sub r14, rbx
    r14 = v6641;

    // 0x140c49833: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4914;

    // 0x140c49841: mov rcx, rsi
    rcx = v6668;

    // 0x140c49848: mov r15, rsi
    r15 = v6668;

    // 0x140c49867: mov rax, r13
    rax = v5717;

    // 0x140c49871: mov r12, r10
    r12 = v6605;

    // 0x140c49878: mov rsi, r15
    rsi = v6708;

    // 0x140c4987b: sub rsi, r8
    rsi = v6752;

    // 0x140c4987e: sub rsi, rbx
    rsi = v6754;

    // 0x140c49881: sub rsi, r14
    rsi = v6762;

    // 0x140c4988e: mov r13, qword ptr [rbp - 0x120]
    r13 = v2958;

    // 0x140c49895: mov r15, r13
    r15 = v6780;

    // 0x140c49898: xor r15, r10
    r15 = t18;

    // 0x140c4989b: imul r15, r10
    r15 = t19;

    // 0x140c4989f: mov rcx, r15
    rcx = v6791;

    // 0x140c498a2: shr rcx, 0x3c
    rcx = t20;

    // 0x140c498a6: mov rdx, r15
    rdx = v6791;

    // 0x140c498a9: shr rdx, 0x20
    rdx = t21;

    // 0x140c498ad: shr rdx, cl
    rdx = t22;

    // 0x140c498bd: xor rdx, r15
    rdx = t23;

    // 0x140c498c0: imul rdx, r10
    rdx = t24;

    // 0x140c498ce: mov r15, r13
    r15 = v6780;

    // 0x140c498d1: mov rdi, r13
    rdi = v6780;

    // 0x140c498d4: xor r15, rsi
    r15 = t25;

    // 0x140c498d7: imul r15, rsi
    r15 = t26;

    // 0x140c498db: mov rcx, r15
    rcx = v6854;

    // 0x140c498de: shr rcx, 0x3c
    rcx = t27;

    // 0x140c498e2: mov r10, r15
    r10 = v6854;

    // 0x140c498e5: shr r10, 0x20
    r10 = t28;

    // 0x140c498e9: shr r10, cl
    r10 = t29;

    // 0x140c498ec: xor r10, r15
    r10 = t30;

    // 0x140c498ef: imul r10, rsi
    r10 = t31;

    // 0x140c498f3: mov rax, qword ptr [rbp - 0x28]
    rax = v5371;

    // 0x140c49902: xor rdx, r10
    rdx = t32;

    // 0x140c49912: sete r13b
    r13 = t33;

    // 0x140c49924: mov rax, rdi
    rax = v6845;

    // 0x140c49927: mov rsi, rdi
    rsi = v6845;

    // 0x140c4992a: xor rsi, rdx
    rsi = t34;

    // 0x140c4992d: imul rsi, rdx
    rsi = t35;

    // 0x140c49931: mov rcx, rsi
    rcx = v6954;

    // 0x140c49934: shr rcx, 0x3c
    rcx = t36;

    // 0x140c49938: mov r15, rsi
    r15 = v6954;

    // 0x140c4993b: shr r15, 0x20
    r15 = t37;

    // 0x140c4993f: shr r15, cl
    r15 = t38;

    // 0x140c49942: xor r15, rsi
    r15 = t39;

    // 0x140c49945: imul r15, rdx
    r15 = t40;

    // 0x140c49949: xor r15, r10
    r15 = t41;

    // 0x140c49959: sete dl
    rdx = t42;

    // 0x140c49969: mov rsi, rax
    rsi = v6943;

    // 0x140c4996c: xor rsi, rdi
    rsi = t43;

    // 0x140c4996f: imul rsi, rdi
    rsi = t44;

    // 0x140c49973: mov rcx, rsi
    rcx = v7028;

    // 0x140c49976: shr rcx, 0x3c
    rcx = t45;

    // 0x140c4997a: mov r15, rsi
    r15 = v7028;

    // 0x140c4997d: shr r15, 0x20
    r15 = t46;

    // 0x140c49981: shr r15, cl
    r15 = t47;

    // 0x140c4998b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6020;

    // 0x140c4999d: mov rax, qword ptr [rbp - 0x98]
    rax = v5805;

    // 0x140c499a4: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5910;

    // 0x140c499af: xor r15, rsi
    r15 = t48;

    // 0x140c499b2: imul r15, rdi
    r15 = t49;

    // 0x140c499b6: xor r15, r10
    r15 = t50;

    // 0x140c499b9: mov eax, edx
    rax = t51;

    // 0x140c499bb: and al, r13b
    rax = t52;

    // 0x140c499cb: sete cl
    rcx = t53;

    // 0x140c499d4: and al, cl
    rax = t54;

    // 0x140c499e0: mov r15, qword ptr [rbp - 0x78]
    r15 = v3019;

    // 0x140c499e4: mov rsi, r15
    rsi = v7142;

    // 0x140c499e7: xor rsi, rdx
    rsi = v7140;

    // 0x140c499ee: mov rcx, rsi
    rcx = v7153;

    // 0x140c499f5: mov r10, rsi
    r10 = v7153;

    // 0x140c499ff: movzx r9d, al
    r9 = t55;

    // 0x140c49a03: or r9d, dword ptr [rbp - 0x10]
    r9 = t56;

    // 0x140c49a19: mov rax, r10
    rax = v7205;

    // 0x140c49a1c: sub rax, r8
    rax = v7223;

    // 0x140c49a1f: sub rax, rbx
    rax = v7225;

    // 0x140c49a22: sub rax, r14
    rax = v7233;

    // 0x140c49a25: sub rax, r11
    rax = v7241;

    // 0x140c49a35: add r8, qword ptr [rbp - 0x138]
    r8 = v2792;

    // 0x140c49a3c: add r8, rbx
    r8 = v7267;

    // 0x140c49a3f: add r8, r14
    r8 = v7275;

    // 0x140c49a42: add r8, r11
    r8 = v7283;

    // 0x140c49a59: mov r14, r9
    r14 = v7309;

    // 0x140c49a60: add rax, rcx
    rax = v7301;

    // 0x140c49a71: mov r9, qword ptr [rbp - 0x48]
    r9 = v2805;

    // 0x140c49a75: imul r11, r9
    r11 = t57;

    // 0x140c49a79: mov r10, qword ptr [rbp - 0x60]
    r10 = v2831;

    // 0x140c49a7d: sub r11, r10
    r11 = t58;

    // 0x140c49a80: mov r12, qword ptr [rbp - 0x40]
    r12 = v6071;

    // 0x140c49a88: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3304;

    // 0x140c49a8c: sub rsi, r11
    rsi = v7376;

    // 0x140c49a8f: lea rax, [rsi + r9]
    rax = t59;

    // 0x140c49a93: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6436;

    // 0x140c49a97: mov rdx, rbx
    rdx = v7388;

    // 0x140c49aaa: sub rax, rdx
    rax = v7386;

    // 0x140c49aad: sub rax, rcx
    rax = v7410;

    // 0x140c49ab0: lea rdi, [rsi + r15]
    rdi = v7378;

    // 0x140c49ab4: sub rdi, rdx
    rdi = v7426;

    // 0x140c49ab7: sub rdi, rcx
    rdi = v7428;

    // 0x140c49abf: mov r8, qword ptr [rbp - 0x18]
    r8 = v6728;

    // 0x140c49ac3: or r8, qword ptr [rbp - 0x28]
    r8 = v6896;

    // 0x140c49ac7: sub rax, rdi
    rax = v7418;

    // 0x140c49ad8: imul r8, r9
    r8 = t60;

    // 0x140c49adc: add r8, rsi
    r8 = t61;

    // 0x140c49adf: sub r8, rdx
    r8 = v7475;

    // 0x140c49ae2: add r11, r10
    r11 = v7360;

    // 0x140c49ae5: add r11, rdx
    r11 = v7491;

    // 0x140c49ae8: sub r8, rcx
    r8 = v7483;

    // 0x140c49aeb: add r11, rcx
    r11 = v7499;

    // 0x140c49aee: sub r8, rdi
    r8 = v7507;

    // 0x140c49af1: add r11, rdi
    r11 = v7515;

    // 0x140c49af4: sub r8, rax
    r8 = v7523;

    // 0x140c49af7: add r11, rax
    r11 = v7531;

    // 0x140c49afe: add r11, r8
    r11 = v7547;

    // 0x140c49b08: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3114;

    // 0x140c49b19: sub rdx, rdi
    rdx = v7589;

    // 0x140c49b1c: mov r10, qword ptr [rbp - 0x128]
    r10 = v3264;

    // 0x140c49b23: lea rax, [r10 + rdi]
    rax = v7599;

    // 0x140c49b2c: mov r8, rdi
    r8 = v7610;

    // 0x140c49b56: imul r15, rax
    r15 = v7601;

    // 0x140c49b5a: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3244;

    // 0x140c49b64: mov r11, qword ptr [rbp - 0x50]
    r11 = v2818;

    // 0x140c49b68: sub r11, r13
    r11 = t62;

    // 0x140c49b7c: add r11, rax
    r11 = t63;

    // 0x140c49b7f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4132;

    // 0x140c49b86: mov rax, r14
    rax = v7741;

    // 0x140c49b9e: sub rcx, r14
    rcx = v7762;

    // 0x140c49ba4: mov rdx, rcx
    rdx = v7772;

    // 0x140c49ba7: or r12, rbx
    r12 = v7388;

    // 0x140c49bb2: mov rcx, r14
    rcx = v7741;

    // 0x140c49bce: mov rax, r14
    rax = v7741;

    // 0x140c49be5: mov r8, r14
    r8 = v7741;

    // 0x140c49be8: xor r8, rsi
    r8 = v7891;

    // 0x140c49bef: mov rcx, r8
    rcx = v7902;

    // 0x140c49bf6: mov rdi, r8
    rdi = v7902;

    // 0x140c49c0d: mov rbx, r14
    rbx = v7741;

    // 0x140c49c10: xor rbx, r9
    rbx = v7938;

    // 0x140c49c17: mov rcx, rbx
    rcx = v7949;

    // 0x140c49c1e: mov r8, rbx
    r8 = v7949;

    // 0x140c49c25: shr r8, cl
    r8 = v7964;

    // 0x140c49c40: mov r9, r14
    r9 = v7741;

    // 0x140c49c43: xor r9, rsi
    r9 = v8000;

    // 0x140c49c4a: mov rcx, r9
    rcx = v8011;

    // 0x140c49c51: mov rbx, r9
    rbx = v8011;

    // 0x140c49c82: mov rbx, r14
    rbx = v7741;

    // 0x140c49c85: lea rsi, [r10 + r14]
    rsi = v7599;

    // 0x140c49c93: xor rbx, r9
    rbx = v8087;

    // 0x140c49c9a: mov rcx, rbx
    rcx = v8096;

    // 0x140c49c9d: mov r14, rbx
    r14 = v8096;

    // 0x140c49cd5: imul r14, rsi
    r14 = v8085;

    // 0x140c49ce3: mov rax, r14
    rax = v8206;

    // 0x140c49ce6: sub rax, r12
    rax = v8214;

    // 0x140c49ce9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3950;

    // 0x140c49cf1: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4914;

    // 0x140c49cfc: sub rcx, r12
    rcx = v8232;

    // 0x140c49d02: sub rcx, rax
    rcx = v8242;

    // 0x140c49d05: sub r11, r12
    r11 = v7733;

    // 0x140c49d08: sub r11, rax
    r11 = v8258;

    // 0x140c49d1f: add r12, rsi
    r12 = v8276;

    // 0x140c49d22: add r12, rax
    r12 = v8226;

    // 0x140c49d25: mov r10, qword ptr [rbp - 0x20]
    r10 = v6607;

    // 0x140c49d2d: sub r11, rcx
    r11 = v8266;

    // 0x140c49d30: add r12, rcx
    r12 = v8313;

    // 0x140c49d33: mov r9, qword ptr [rbp - 0x28]
    r9 = v6896;

    // 0x140c49d37: mov rbx, r9
    rbx = v8333;

    // 0x140c49d3a: mov r13, qword ptr [rbp - 0x10]
    r13 = v7309;

    // 0x140c49d3e: or rbx, r13
    rbx = v8337;

    // 0x140c49d41: mov r8, qword ptr [rbp - 0x18]
    r8 = v6728;

    // 0x140c49d45: mov rax, r8
    rax = v8346;

    // 0x140c49d48: or rax, rbx
    rax = v8339;

    // 0x140c49d53: add r12, r11
    r12 = v8368;

    // 0x140c49d5d: mov rcx, rdi
    rcx = v8230;

    // 0x140c49d60: mov rax, rdi
    rax = v8230;

    // 0x140c49d63: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2831;

    // 0x140c49d7c: mov r11, rcx
    r11 = v8391;

    // 0x140c49d7f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3304;

    // 0x140c49d83: sub rcx, rax
    rcx = v8417;

    // 0x140c49d89: mov rsi, rcx
    rsi = v8419;

    // 0x140c49da1: sub rcx, r15
    rcx = v8443;

    // 0x140c49da4: add r15, rax
    r15 = v8405;

    // 0x140c49dab: add r15, rcx
    r15 = v8471;

    // 0x140c49dae: mov rax, rdi
    rax = v8395;

    // 0x140c49db1: add rax, r15
    rax = v8483;

    // 0x140c49dbb: add r15, rax
    r15 = v8485;

    // 0x140c49dbe: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3369;

    // 0x140c49dc5: mov r12, qword ptr [rbp - 0x38]
    r12 = v6436;

    // 0x140c49dc9: or rax, r12
    rax = v8513;

    // 0x140c49dd3: or rax, qword ptr [rbp - 0x188]
    rax = v8524;

    // 0x140c49dda: mov rcx, rbx
    rcx = v8339;

    // 0x140c49ddd: or rcx, r10
    rcx = v8311;

    // 0x140c49de4: or rax, rdx
    rax = v8531;

    // 0x140c49de7: or rax, r8
    rax = v8558;

    // 0x140c49dea: or rax, rcx
    rax = v8565;

    // 0x140c49ded: mov rcx, rax
    rcx = v8572;

    // 0x140c49dfa: imul rax, rcx
    rax = v8581;

    // 0x140c49e0b: imul rcx, qword ptr [rbp - 0x120]
    rcx = v2958;

    // 0x140c49e21: mov rax, qword ptr [rbp - 0x68]
    rax = v2993;

    // 0x140c49e2d: add rcx, rax
    rcx = v8614;

    // 0x140c49e37: mov rax, qword ptr [rbp - 0x190]
    rax = v3928;

    // 0x140c49e52: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4582;

    // 0x140c49e67: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3019;

    // 0x140c49e6f: mov rax, qword ptr [rbp - 0xf0]
    rax = v4209;

    // 0x140c49e7a: sub r13, r11
    r13 = v8687;

    // 0x140c49e8b: mov rax, rcx
    rax = v8685;

    // 0x140c49e8e: mov r10, rcx
    r10 = v8685;

    // 0x140c49e91: xor rax, r8
    rax = v8707;

    // 0x140c49e98: mov rcx, rax
    rcx = v8720;

    // 0x140c49e9f: mov rdx, rax
    rdx = v8720;

    // 0x140c49ea9: add rsi, r13
    rsi = v8703;

    // 0x140c49eac: sub rdi, rsi
    rdi = v8677;

    // 0x140c49eb5: mov rax, r10
    rax = v8711;

    // 0x140c49ec2: xor rax, rsi
    rax = v8778;

    // 0x140c49ec9: mov rcx, rax
    rcx = v8787;

    // 0x140c49ed0: mov rdx, rax
    rdx = v8787;

    // 0x140c49ee2: mov rax, r10
    rax = v8711;

    // 0x140c49ee5: mov r10, qword ptr [rbp - 0x128]
    r10 = v3264;

    // 0x140c49eec: add r10, rax
    r10 = v8836;

    // 0x140c49f01: or rcx, rax
    rcx = v8868;

    // 0x140c49f0e: imul rax, rcx
    rax = v8877;

    // 0x140c49f17: sub rax, r11
    rax = v8879;

    // 0x140c49f1a: sub rax, rdi
    rax = v8887;

    // 0x140c49f1d: sub rax, r13
    rax = v8895;

    // 0x140c49f20: add r13, r11
    r13 = v8693;

    // 0x140c49f23: add r13, rdi
    r13 = v8883;

    // 0x140c49f2b: add r13, rax
    r13 = v8927;

    // 0x140c49f2e: mov rax, qword ptr [rbp - 0x130]
    rax = v2833;

    // 0x140c49f35: mov rsi, rax
    rsi = v8939;

    // 0x140c49f38: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4209;

    // 0x140c49f3f: sub rsi, rdx
    rsi = v8941;

    // 0x140c49f42: or r9, r12
    r9 = v8659;

    // 0x140c49f45: mov r11, qword ptr [rbp - 0x40]
    r11 = v6071;

    // 0x140c49f49: or r9, r11
    r9 = v8953;

    // 0x140c49f4c: imul r9, rsi
    r9 = v8945;

    // 0x140c49f50: mov r12, rdx
    r12 = v8943;

    // 0x140c49f53: sub r12, rax
    r12 = t64;

    // 0x140c49f56: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3950;

    // 0x140c49f5e: mov rax, rsi
    rax = v8945;

    // 0x140c49f64: add rax, r12
    rax = v8985;

    // 0x140c49f6b: lea rcx, [r9 + rdx]
    rcx = v8969;

    // 0x140c49f6f: add rcx, rax
    rcx = v9011;

    // 0x140c49f72: add rax, r9
    rax = v8969;

    // 0x140c49f75: add rdx, rax
    rdx = v9021;

    // 0x140c49f78: mov r8, rdx
    r8 = v9029;

    // 0x140c49f85: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4914;

    // 0x140c49f90: sub rdi, r8
    rdi = t65;

    // 0x140c49f93: sub rdx, r8
    rdx = t66;

    // 0x140c49f96: sub rsi, rax
    rsi = t67;

    // 0x140c49f99: mov r8, qword ptr [rbp - 0x20]
    r8 = v6607;

    // 0x140c49fa1: add rcx, rdi
    rcx = v9013;

    // 0x140c49fa4: sub rdx, rdi
    rdx = v9055;

    // 0x140c49fa7: sub rsi, rdi
    rsi = v9063;

    // 0x140c49faa: mov r9, qword ptr [rbp - 0x18]
    r9 = v6728;

    // 0x140c49fb2: add rcx, rdx
    rcx = v9077;

    // 0x140c49fb5: sub rsi, rdx
    rsi = v9093;

    // 0x140c49fbc: add rsi, rcx
    rsi = v9107;

    // 0x140c49fe6: sub r10, rbx
    r10 = v8838;

    // 0x140c49fe9: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7696;

    // 0x140c49ff3: mov rcx, r10
    rcx = v9176;

    // 0x140c49ff6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3283;

    // 0x140c49ffd: sub rax, rbx
    rax = v9186;

    // 0x140c4a000: sub rax, rdx
    rax = t68;

    // 0x140c4a003: sub r14, rbx
    r14 = v8206;

    // 0x140c4a006: add rbx, qword ptr [rbp - 0xa8]
    rbx = v8276;

    // 0x140c4a00d: mov r10, qword ptr [rbp - 0x30]
    r10 = v3950;

    // 0x140c4a015: sub rcx, r14
    rcx = v9184;

    // 0x140c4a018: sub rax, r14
    rax = v9196;

    // 0x140c4a01b: add rbx, r14
    rbx = v9222;

    // 0x140c4a022: sub rax, rcx
    rax = v9234;

    // 0x140c4a025: add rbx, rcx
    rbx = v9250;

    // 0x140c4a02d: add rbx, rax
    rbx = v9270;

    // 0x140c4a030: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3140;

    // 0x140c4a057: add rax, rdi
    rax = v9282;

    // 0x140c4a068: add rdx, rcx
    rdx = v9296;

    // 0x140c4a06b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6436;

    // 0x140c4a073: add rax, rdx
    rax = v9324;

    // 0x140c4a076: sub rcx, rdx
    rcx = v9296;

    // 0x140c4a079: mov rdx, rcx
    rdx = v9336;

    // 0x140c4a080: add rax, rdx
    rax = v9346;

    // 0x140c4a083: add rdx, rdi
    rdx = v9282;

    // 0x140c4a086: add rcx, qword ptr [rbp - 0x1c8]
    rcx = v3032;

    // 0x140c4a08d: sub rcx, rdx
    rcx = v9366;

    // 0x140c4a090: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8540;

    // 0x140c4a094: or rdx, r9
    rdx = v9101;

    // 0x140c4a09b: add rcx, rax
    rcx = v9350;

    // 0x140c4a0a0: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5574;

    // 0x140c4a0b1: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5421;

    // 0x140c4a0c6: mov dl, byte ptr [rbp - 1]
    rdx = t69;

    // 0x140c4a0c9: and dl, byte ptr [rbp - 0x88]
    rdx = t70;

    // 0x140c4a0cf: and dl, byte ptr [rbp - 2]
    rdx = t71;

    // 0x140c4a0d2: or al, dl
    rax = t72;

    // 0x140c4a0d4: movzx eax, al
    rax = t73;

    // 0x140c4a0d7: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2904;

    // 0x140c4a0e1: or rax, qword ptr [rbp - 0x1d0]
    rax = v2863;

    // 0x140c4a0ef: or rax, rdx
    rax = v9475;

    // 0x140c4a0f2: or rax, rdi
    rax = v9484;

    // 0x140c4a0fe: mov r14, qword ptr [rbp - 0x180]
    r14 = v5159;

    // 0x140c4a10f: or r14, rax
    r14 = v9491;

    // 0x140c4a11c: imul rdi, r14
    rdi = v9530;

    // 0x140c4a12a: mov rax, r14
    rax = v9523;

    // 0x140c4a12d: mul rdx
    rax = v9536;

    // 0x140c4a130: add rdx, rdi
    rdx = v9532;

    // 0x140c4a14d: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3058;

    // 0x140c4a158: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v3045;

    // 0x140c4a166: add rdx, r8
    rdx = v9581;

    // 0x140c4a169: add rdx, rdi
    rdx = v9575;

    // 0x140c4a16c: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2833;

    // 0x140c4a173: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3071;

    // 0x140c4a17a: sub rdi, r8
    rdi = t74;

    // 0x140c4a17d: add rdi, r12
    rdi = v9610;

    // 0x140c4a183: mov r12, qword ptr [rbp - 0x158]
    r12 = v6374;

    // 0x140c4a191: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x140c4a198: mov r10, qword ptr [rbp - 0x58]
    r10 = v7333;

    // 0x140c4a1a0: mov r10, qword ptr [rbp - 0x150]
    r10 = v7559;

    // 0x140c4a1ac: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8372;

    // 0x140c4a1bd: mov r10, qword ptr [rbp - 0x70]
    r10 = v8597;

    // 0x140c4a1c6: mov r10, qword ptr [rbp - 0x68]
    r10 = v8624;

    // 0x140c4a20d: mov r13, qword ptr [rbp - 0x30]
    r13 = v3950;

    // 0x140c4a214: imul r9, rdi
    r9 = v9618;

    // 0x140c4a218: mov rax, r8
    rax = v9608;

    // 0x140c4a21b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7061;

    // 0x140c4a222: sub rcx, r8
    rcx = t75;

    // 0x140c4a225: sub rcx, r9
    rcx = t76;

    // 0x140c4a228: mov r15, qword ptr [rbp - 0x20]
    r15 = v6607;

    // 0x140c4a230: add rcx, r9
    rcx = v9804;

    // 0x140c4a233: add rax, rcx
    rax = t77;

    // 0x140c4a236: neg rcx
    rcx = t78;

    // 0x140c4a23e: add rcx, rax
    rcx = v9842;

    // 0x140c4a253: imul rcx, r14
    rcx = v9881;

    // 0x140c4a261: mov rax, r14
    rax = v9523;

    // 0x140c4a264: mul rdx
    rax = v9887;

    // 0x140c4a267: add rdx, rcx
    rdx = v9883;

    // 0x140c4a284: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3097;

    // 0x140c4a28f: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v3084;

    // 0x140c4a29d: add rdx, rsi
    rdx = v9932;

    // 0x140c4a2a0: add rdx, rcx
    rdx = v9926;

    // 0x140c4a2b3: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5982;

    // 0x140c4a2ba: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6465;

    // 0x140c4a2d1: mov r9, r11
    r9 = v9322;

    // 0x140c4a2d8: lea rdx, [r8 + rax]
    rdx = v9979;

    // 0x140c4a2dc: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2792;

    // 0x140c4a2f3: mov r14, qword ptr [rbp - 0x18]
    r14 = v6728;

    // 0x140c4a2fb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6708;

    // 0x140c4a305: sub rsi, rcx
    rsi = v10037;

    // 0x140c4a308: mov r10, rsi
    r10 = v10045;

    // 0x140c4a318: mov r10, qword ptr [rbp - 0x98]
    r10 = v7205;

    // 0x140c4a322: mov r11, qword ptr [rbp - 0x28]
    r11 = v6896;

    // 0x140c4a32a: sub r10, rcx
    r10 = v10067;

    // 0x140c4a32d: sub r10, rsi
    r10 = v10081;

    // 0x140c4a340: add r8, rax
    r8 = v10107;

    // 0x140c4a343: add r8, rcx
    r8 = v10115;

    // 0x140c4a346: add r8, rsi
    r8 = v10123;

    // 0x140c4a356: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7309;

    // 0x140c4a35e: add rax, rdx
    rax = v10141;

    // 0x140c4a388: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6071;

    // 0x140c4a3a8: lea rdx, [rcx + rdi]
    rdx = v10209;

    // 0x140c4a3b0: sub rcx, rdx
    rcx = v10205;

    // 0x140c4a3b3: mov rsi, rcx
    rsi = v10217;

    // 0x140c4a3ba: sub rcx, rsi
    rcx = v10217;

    // 0x140c4a3c7: add r8, rcx
    r8 = v10239;

    // 0x140c4a3ce: sub rcx, r8
    rcx = v10231;

    // 0x140c4a3db: add r9, rcx
    r9 = v10261;

    // 0x140c4a3e2: sub rcx, r9
    rcx = v10253;

    // 0x140c4a3ef: add r10, rcx
    r10 = v10283;

    // 0x140c4a3f6: sub rcx, r10
    rcx = v10275;

    // 0x140c4a3f9: add rcx, rdi
    rcx = v10209;

    // 0x140c4a400: add rax, qword ptr [rbp - 0x140]
    rax = v3006;

    // 0x140c4a407: add rax, rdx
    rax = v10317;

    // 0x140c4a40a: add rax, rsi
    rax = v10325;

    // 0x140c4a40d: add rax, r8
    rax = v10333;

    // 0x140c4a410: add rax, r9
    rax = v10341;

    // 0x140c4a413: add rax, r10
    rax = v10349;

    // 0x140c4a416: add rax, rcx
    rax = v10357;

    // 0x140c4a431: pop rbp
    rbp = v2057;

    // 0x1403f5b21: mov rsp, r12
    rsp = v9642;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9657;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9670;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8505;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9694;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8931;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9127;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9274;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9395;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9862;

    // 0x14027bf40: mov rax, rcx
    rax = v10417;

    // 0x14038d0ae: pop rax
    rax = v10495;

    // 0x14038d0c9: pop rax
    rax = v10737;

    // 0x14038d18b: pop rbx
    rbx = v10467;

    // 0x14038d18c: pop rax
    rax = v10784;

    // 0x1401dca1f: mov rax, qword ptr [r12]
    rax = v11133;

    // 0x140ce908c: mov rbp, rsp
    rbp = v11239;

    // 0x140ce9096: mov rax, qword ptr [r12]
    rax = v11166;

    // 0x140ce90a1: mov rax, qword ptr [r12 + 0x48]
    rax = v10427;

    // 0x140ce90aa: mov rdi, qword ptr [r12 + 0x100]
    rdi = v10453;

    // 0x140ce90b2: add rax, rdi
    rax = v11274;

    // 0x140ce90bc: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v11200;

    // 0x140ce911a: add rdi, qword ptr [r12 + 0x198]
    rdi = v11185;

    // 0x140ce9130: mov rsi, qword ptr [r12 + 8]
    rsi = v10417;

    // 0x140ce9139: mov rsi, qword ptr [r12 + 0x50]
    rsi = v10429;

    // 0x140ce9142: mov rsi, qword ptr [r12 + 0x88]
    rsi = v10437;

    // 0x140ce914e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v10771;

    // 0x140ce915a: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v10846;

    // 0x140ce9169: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v10862;

    // 0x140ce9178: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v10451;

    // 0x140ce9187: mov rdi, qword ptr [r12 + 0x120]
    rdi = v10459;

    // 0x140ce91b1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10473;

    // 0x140ce91fb: mov r12, r8
    r12 = v11612;

    // 0x140ce920c: mov r11, r8
    r11 = v11639;

    // 0x140ce920f: xor r11, r9
    r11 = v11641;

    // 0x140ce9216: mov rcx, r11
    rcx = v11652;

    // 0x140ce921d: mov r10, r11
    r10 = v11652;

    // 0x140ce9245: mov r9, r8
    r9 = v11639;

    // 0x140ce9248: xor r9, rax
    r9 = v11702;

    // 0x140ce924f: mov rcx, r9
    rcx = v11713;

    // 0x140ce9256: mov r11, r9
    r11 = v11713;

    // 0x140ce9281: mov r11, r8
    r11 = v11639;

    // 0x140ce9284: xor r11, r9
    r11 = v11769;

    // 0x140ce928b: mov rcx, r11
    rcx = v11780;

    // 0x140ce9292: mov rbx, r11
    rbx = v11780;

    // 0x140ce92cc: mov r9, r8
    r9 = v11639;

    // 0x140ce92cf: xor r9, rax
    r9 = v11863;

    // 0x140ce92d6: mov rcx, r9
    rcx = v11874;

    // 0x140ce92dd: mov r11, r9
    r11 = v11874;

    // 0x140ce9327: mov rbx, r12
    rbx = v11637;

    // 0x140ce9331: sub rax, rdx
    rax = v11989;

    // 0x140ce9345: mov r11, rsi
    r11 = v11610;

    // 0x140ce9348: lea rax, [rdx + rsi]
    rax = v11610;

    // 0x140ce934c: add rax, rcx
    rax = v12021;

    // 0x140ce9374: sub r9, rdx
    r9 = v12063;

    // 0x140ce9377: sub r9, rcx
    r9 = v12082;

    // 0x140ce937e: mov r12, qword ptr [r9 + rax]
    r12 = v8276;

    // 0x140ce93ac: mov rax, qword ptr [rbp - 0x40]
    rax = v11476;

    // 0x140ce93c9: mov r9, r12
    r9 = v12102;

    // 0x140ce93cc: xor r9, r14
    r9 = v12174;

    // 0x140ce93d3: mov rcx, r9
    rcx = v12185;

    // 0x140ce93da: mov rdx, r9
    rdx = v12185;

    // 0x140ce9402: mov r9, r12
    r9 = v12102;

    // 0x140ce9405: xor r9, rax
    r9 = v12235;

    // 0x140ce940c: mov rcx, r9
    rcx = v12246;

    // 0x140ce9413: mov r14, r9
    r14 = v12246;

    // 0x140ce942f: add rsi, rdi
    rsi = v12290;

    // 0x140ce9435: mov r13, rdx
    r13 = v12231;

    // 0x140ce945b: mov rax, r12
    rax = v12102;

    // 0x140ce945e: xor rax, r9
    rax = v12338;

    // 0x140ce9465: mov rcx, rax
    rcx = v12349;

    // 0x140ce946c: mov r14, rax
    r14 = v12349;

    // 0x140ce94a0: or rax, rdx
    rax = v12318;

    // 0x140ce94b1: mov rdx, r12
    rdx = v12102;

    // 0x140ce94b4: xor rdx, rax
    rdx = v12452;

    // 0x140ce94bb: mov rcx, rdx
    rcx = v12463;

    // 0x140ce94c2: mov r9, rdx
    r9 = v12463;

    // 0x140ce94fa: mov rcx, rax
    rcx = v12544;

    // 0x140ce9505: sub r11, rdi
    r11 = v12564;

    // 0x140ce9515: imul rbx, rcx
    rbx = v12216;

    // 0x140ce951c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12063;

    // 0x140ce9520: sub rcx, rdi
    rcx = v12602;

    // 0x140ce9523: mov r13, qword ptr [rbp - 0x50]
    r13 = v11357;

    // 0x140ce952b: add rsi, rax
    rsi = v12292;

    // 0x140ce9532: sub rcx, rax
    rcx = v12604;

    // 0x140ce9535: mov rdi, rcx
    rdi = v12637;

    // 0x140ce9580: xor r8, rax
    r8 = v12701;

    // 0x140ce9587: mov rcx, r8
    rcx = v12710;

    // 0x140ce958e: mov rsi, r8
    rsi = v12710;

    // 0x140ce959c: add r11, rdx
    r11 = v12693;

    // 0x140ce95c0: mov r8, r12
    r8 = v12102;

    // 0x140ce95c3: xor r8, rsi
    r8 = v12779;

    // 0x140ce95ca: mov rcx, r8
    rcx = v12790;

    // 0x140ce95d1: mov rdx, r8
    rdx = v12790;

    // 0x140ce95e8: mov r10, r12
    r10 = v12102;

    // 0x140ce95eb: xor r10, r9
    r10 = v12826;

    // 0x140ce95f2: mov rcx, r10
    rcx = v12837;

    // 0x140ce95f9: mov r8, r10
    r8 = v12837;

    // 0x140ce961b: mov r9, r12
    r9 = v12102;

    // 0x140ce961e: xor r9, rsi
    r9 = v12888;

    // 0x140ce9625: mov rcx, r9
    rcx = v12899;

    // 0x140ce962c: mov r10, r9
    r10 = v12899;

    // 0x140ce967a: mov r8, r12
    r8 = v12102;

    // 0x140ce967d: xor r8, rsi
    r8 = v12999;

    // 0x140ce9684: mov rcx, r8
    rcx = v13010;

    // 0x140ce968b: mov r9, r8
    r9 = v13010;

    // 0x140ce96b6: mov rdi, rcx
    rdi = v13071;

    // 0x140ce96c7: mov r8, r12
    r8 = v12102;

    // 0x140ce96d1: xor r8, rsi
    r8 = v13091;

    // 0x140ce96d8: mov rcx, r8
    rcx = v13113;

    // 0x140ce96df: mov r10, r8
    r10 = v13113;

    // 0x140ce96fa: mov rcx, r10
    rcx = v13153;

    // 0x140ce96fd: sub rcx, rax
    rcx = v13171;

    // 0x140ce971b: xor r12, rdi
    r12 = v13195;

    // 0x140ce9722: mov rcx, r12
    rcx = v13204;

    // 0x140ce9729: mov rsi, r12
    rsi = v13204;

    // 0x140ce9733: add r8, rax
    r8 = v12979;

    // 0x140ce974b: mov rbx, r15
    rbx = v11308;

    // 0x140ce975f: sub rdx, r8
    rdx = v13292;

    // 0x140ce9766: sub rsi, r8
    rsi = v13252;

    // 0x140ce9769: sub rsi, rdx
    rsi = v13306;

    // 0x140ce9776: mov r12, qword ptr [rbp - 0x18]
    r12 = v11463;

    // 0x140ce977a: mov r9, r12
    r9 = v13324;

    // 0x140ce977d: xor r9, rdi
    r9 = t79;

    // 0x140ce9780: imul r9, rdi
    r9 = t80;

    // 0x140ce9784: mov rcx, r9
    rcx = v13335;

    // 0x140ce9787: shr rcx, 0x3c
    rcx = t81;

    // 0x140ce978b: mov r10, r9
    r10 = v13335;

    // 0x140ce978e: shr r10, 0x20
    r10 = t82;

    // 0x140ce9792: shr r10, cl
    r10 = t83;

    // 0x140ce97a2: xor r10, r9
    r10 = t84;

    // 0x140ce97a5: imul r10, rdi
    r10 = t85;

    // 0x140ce97b3: mov rdi, r12
    rdi = v13324;

    // 0x140ce97b6: xor rdi, rsi
    rdi = t86;

    // 0x140ce97b9: imul rdi, rsi
    rdi = t87;

    // 0x140ce97bd: mov rcx, rdi
    rcx = v13396;

    // 0x140ce97c0: shr rcx, 0x3c
    rcx = t88;

    // 0x140ce97c4: mov r9, rdi
    r9 = v13396;

    // 0x140ce97c7: shr r9, 0x20
    r9 = t89;

    // 0x140ce97cb: shr r9, cl
    r9 = t90;

    // 0x140ce97ce: xor r9, rdi
    r9 = t91;

    // 0x140ce97d1: imul r9, rsi
    r9 = t92;

    // 0x140ce97d5: xor r10, r9
    r10 = t93;

    // 0x140ce97e2: mov rdi, r12
    rdi = v13324;

    // 0x140ce97e5: xor rdi, rsi
    rdi = t94;

    // 0x140ce97e8: imul rdi, rsi
    rdi = t95;

    // 0x140ce97ec: mov rcx, rdi
    rcx = v13454;

    // 0x140ce97ef: shr rcx, 0x3c
    rcx = t96;

    // 0x140ce97f3: mov r14, rdi
    r14 = v13454;

    // 0x140ce97f6: shr r14, 0x20
    r14 = t97;

    // 0x140ce97fa: shr r14, cl
    r14 = t98;

    // 0x140ce9807: xor rcx, r10
    rcx = t99;

    // 0x140ce980a: xor r14, rdi
    r14 = t100;

    // 0x140ce980d: imul r14, rsi
    r14 = t101;

    // 0x140ce9811: xor r14, r9
    r14 = t102;

    // 0x140ce981e: xor r10, r14
    r10 = t103;

    // 0x140ce9821: or r10, rcx
    r10 = t104;

    // 0x140ce982e: mov rdi, r12
    rdi = v13324;

    // 0x140ce9831: xor rdi, rsi
    rdi = t105;

    // 0x140ce9834: imul rdi, rsi
    rdi = t106;

    // 0x140ce9838: mov rcx, rdi
    rcx = v13537;

    // 0x140ce983b: shr rcx, 0x3c
    rcx = t107;

    // 0x140ce983f: mov r14, rdi
    r14 = v13537;

    // 0x140ce9842: shr r14, 0x20
    r14 = t108;

    // 0x140ce9846: shr r14, cl
    r14 = t109;

    // 0x140ce9849: xor r14, rdi
    r14 = t110;

    // 0x140ce984c: imul r14, rsi
    r14 = t111;

    // 0x140ce9850: xor r14, r9
    r14 = t112;

    // 0x140ce985d: xor rcx, r14
    rcx = t113;

    // 0x140ce9860: mov r14, rbx
    r14 = v13272;

    // 0x140ce9872: mov rax, qword ptr [rbp - 0x48]
    rax = v12544;

    // 0x140ce9885: or rcx, r10
    rcx = t114;

    // 0x140ce9888: sete al
    rax = t115;

    // 0x140ce988b: setne sil
    rsi = t116;

    // 0x140ce989d: mov r10, r12
    r10 = v13324;

    // 0x140ce98a0: xor r10, rsi
    r10 = t117;

    // 0x140ce98a3: imul r10, rsi
    r10 = t118;

    // 0x140ce98a7: mov rcx, r10
    rcx = v13690;

    // 0x140ce98aa: shr rcx, 0x3c
    rcx = t119;

    // 0x140ce98ae: mov rdi, r10
    rdi = v13690;

    // 0x140ce98b1: shr rdi, 0x20
    rdi = t120;

    // 0x140ce98b5: shr rdi, cl
    rdi = t121;

    // 0x140ce98b8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12618;

    // 0x140ce98bc: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12964;

    // 0x140ce98cb: xor rdi, r10
    rdi = t122;

    // 0x140ce98ce: imul rdi, rsi
    rdi = t123;

    // 0x140ce98d2: xor rdi, r9
    rdi = t124;

    // 0x140ce98d5: sub rdi, r8
    rdi = v13763;

    // 0x140ce98d8: sub rdi, rdx
    rdi = v13770;

    // 0x140ce98db: sub rdi, r15
    rdi = v13778;

    // 0x140ce98e8: add rsi, rdi
    rsi = t125;

    // 0x140ce98fb: add rcx, rsi
    rcx = v13804;

    // 0x140ce9908: sub r13, rcx
    r13 = v13831;

    // 0x140ce990b: mov r12, qword ptr [rbp - 0x38]
    r12 = v11450;

    // 0x140ce990f: mov rdi, r12
    rdi = v13841;

    // 0x140ce991c: xor rdi, rax
    rdi = t126;

    // 0x140ce991f: imul rdi, rax
    rdi = t127;

    // 0x140ce9923: mov rcx, rdi
    rcx = v13854;

    // 0x140ce9926: shr rcx, 0x3c
    rcx = t128;

    // 0x140ce992a: mov r9, rdi
    r9 = v13854;

    // 0x140ce992d: shr r9, 0x20
    r9 = t129;

    // 0x140ce9931: shr r9, cl
    r9 = t130;

    // 0x140ce9934: xor r9, rdi
    r9 = t131;

    // 0x140ce9941: mov r11, r12
    r11 = v13841;

    // 0x140ce9944: xor r11, r10
    r11 = t132;

    // 0x140ce9947: imul r11, r10
    r11 = t133;

    // 0x140ce994b: mov rcx, r11
    rcx = v13901;

    // 0x140ce994e: shr rcx, 0x3c
    rcx = t134;

    // 0x140ce9952: mov rdi, r11
    rdi = v13901;

    // 0x140ce9955: shr rdi, 0x20
    rdi = t135;

    // 0x140ce9959: shr rdi, cl
    rdi = t136;

    // 0x140ce995c: imul r9, rax
    r9 = t137;

    // 0x140ce9960: xor rdi, r11
    rdi = t138;

    // 0x140ce9963: imul rdi, r10
    rdi = t139;

    // 0x140ce9967: xor r9, rdi
    r9 = t140;

    // 0x140ce9974: mov r11, r12
    r11 = v13841;

    // 0x140ce9977: xor r11, r10
    r11 = t141;

    // 0x140ce997a: imul r11, r10
    r11 = t142;

    // 0x140ce997e: mov rcx, r11
    rcx = v13963;

    // 0x140ce9981: shr rcx, 0x3c
    rcx = t143;

    // 0x140ce9985: mov rbx, r11
    rbx = v13963;

    // 0x140ce9988: shr rbx, 0x20
    rbx = t144;

    // 0x140ce998c: shr rbx, cl
    rbx = t145;

    // 0x140ce9999: xor rcx, r9
    rcx = t146;

    // 0x140ce999c: xor rbx, r11
    rbx = t147;

    // 0x140ce999f: imul rbx, r10
    rbx = t148;

    // 0x140ce99a3: xor rbx, rdi
    rbx = t149;

    // 0x140ce99b0: xor r10, rbx
    r10 = t150;

    // 0x140ce99b3: or r10, rcx
    r10 = t151;

    // 0x140ce99c0: mov r11, r12
    r11 = v13841;

    // 0x140ce99c3: xor r11, r9
    r11 = t152;

    // 0x140ce99c6: imul r11, r9
    r11 = t153;

    // 0x140ce99ca: mov rcx, r11
    rcx = v14046;

    // 0x140ce99cd: shr rcx, 0x3c
    rcx = t154;

    // 0x140ce99d1: mov rbx, r11
    rbx = v14046;

    // 0x140ce99d4: shr rbx, 0x20
    rbx = t155;

    // 0x140ce99d8: shr rbx, cl
    rbx = t156;

    // 0x140ce99db: xor rbx, r11
    rbx = t157;

    // 0x140ce99de: imul rbx, r9
    rbx = t158;

    // 0x140ce99e2: xor rbx, rdi
    rbx = t159;

    // 0x140ce99ef: xor rcx, rbx
    rcx = t160;

    // 0x140ce99f2: mov r9, qword ptr [rbp - 0x78]
    r9 = v12048;

    // 0x140ce9a07: or rcx, r10
    rcx = t161;

    // 0x140ce9a0a: sete r14b
    r14 = t162;

    // 0x140ce9a1c: xor r12, r10
    r12 = t163;

    // 0x140ce9a1f: imul r12, r10
    r12 = t164;

    // 0x140ce9a23: mov rcx, r12
    rcx = v14155;

    // 0x140ce9a26: shr rcx, 0x3c
    rcx = t165;

    // 0x140ce9a2a: mov rbx, r12
    rbx = v14155;

    // 0x140ce9a2d: shr rbx, 0x20
    rbx = t166;

    // 0x140ce9a31: shr rbx, cl
    rbx = t167;

    // 0x140ce9a34: xor rbx, r12
    rbx = t168;

    // 0x140ce9a37: imul rbx, r10
    rbx = t169;

    // 0x140ce9a3b: xor rbx, rdi
    rbx = t170;

    // 0x140ce9a3e: sub rbx, r8
    rbx = v14195;

    // 0x140ce9a41: sub rbx, rdx
    rbx = v14202;

    // 0x140ce9a44: sub rbx, r15
    rbx = v14210;

    // 0x140ce9a47: sub rbx, rsi
    rbx = v14218;

    // 0x140ce9a4a: sub rbx, r13
    rbx = v14226;

    // 0x140ce9a57: add rax, rbx
    rax = t171;

    // 0x140ce9a5a: add r8, qword ptr [rbp - 0xa0]
    r8 = v11261;

    // 0x140ce9a61: add r8, qword ptr [rbp - 0x18]
    r8 = v14252;

    // 0x140ce9a65: add r8, rsi
    r8 = v14260;

    // 0x140ce9a68: add r8, r13
    r8 = v14268;

    // 0x140ce9a78: mov ecx, r14d
    rcx = t172;

    // 0x140ce9a82: add rdx, rax
    rdx = v14286;

    // 0x140ce9a93: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13272;

    // 0x140ce9ace: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11437;

    // 0x140ce9ae0: mov r10, rdi
    r10 = v14369;

    // 0x140ce9aef: add rax, rsi
    rax = v14371;

    // 0x140ce9af9: sub rbx, rsi
    rbx = v14410;

    // 0x140ce9afc: mov r12, qword ptr [rbp - 0x28]
    r12 = v13071;

    // 0x140ce9b00: mov r8, r12
    r8 = v14422;

    // 0x140ce9b07: add rsi, r8
    rsi = v14426;

    // 0x140ce9b0a: sub r10, rsi
    r10 = v14379;

    // 0x140ce9b1e: sub r10, rsi
    r10 = v14456;

    // 0x140ce9b21: mov rsi, rdx
    rsi = v14446;

    // 0x140ce9b24: mov r14, qword ptr [rbp - 0x20]
    r14 = v13274;

    // 0x140ce9b2c: add r8, rsi
    r8 = v14472;

    // 0x140ce9b2f: sub r10, rsi
    r10 = v14460;

    // 0x140ce9b32: sub rdx, rsi
    rdx = v14446;

    // 0x140ce9b35: add rax, r8
    rax = v14395;

    // 0x140ce9b38: sub rbx, r8
    rbx = v14414;

    // 0x140ce9b3b: mov r9, qword ptr [rbp - 0x48]
    r9 = v13621;

    // 0x140ce9b43: add rax, r10
    rax = v14500;

    // 0x140ce9b46: sub rdx, r10
    rdx = v14492;

    // 0x140ce9b49: sub rbx, r10
    rbx = v14508;

    // 0x140ce9b4c: mov r15, qword ptr [rbp - 0x10]
    r15 = v13734;

    // 0x140ce9b54: add rax, rdx
    rax = v14522;

    // 0x140ce9b57: sub rbx, rdx
    rbx = v14538;

    // 0x140ce9b5a: mov rdx, rcx
    rdx = v14297;

    // 0x140ce9b5d: or rdx, r11
    rdx = v14113;

    // 0x140ce9b64: mov r10, rdx
    r10 = v14570;

    // 0x140ce9b67: add rbx, rax
    rbx = v14552;

    // 0x140ce9b6e: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v11327;

    // 0x140ce9b77: mov r8, qword ptr [rbp - 0x70]
    r8 = v13666;

    // 0x140ce9b7b: or r8d, edi
    r8 = t173;

    // 0x140ce9b7e: and r8d, eax
    r8 = t174;

    // 0x140ce9b81: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v12423;

    // 0x140ce9b88: mov rsi, rdx
    rsi = v14620;

    // 0x140ce9b8b: mov rax, qword ptr [rbp - 0xc0]
    rax = v12325;

    // 0x140ce9b92: or rsi, rax
    rsi = v14624;

    // 0x140ce9b98: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12527;

    // 0x140ce9ba7: and r8d, eax
    r8 = t175;

    // 0x140ce9bae: mov rdx, r8
    rdx = v14659;

    // 0x140ce9bb1: or rdx, r10
    rdx = v14677;

    // 0x140ce9bbe: imul rax, rdx
    rax = t176;

    // 0x140ce9bcc: add r8, rax
    r8 = t177;

    // 0x140ce9bcf: imul r8, qword ptr [rbp - 0x68]
    r8 = t178;

    // 0x140ce9bd8: mov r8, r14
    r8 = v14470;

    // 0x140ce9bdb: or r8, r11
    r8 = v14113;

    // 0x140ce9bde: mov r14, r15
    r14 = v14546;

    // 0x140ce9be1: or rcx, r15
    rcx = v14546;

    // 0x140ce9be4: or r8, rcx
    r8 = v14728;

    // 0x140ce9beb: or r8, qword ptr [rbp - 0x30]
    r8 = v11945;

    // 0x140ce9bef: or r8, r12
    r8 = v14422;

    // 0x140ce9bf2: or r8, r9
    r8 = v14516;

    // 0x140ce9c0d: add rax, r15
    rax = v14780;

    // 0x140ce9c10: imul rax, qword ptr [rbp - 0x38]
    rax = t179;

    // 0x140ce9c19: or r11, rdi
    r11 = v14593;

    // 0x140ce9c1c: or r11, rcx
    r11 = v14805;

    // 0x140ce9c1f: or r11, r13
    r11 = v14812;

    // 0x140ce9c22: or r11, rsi
    r11 = v14819;

    // 0x140ce9c2f: imul r8, r11
    r8 = v14833;

    // 0x140ce9c3d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12102;

    // 0x140ce9c44: mov r15, rdi
    r15 = v14841;

    // 0x140ce9c47: xor r15, rsi
    r15 = v14839;

    // 0x140ce9c4e: mov rcx, r15
    rcx = v14852;

    // 0x140ce9c55: mov rax, r15
    rax = v14852;

    // 0x140ce9c5f: mov r12, qword ptr [rbp - 0xe0]
    r12 = v11129;

    // 0x140ce9c73: imul rcx, qword ptr [rbp - 0x40]
    rcx = v11476;

    // 0x140ce9c8d: mov rax, rdi
    rax = v14841;

    // 0x140ce9c90: xor rax, r8
    rax = v14919;

    // 0x140ce9c97: mov rcx, rax
    rcx = v14930;

    // 0x140ce9c9e: mov r15, rax
    r15 = v14930;

    // 0x140ce9cc8: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11502;

    // 0x140ce9cef: mov r11, qword ptr [rbp - 0x20]
    r11 = v13274;

    // 0x140ce9cf3: mov rsi, r11
    rsi = v15024;

    // 0x140ce9d08: mov r8, rcx
    r8 = v15034;

    // 0x140ce9d15: add rsi, rdi
    rsi = v14996;

    // 0x140ce9d1c: mov rax, rdi
    rax = v15068;

    // 0x140ce9d1f: mov rdi, r9
    rdi = v14516;

    // 0x140ce9d26: sub rcx, r15
    rcx = v15034;

    // 0x140ce9d29: add r15, rsi
    r15 = v15060;

    // 0x140ce9d2c: add rax, rcx
    rax = v15072;

    // 0x140ce9d2f: mov rsi, r14
    rsi = v14726;

    // 0x140ce9d36: sub rcx, rax
    rcx = v15080;

    // 0x140ce9d39: add r15, rax
    r15 = v15088;

    // 0x140ce9d3c: mov r14, r10
    r14 = v14581;

    // 0x140ce9d47: add r15, rcx
    r15 = v15118;

    // 0x140ce9d54: imul rax, rdx
    rax = t180;

    // 0x140ce9d62: add r10, rax
    r10 = t181;

    // 0x140ce9d65: imul r10, qword ptr [rbp - 0xf0]
    r10 = t182;

    // 0x140ce9d7b: mov rax, qword ptr [rbp - 0x100]
    rax = v11287;

    // 0x140ce9d86: mov rcx, rsi
    rcx = v15104;

    // 0x140ce9d89: or rcx, r11
    rcx = v15024;

    // 0x140ce9d8c: mov r11, qword ptr [rbp - 0x30]
    r11 = v11945;

    // 0x140ce9d90: or rcx, r11
    rcx = v15190;

    // 0x140ce9d93: mov r8, qword ptr [rbp - 0x28]
    r8 = v13071;

    // 0x140ce9d97: or rcx, r8
    rcx = v15199;

    // 0x140ce9d9a: or rcx, rdi
    rcx = v15074;

    // 0x140ce9d9d: mov r13, rdi
    r13 = v15074;

    // 0x140ce9db5: add rsi, rdx
    rsi = v15177;

    // 0x140ce9dbc: add rcx, qword ptr [rbp - 0x108]
    rcx = v11407;

    // 0x140ce9dc7: add rcx, rsi
    rcx = v15234;

    // 0x140ce9dd8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11528;

    // 0x140ce9de0: mov rdx, r11
    rdx = v15190;

    // 0x140ce9df1: mov rax, rdx
    rax = v15278;

    // 0x140ce9df8: add rax, rsi
    rax = v15272;

    // 0x140ce9e11: add rsi, rdx
    rsi = v15298;

    // 0x140ce9e14: add rdi, rdx
    rdi = v15298;

    // 0x140ce9e1b: add rax, rsi
    rax = v15328;

    // 0x140ce9e1e: sub rdi, rsi
    rdi = v15320;

    // 0x140ce9e21: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14735;

    // 0x140ce9e25: or rsi, r13
    rsi = v15215;

    // 0x140ce9e2c: add rdi, rax
    rdi = v15332;

    // 0x140ce9e33: mov r13, qword ptr [rbp - 0x58]
    r13 = v14133;

    // 0x140ce9e37: or r13d, dword ptr [rbp - 0x88]
    r13 = t183;

    // 0x140ce9e42: mov r14, qword ptr [rbp - 0x70]
    r14 = v14659;

    // 0x140ce9e46: or r13d, r14d
    r13 = t175;

    // 0x140ce9e53: imul r9, r13
    r9 = t184;

    // 0x140ce9e61: mov rax, r13
    rax = v15399;

    // 0x140ce9e64: mul rdx
    rax = t185;
    rdx = t186;

    // 0x140ce9e67: mov rsi, rax
    rsi = v15416;

    // 0x140ce9e6a: add rdx, r9
    rdx = t187;

    // 0x140ce9e77: add rsi, rax
    rsi = t188;

    // 0x140ce9e84: adc r9, rdx
    r9 = t189;

    // 0x140ce9e87: mov rdx, qword ptr [rbp - 0x118]
    rdx = v11554;

    // 0x140ce9e92: mov rax, rsi
    rax = v15433;

    // 0x140ce9e98: mov r11, qword ptr [rbp - 0x120]
    r11 = v11541;

    // 0x140ce9ea3: add rdx, r11
    rdx = v15466;

    // 0x140ce9ea6: add rdx, r9
    rdx = v15453;

    // 0x140ce9ea9: mov r9, qword ptr [rbp - 0x128]
    r9 = v11567;

    // 0x140ce9eb0: mov r8, qword ptr [rbp - 0x90]
    r8 = v12102;

    // 0x140ce9eb7: sub r9, r8
    r9 = v15486;

    // 0x140ce9ebc: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v11923;

    // 0x140ce9eca: mov r11, qword ptr [rbp - 0x18]
    r11 = v14308;

    // 0x140ce9ed7: mov rdi, qword ptr [rbp - 0x68]
    rdi = v14702;

    // 0x140ce9ee0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v14790;

    // 0x140ce9ee9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14893;

    // 0x140ce9f0d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15361;

    // 0x140ce9f2d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13071;

    // 0x140ce9f33: and esi, r14d
    rsi = t190;

    // 0x140ce9f36: mov r14, qword ptr [rbp - 0x50]
    r14 = v14581;

    // 0x140ce9f3a: or rsi, r14
    rsi = v15657;

    // 0x140ce9f3d: imul rsi, r9
    rsi = t191;

    // 0x140ce9f41: add rsi, r8
    rsi = v15673;

    // 0x140ce9f56: imul rsi, r13
    rsi = t192;

    // 0x140ce9f64: mov rax, r13
    rax = v15399;

    // 0x140ce9f67: mul rcx
    rax = t193;
    rdx = t194;

    // 0x140ce9f6a: mov rcx, rax
    rcx = v15706;

    // 0x140ce9f6d: add rdx, rsi
    rdx = t195;

    // 0x140ce9f7a: add rcx, rax
    rcx = t196;

    // 0x140ce9f87: adc rsi, rdx
    rsi = t197;

    // 0x140ce9f8a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11593;

    // 0x140ce9f95: mov rax, rcx
    rax = v15723;

    // 0x140ce9f9b: mov rdi, qword ptr [rbp - 0x138]
    rdi = v11580;

    // 0x140ce9fa6: add rdx, rdi
    rdx = v15756;

    // 0x140ce9fa9: add rdx, rsi
    rdx = v15743;

    // 0x140ce9fc6: mov r10, qword ptr [rbp - 0x98]
    r10 = v11489;

    // 0x140ce9fdb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13252;

    // 0x140ce9fe2: sub rdx, rax
    rdx = v15822;

    // 0x140ce9ff2: mov r9, qword ptr [rbp - 0x48]
    r9 = v13621;

    // 0x140ce9ffa: add rax, qword ptr [rbp - 0xa0]
    rax = v11261;

    // 0x140cea00e: add rdx, rcx
    rdx = v15858;

    // 0x140cea023: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11945;

    // 0x140cea043: add rcx, rsi
    rcx = v15899;

    // 0x140cea04a: sub rsi, rcx
    rsi = v15895;

    // 0x140cea057: lea rdi, [rsi + rdx]
    rdi = v15921;

    // 0x140cea060: sub rsi, rdi
    rsi = v15913;

    // 0x140cea06d: add r8, rsi
    r8 = v15937;

    // 0x140cea074: sub rsi, r8
    rsi = v15929;

    // 0x140cea077: add rdx, rsi
    rdx = v15921;

    // 0x140cea07f: sub rsi, rdx
    rsi = v15951;

    // 0x140cea08c: add r9, rsi
    r9 = v15979;

    // 0x140cea093: add rax, r10
    rax = v15800;

    // 0x140cea096: add rax, rcx
    rax = v15993;

    // 0x140cea099: add rax, rdi
    rax = v16001;

    // 0x140cea09c: add rax, r8
    rax = v16009;

    // 0x140cea09f: add rax, rdx
    rax = v16017;

    // 0x140cea0a2: add rax, r9
    rax = v16025;

    // 0x140cea0bc: pop rbp
    rbp = v10459;

    // 0x140d30ef5: mov rbp, rsp
    rbp = v16072;

    // 0x140d30eff: mov r9, r12
    r9 = v14881;

    // 0x140d30f02: mov rdi, qword ptr [r12 + 0x88]
    rdi = v10437;

    // 0x140d30f0e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v15143;

    // 0x140d30f1d: mov r13, qword ptr [r12 + 0x198]
    r13 = v15866;

    // 0x140d30f37: mov r8, rcx
    r8 = v16141;

    // 0x140d30f48: mov rax, rdi
    rax = v16096;

    // 0x140d30f4b: and rax, rdx
    rax = t198;

    // 0x140d30f52: lea rcx, [rdi + 0x18]
    rcx = t199;

    // 0x140d30f5a: and rcx, rdx
    rcx = t200;

    // 0x140d30f5d: mov rdx, rdi
    rdx = v16096;

    // 0x140d30f60: shr rdx, 0x29
    rdx = t201;

    // 0x140d30f6b: adc edx, 0
    rdx = t202;

    // 0x140d30f6e: shl rdx, 0x29
    rdx = t203;

    // 0x140d30f72: or rdx, rcx
    rdx = t204;

    // 0x140d30f83: mov rcx, rax
    rcx = v16267;

    // 0x140d30f86: mov rbx, rax
    rbx = v16267;

    // 0x140d30f89: sub rcx, rdx
    rcx = t205;

    // 0x140d30f97: sub rsi, rdx
    rsi = t206;

    // 0x140d30f9a: add rdx, rcx
    rdx = v16242;

    // 0x140d30f9d: sub rsi, rcx
    rsi = v16287;

    // 0x140d30fa0: imul rsi, r8
    rsi = v16303;

    // 0x140d30fa4: mov rcx, qword ptr [r12]
    rcx = v15514;

    // 0x140d30faf: mov rax, qword ptr [r12 + 8]
    rax = v14583;

    // 0x140d30fbb: mov rax, qword ptr [r12 + 0x30]
    rax = v10423;

    // 0x140d30fc7: mov rax, qword ptr [r12 + 0x48]
    rax = v15538;

    // 0x140d30fd3: mov rax, qword ptr [r12 + 0x50]
    rax = v15551;

    // 0x140d30fdf: mov rax, qword ptr [r12 + 0xa8]
    rax = v15564;

    // 0x140d30feb: mov r8, qword ptr [r12 + 0xc0]
    r8 = v10846;

    // 0x140d30ffa: mov rax, qword ptr [r12 + 0xe8]
    rax = v10447;

    // 0x140d31009: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v15167;

    // 0x140d31018: mov rax, qword ptr [r12 + 0x100]
    rax = v15258;

    // 0x140d31027: mov rax, qword ptr [r12 + 0x120]
    rax = v15610;

    // 0x140d31036: mov rax, qword ptr [r12 + 0x150]
    rax = v10859;

    // 0x140d31042: mov rcx, qword ptr [r12 + 0x158]
    rcx = v10469;

    // 0x140d31051: mov rcx, qword ptr [r12 + 0x168]
    rcx = v15478;

    // 0x140d31060: mov rcx, qword ptr [r12 + 0x160]
    rcx = v15459;

    // 0x140d3106f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v15677;

    // 0x140d3107e: mov rcx, qword ptr [r12 + 0x180]
    rcx = v15768;

    // 0x140d3108d: mov rcx, qword ptr [r12 + 0x178]
    rcx = v15749;

    // 0x140d310aa: mov rsi, rax
    rsi = v16549;

    // 0x140d310ad: xor rsi, rdx
    rsi = v16551;

    // 0x140d310b4: mov rcx, rsi
    rcx = v16562;

    // 0x140d310bb: mov rdi, rsi
    rdi = v16562;

    // 0x140d310cc: mov r11, rdi
    r11 = v16598;

    // 0x140d310d9: mov rsi, rax
    rsi = v16549;

    // 0x140d310dc: xor rsi, rdx
    rsi = v16604;

    // 0x140d310e3: mov rcx, rsi
    rcx = v16615;

    // 0x140d310ea: mov r10, rsi
    r10 = v16615;

    // 0x140d3111f: mov rbx, r11
    rbx = v16602;

    // 0x140d31141: mov r11, rax
    r11 = v16549;

    // 0x140d31144: xor r11, r10
    r11 = v16718;

    // 0x140d3114b: mov rcx, r11
    rcx = v16729;

    // 0x140d31152: mov r14, r11
    r14 = v16729;

    // 0x140d3118d: mov r14, rax
    r14 = v16549;

    // 0x140d31190: xor r14, r11
    r14 = v16816;

    // 0x140d31197: mov rcx, r14
    rcx = v16827;

    // 0x140d3119e: mov r15, r14
    r15 = v16827;

    // 0x140d311a5: shr r15, cl
    r15 = v16842;

    // 0x140d311c3: or r10, rdx
    r10 = v16702;

    // 0x140d311c8: or r10, rcx
    r10 = v16876;

    // 0x140d311dc: mov r10, rax
    r10 = v16549;

    // 0x140d311df: xor r10, rdx
    r10 = v16921;

    // 0x140d311e6: mov rcx, r10
    rcx = v16932;

    // 0x140d311ed: mov r12, r10
    r12 = v16932;

    // 0x140d31201: mov r14, rax
    r14 = v16549;

    // 0x140d31204: xor r14, r11
    r14 = v16961;

    // 0x140d3120b: mov rcx, r14
    rcx = v16972;

    // 0x140d31212: mov r15, r14
    r15 = v16972;

    // 0x140d3124b: mov r11, rax
    r11 = v16549;

    // 0x140d3124e: xor r11, r10
    r11 = v17039;

    // 0x140d31255: mov rcx, r11
    rcx = v17061;

    // 0x140d3125c: mov r14, r11
    r14 = v17061;

    // 0x140d3128b: xor rax, r11
    rax = v17128;

    // 0x140d31292: mov rcx, rax
    rcx = v17137;

    // 0x140d31299: mov r15, rax
    r15 = v17137;

    // 0x140d312aa: or rbx, qword ptr [rbp - 0x38]
    rbx = v16249;

    // 0x140d312e8: or rbx, r14
    rbx = v17238;

    // 0x140d312fc: sub rsi, r8
    rsi = v17277;

    // 0x140d31306: add rdi, r8
    rdi = v17293;

    // 0x140d31309: mov r15, qword ptr [rbp - 0x68]
    r15 = v16141;

    // 0x140d3130d: imul rsi, r15
    rsi = v17285;

    // 0x140d31336: mov r10, qword ptr [rbp - 0x80]
    r10 = v16380;

    // 0x140d31354: mov r11, rsi
    r11 = v17369;

    // 0x140d31366: mov rsi, r14
    rsi = v17267;

    // 0x140d3136f: sub r8, rdi
    r8 = v17406;

    // 0x140d31372: imul r8, r15
    r8 = v17414;

    // 0x140d3138a: add rdi, rax
    rdi = v17428;

    // 0x140d313b7: sub r8, r11
    r8 = v17499;

    // 0x140d313bd: add rdi, r11
    rdi = v17515;

    // 0x140d313c0: imul r8, r15
    r8 = v17507;

    // 0x140d3140b: sub r8, r11
    r8 = v17594;

    // 0x140d31411: add rdi, r11
    rdi = v17610;

    // 0x140d31414: imul r8, r15
    r8 = v17602;

    // 0x140d31490: sub r8, r11
    r8 = v17741;

    // 0x140d31496: add rdi, r11
    rdi = v17757;

    // 0x140d31499: imul r8, r15
    r8 = v17749;

    // 0x140d314d5: sub r8, r11
    r8 = v17831;

    // 0x140d314db: add rdi, r11
    rdi = v17847;

    // 0x140d314de: imul r8, r15
    r8 = v17839;

    // 0x140d3151a: sub r8, r11
    r8 = v17921;

    // 0x140d31520: add rdi, r11
    rdi = v17937;

    // 0x140d31523: imul r8, r15
    r8 = v17929;

    // 0x140d31566: sub r8, r11
    r8 = v18018;

    // 0x140d3156c: add rdi, r11
    rdi = v18038;

    // 0x140d3156f: imul r8, r15
    r8 = v18030;

    // 0x140d315b7: mov r13, qword ptr [rbp - 0x28]
    r13 = v16458;

    // 0x140d315bb: mov rdi, r13
    rdi = v18138;

    // 0x140d315be: sub rdi, r10
    rdi = t207;

    // 0x140d315c1: add rdi, rdx
    rdi = t208;

    // 0x140d315c4: sub rdi, rsi
    rdi = t209;

    // 0x140d315c7: sub rdi, r8
    rdi = v18158;

    // 0x140d315d4: add rdx, rdi
    rdx = t210;

    // 0x140d315da: add rsi, r8
    rsi = v18184;

    // 0x140d315dd: imul rdx, r15
    rdx = v18176;

    // 0x140d315e1: add rsi, rdx
    rsi = t211;

    // 0x140d315fd: mov rax, qword ptr [rbp - 0xe0]
    rax = v16367;

    // 0x140d31604: sub rdx, rax
    rdx = t212;

    // 0x140d31607: imul rdx, r15
    rdx = v18231;

    // 0x140d3160b: mov rcx, r15
    rcx = v17309;

    // 0x140d3160e: add rdx, rax
    rdx = t213;

    // 0x140d31629: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16096;

    // 0x140d3162d: mov rax, rdi
    rax = v18268;

    // 0x140d31630: and rax, r10
    rax = t214;

    // 0x140d3163a: lea rdx, [rdi + 0x10]
    rdx = t215;

    // 0x140d3163e: mov rsi, rdx
    rsi = v18290;

    // 0x140d31641: and rsi, r10
    rsi = t216;

    // 0x140d31644: shr rdi, 0x21
    rdi = t217;

    // 0x140d3164f: adc edi, 0
    rdi = t218;

    // 0x140d31652: shl rdi, 0x21
    rdi = t219;

    // 0x140d31656: mov rbx, r14
    rbx = v17267;

    // 0x140d31659: sub rsi, r14
    rsi = t220;

    // 0x140d3165c: add rsi, rdi
    rsi = t221;

    // 0x140d3165f: imul rsi, r15
    rsi = v18353;

    // 0x140d31663: mov r14, qword ptr [rsi + r14]
    r14 = v18245;

    // 0x140d31667: mov rsi, r14
    rsi = v18365;

    // 0x140d3166a: and rsi, r10
    rsi = t222;

    // 0x140d3166d: lea r15, [r14 + 8]
    r15 = t223;

    // 0x140d31671: and r15, r10
    r15 = t224;

    // 0x140d31674: mov rdi, r14
    rdi = v18365;

    // 0x140d31677: shr rdi, 0x21
    rdi = t225;

    // 0x140d3167e: mov r11d, edi
    r11 = t226;

    // 0x140d31681: adc r11d, 0
    r11 = t227;

    // 0x140d31685: shl r11, 0x21
    r11 = t228;

    // 0x140d31689: or r11, r15
    r11 = t229;

    // 0x140d31696: and rdx, rax
    rdx = t230;

    // 0x140d31699: mov rsi, r11
    rsi = v18421;

    // 0x140d3169c: sub rsi, rbx
    rsi = t231;

    // 0x140d3169f: mov r15, rcx
    r15 = v18243;

    // 0x140d316a2: imul rsi, rcx
    rsi = v18439;

    // 0x140d316aa: mov rax, qword ptr [rbp - 0x30]
    rax = v16200;

    // 0x140d316ae: adc eax, 0
    rax = t232;

    // 0x140d316b1: shl rax, 0x29
    rax = t233;

    // 0x140d316b5: or rax, rdx
    rax = t234;

    // 0x140d316c8: mov rcx, r8
    rcx = v18499;

    // 0x140d316cb: sub rcx, rax
    rcx = t235;

    // 0x140d316d4: imul rdx, rcx
    rdx = v18503;

    // 0x140d316d8: mov r12, rbx
    r12 = v18343;

    // 0x140d316df: mov rcx, rbx
    rcx = v18526;

    // 0x140d316e2: sub rcx, rax
    rcx = t236;

    // 0x140d316e5: add rax, rdx
    rax = t237;

    // 0x140d316e8: sub rcx, rdx
    rcx = t238;

    // 0x140d316eb: imul rcx, r15
    rcx = v18546;

    // 0x140d316f7: mov rax, r8
    rax = v18499;

    // 0x140d316fd: sub r13, rax
    r13 = t239;

    // 0x140d31700: mov rcx, rdx
    rcx = v18558;

    // 0x140d31703: mov rax, r10
    rax = v18266;

    // 0x140d31709: mov rsi, r14
    rsi = v18365;

    // 0x140d3170c: neg rsi
    rsi = t240;

    // 0x140d3170f: and rsi, r10
    rsi = t241;

    // 0x140d31719: mov r12, rdx
    r12 = v18558;

    // 0x140d3171c: sub r12, r14
    r12 = t242;

    // 0x140d31726: mov r10, rdx
    r10 = v18558;

    // 0x140d3172d: and r12, rax
    r12 = t243;

    // 0x140d31733: adc r10d, 0
    r10 = t244;

    // 0x140d3173b: adc r10d, -1
    r10 = t245;

    // 0x140d3173f: sub r10d, edi
    r10 = t246;

    // 0x140d31742: shl r10, 0x21
    r10 = t247;

    // 0x140d31746: or r10, r12
    r10 = t248;

    // 0x140d31753: mov rdi, r10
    rdi = v18715;

    // 0x140d31756: xor rdi, rsi
    rdi = t249;

    // 0x140d31759: imul rdi, rsi
    rdi = t250;

    // 0x140d3175d: mov rcx, rdi
    rcx = v18733;

    // 0x140d31760: shr rcx, 0x3c
    rcx = t251;

    // 0x140d31764: mov r12, rdi
    r12 = v18733;

    // 0x140d31767: shr r12, 0x20
    r12 = t252;

    // 0x140d3176b: shr r12, cl
    r12 = t253;

    // 0x140d3176e: xor r12, rdi
    r12 = t254;

    // 0x140d3177b: mov r15, r10
    r15 = v18715;

    // 0x140d3177e: xor r15, rax
    r15 = t255;

    // 0x140d31781: imul r15, rax
    r15 = t256;

    // 0x140d31785: mov rcx, r15
    rcx = v18780;

    // 0x140d31788: shr rcx, 0x3c
    rcx = t257;

    // 0x140d3178c: mov rdx, r15
    rdx = v18780;

    // 0x140d3178f: shr rdx, 0x20
    rdx = t258;

    // 0x140d31793: shr rdx, cl
    rdx = t259;

    // 0x140d31796: imul r12, rsi
    r12 = t260;

    // 0x140d3179a: xor rdx, r15
    rdx = t261;

    // 0x140d3179d: imul rdx, rax
    rdx = t262;

    // 0x140d317a1: xor r12, rdx
    r12 = t263;

    // 0x140d317b3: sete cl
    rcx = t264;

    // 0x140d317b6: mov r12d, ecx
    r12 = t265;

    // 0x140d317c9: mov rsi, r10
    rsi = v18715;

    // 0x140d317cc: xor rsi, rax
    rsi = t266;

    // 0x140d317cf: imul rsi, rax
    rsi = t267;

    // 0x140d317d3: mov rcx, rsi
    rcx = v18871;

    // 0x140d317d6: shr rcx, 0x3c
    rcx = t268;

    // 0x140d317da: mov r15, rsi
    r15 = v18871;

    // 0x140d317dd: shr r15, 0x20
    r15 = t269;

    // 0x140d317e1: shr r15, cl
    r15 = t270;

    // 0x140d317e4: xor r15, rsi
    r15 = t271;

    // 0x140d317e7: imul r15, rax
    r15 = t272;

    // 0x140d317eb: xor r15, rdx
    r15 = t273;

    // 0x140d317ee: mov rdi, rdx
    rdi = v18820;

    // 0x140d31807: sete dl
    rdx = t274;

    // 0x140d3181b: mov rsi, r10
    rsi = v18715;

    // 0x140d3181e: xor rsi, rax
    rsi = t275;

    // 0x140d31821: imul rsi, rax
    rsi = t276;

    // 0x140d31825: mov rcx, rsi
    rcx = v18972;

    // 0x140d31828: shr rcx, 0x3c
    rcx = t277;

    // 0x140d3182c: mov r15, rsi
    r15 = v18972;

    // 0x140d3182f: shr r15, 0x20
    r15 = t278;

    // 0x140d31833: shr r15, cl
    r15 = t279;

    // 0x140d31836: xor r15, rsi
    r15 = t280;

    // 0x140d31839: imul r15, rax
    r15 = t281;

    // 0x140d3183d: mov eax, edx
    rax = t282;

    // 0x140d3183f: and al, r12b
    rax = t283;

    // 0x140d31842: xor r15, rdi
    r15 = t284;

    // 0x140d31857: sete cl
    rcx = t285;

    // 0x140d31860: movzx eax, al
    rax = t286;

    // 0x140d31863: and eax, ecx
    rax = t287;

    // 0x140d31865: imul r13, rax
    r13 = t288;

    // 0x140d31869: mov rsi, rax
    rsi = v19055;

    // 0x140d3186c: add r13, r8
    r13 = t289;

    // 0x140d3186f: mov r15, qword ptr [rbp - 0x68]
    r15 = v16141;

    // 0x140d31873: imul r13, r15
    r13 = v19068;

    // 0x140d3188d: mov r14, qword ptr [rbp - 0x60]
    r14 = v16122;

    // 0x140d318a8: mov rax, qword ptr [rbp - 0x28]
    rax = v16458;

    // 0x140d318ac: add rax, rcx
    rax = t290;

    // 0x140d318af: add rax, r13
    rax = t291;

    // 0x140d318b2: imul rax, rsi
    rax = t292;

    // 0x140d318b6: mov rdi, rsi
    rdi = v19066;

    // 0x140d318b9: add rax, r8
    rax = t293;

    // 0x140d318bc: imul rax, r15
    rax = v19142;

    // 0x140d318c4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16178;

    // 0x140d318d2: and rdx, rax
    rdx = t294;

    // 0x140d318d8: imul rbx, rsi
    rbx = t295;

    // 0x140d318dc: add rbx, r8
    rbx = t296;

    // 0x140d318df: imul rbx, r15
    rbx = v19188;

    // 0x140d318e3: sub r11, r9
    r11 = t297;

    // 0x140d318e6: imul r11, rsi
    r11 = t298;

    // 0x140d318ea: add r11, r8
    r11 = t299;

    // 0x140d318ed: imul r11, r15
    r11 = v19212;

    // 0x140d318f1: mov rax, rdx
    rax = v19169;

    // 0x140d318fb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v18301;

    // 0x140d318ff: adc edx, 0
    rdx = t300;

    // 0x140d31902: sub rax, r9
    rax = t301;

    // 0x140d31905: shl rdx, 0x21
    rdx = t302;

    // 0x140d31909: add rax, rdx
    rax = t303;

    // 0x140d3190c: imul rax, rsi
    rax = t304;

    // 0x140d31914: add rax, r8
    rax = t305;

    // 0x140d31928: mov rax, qword ptr [rbp - 0xa8]
    rax = v17340;

    // 0x140d3193f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16380;

    // 0x140d31957: imul rcx, rsi
    rcx = t306;

    // 0x140d3195b: sub rdx, rax
    rdx = v19323;

    // 0x140d3195e: add rdx, rcx
    rdx = t307;

    // 0x140d31961: mov rcx, r8
    rcx = v19304;

    // 0x140d31967: add rcx, rax
    rcx = v19391;

    // 0x140d3196a: imul rdx, r15
    rdx = v19381;

    // 0x140d3196e: add rcx, rdx
    rcx = t308;

    // 0x140d319a2: mov r13, qword ptr [rbp - 0x78]
    r13 = v17238;

    // 0x140d319ba: sub rax, rdx
    rax = v19481;

    // 0x140d319d1: add rcx, rdx
    rcx = v19507;

    // 0x140d319e1: imul rsi, r15
    rsi = v19499;

    // 0x140d319e5: mov rdi, r15
    rdi = v19076;

    // 0x140d319fc: mov r8, qword ptr [rbp - 0xd8]
    r8 = v16549;

    // 0x140d31a03: mov rdx, r8
    rdx = v19560;

    // 0x140d31a06: xor rdx, rax
    rdx = v19558;

    // 0x140d31a0d: mov rcx, rdx
    rcx = v19571;

    // 0x140d31a14: mov rsi, rdx
    rsi = v19571;

    // 0x140d31a1b: shr rsi, cl
    rsi = v19586;

    // 0x140d31a40: mov rdx, r8
    rdx = v19560;

    // 0x140d31a43: mov rsi, r8
    rsi = v19560;

    // 0x140d31a46: xor rsi, rax
    rsi = v19628;

    // 0x140d31a4d: mov rcx, rsi
    rcx = v19641;

    // 0x140d31a54: mov r9, rsi
    r9 = v19641;

    // 0x140d31a68: mov r15, r8
    r15 = v19560;

    // 0x140d31a6b: xor r15, r14
    r15 = v19670;

    // 0x140d31a72: mov rcx, r15
    rcx = v19681;

    // 0x140d31a79: mov r8, r15
    r8 = v19681;

    // 0x140d31a91: mov rax, qword ptr [rbp - 0x10]
    rax = v19283;

    // 0x140d31a95: imul rax, rdi
    rax = v19732;

    // 0x140d31a9d: mov al, byte ptr [rbp - 1]
    rax = t309;

    // 0x140d31aa0: and al, byte ptr [rbp - 0x90]
    rax = t309;

    // 0x140d31ab0: imul r12, rax
    r12 = v19620;

    // 0x140d31ac9: mov r15, rcx
    r15 = v19806;

    // 0x140d31ae1: mov r14, rdx
    r14 = v19630;

    // 0x140d31ae4: mov rsi, rdx
    rsi = v19630;

    // 0x140d31ae7: xor rsi, rax
    rsi = v19825;

    // 0x140d31aee: mov rcx, rsi
    rcx = v19838;

    // 0x140d31af5: mov r9, rsi
    r9 = v19838;

    // 0x140d31b2d: mov rsi, r14
    rsi = v19827;

    // 0x140d31b30: mov r9, r14
    r9 = v19827;

    // 0x140d31b33: xor rsi, rax
    rsi = v19905;

    // 0x140d31b3a: mov rcx, rsi
    rcx = v19918;

    // 0x140d31b41: mov r14, rsi
    r14 = v19918;

    // 0x140d31b67: mov r14, qword ptr [rbp - 0x28]
    r14 = v16458;

    // 0x140d31b90: mov rsi, r9
    rsi = v19909;

    // 0x140d31b93: xor rsi, rax
    rsi = v20019;

    // 0x140d31b9a: mov rcx, rsi
    rcx = v20030;

    // 0x140d31ba1: mov rbx, rsi
    rbx = v20030;

    // 0x140d31ba8: shr rbx, cl
    rbx = v20045;

    // 0x140d31bc0: mov rax, rbx
    rax = v20081;

    // 0x140d31bdd: xor r9, rax
    r9 = v20119;

    // 0x140d31be4: mov rcx, r9
    rcx = v20128;

    // 0x140d31beb: mov r11, r9
    r11 = v20128;

    // 0x140d31c0e: add r8, r12
    r8 = v19778;

    // 0x140d31c25: add r9, r8
    r9 = v20199;

    // 0x140d31c32: xor r10, rax
    r10 = t310;

    // 0x140d31c35: imul r10, rax
    r10 = t311;

    // 0x140d31c39: mov rcx, r10
    rcx = v20246;

    // 0x140d31c3c: shr rcx, 0x3c
    rcx = t312;

    // 0x140d31c40: mov r8, r10
    r8 = v20246;

    // 0x140d31c43: shr r8, 0x20
    r8 = t313;

    // 0x140d31c47: shr r8, cl
    r8 = t314;

    // 0x140d31c4a: xor r8, r10
    r8 = t315;

    // 0x140d31c4d: imul r8, rax
    r8 = t316;

    // 0x140d31c51: xor r8, qword ptr [rbp - 0x98]
    r8 = t317;

    // 0x140d31c58: mov r11, r9
    r11 = v20229;

    // 0x140d31c5e: mov rcx, r11
    rcx = v20295;

    // 0x140d31c6a: mov rax, qword ptr [rbp - 0x60]
    rax = v16122;

    // 0x140d31c6e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16141;

    // 0x140d31c78: sub r11, rcx
    r11 = v20295;

    // 0x140d31c88: imul rbx, rax
    rbx = v20352;

    // 0x140d31c8c: mov rax, r11
    rax = v20342;

    // 0x140d31ca9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18558;

    // 0x140d31cad: mov r10, rdi
    r10 = v20386;

    // 0x140d31cb0: xor r10, rax
    r10 = v20384;

    // 0x140d31cb7: mov rcx, r10
    rcx = v20397;

    // 0x140d31cbe: mov rsi, r10
    rsi = v20397;

    // 0x140d31cc8: add r14, r8
    r14 = t318;

    // 0x140d31cdc: mov r8, rdi
    r8 = v20386;

    // 0x140d31cdf: xor r8, rax
    r8 = v20445;

    // 0x140d31ce6: mov rcx, r8
    rcx = v20456;

    // 0x140d31ced: mov r10, r8
    r10 = v20456;

    // 0x140d31cfe: mov rax, qword ptr [rbp - 0x30]
    rax = v19140;

    // 0x140d31d02: and eax, edx
    rax = t319;

    // 0x140d31d08: imul r14, rax
    r14 = t320;

    // 0x140d31d2d: mov rdx, rdi
    rdx = v20386;

    // 0x140d31d30: mov r8, rdi
    r8 = v20386;

    // 0x140d31d33: xor r8, rax
    r8 = v20547;

    // 0x140d31d3a: mov rcx, r8
    rcx = v20560;

    // 0x140d31d41: mov r15, r8
    r15 = v20560;

    // 0x140d31d73: mov r8, rdi
    r8 = v20386;

    // 0x140d31d76: xor r8, rax
    r8 = v20626;

    // 0x140d31d7d: mov rcx, r8
    rcx = v20637;

    // 0x140d31d84: mov r15, r8
    r15 = v20637;

    // 0x140d31da7: mov rax, qword ptr [rbp - 0x10]
    rax = v19734;

    // 0x140d31db2: mov al, byte ptr [rax + rcx]
    rax = t321;

    // 0x140d31dca: xor rdx, r15
    rdx = v20720;

    // 0x140d31dd1: mov rcx, rdx
    rcx = v20729;

    // 0x140d31dd8: mov rax, rdx
    rax = v20729;

    // 0x140d31dec: mov r8, qword ptr [rbp - 0x140]
    r8 = v19411;

    // 0x140d31df3: mov r13, qword ptr [rbp - 0x138]
    r13 = v19539;

    // 0x140d31e11: sub rax, r14
    rax = t322;

    // 0x140d31e1e: add rcx, rax
    rcx = t323;

    // 0x140d31e2f: add r9, qword ptr [rbp - 0x48]
    r9 = v20848;

    // 0x140d31e36: add r9, r14
    r9 = t324;

    // 0x140d31e43: add rax, r9
    rax = t325;

    // 0x140d31e4a: mov r15, r12
    r15 = v20841;

    // 0x140d31e51: add rax, rcx
    rax = v20882;

    // 0x140d31e62: mov rdx, qword ptr [rbp - 0x170]
    rdx = v16328;

    // 0x140d31e6d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v17369;

    // 0x140d31e84: mov r8, qword ptr [rbp - 0x18]
    r8 = v20177;

    // 0x140d31e88: or r8, qword ptr [rbp - 0x50]
    r8 = v16908;

    // 0x140d31e96: mov rbx, qword ptr [rbp - 0x60]
    rbx = v16122;

    // 0x140d31ea0: mov rcx, r8
    rcx = v20956;

    // 0x140d31eab: mov r12, qword ptr [rbp - 0xb8]
    r12 = v17350;

    // 0x140d31eb6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18558;

    // 0x140d31eba: add rdi, r12
    rdi = v21001;

    // 0x140d31ec4: sub rdi, rcx
    rdi = v21011;

    // 0x140d31ec7: mov r11, qword ptr [rbp - 0x78]
    r11 = v17238;

    // 0x140d31ecf: sub rdx, rcx
    rdx = v20946;

    // 0x140d31ed2: sub rdx, rdi
    rdx = v21044;

    // 0x140d31ed5: mov r9, qword ptr [rbp - 0x38]
    r9 = v16249;

    // 0x140d31edd: sub rsi, rcx
    rsi = v20974;

    // 0x140d31ee0: sub rsi, rdi
    rsi = v21066;

    // 0x140d31ee3: mov r10, rdi
    r10 = v21040;

    // 0x140d31ee6: sub rsi, rdx
    rsi = v21074;

    // 0x140d31ef6: mov rsi, qword ptr [rbp - 0x100]
    rsi = v16471;

    // 0x140d31efd: add rsi, r12
    rsi = t326;

    // 0x140d31f00: sub rsi, rcx
    rsi = v21104;

    // 0x140d31f03: sub rsi, r10
    rsi = v21112;

    // 0x140d31f09: sub rax, rcx
    rax = v21128;

    // 0x140d31f0c: sub rax, r10
    rax = v21136;

    // 0x140d31f0f: add rcx, qword ptr [rbp - 0xe8]
    rcx = v17428;

    // 0x140d31f16: add rcx, r10
    rcx = v21152;

    // 0x140d31f19: sub rsi, rdx
    rsi = v21120;

    // 0x140d31f1c: sub rax, rdx
    rax = v21144;

    // 0x140d31f1f: add rcx, rdx
    rcx = v21160;

    // 0x140d31f22: mov r13, qword ptr [rbp - 0x28]
    r13 = v20324;

    // 0x140d31f26: imul rdi, r13
    rdi = v21094;

    // 0x140d31f2a: sub rsi, rdi
    rsi = t327;

    // 0x140d31f33: mov r14, qword ptr [rbp - 0x30]
    r14 = v20499;

    // 0x140d31f37: imul rsi, r14
    rsi = t328;

    // 0x140d31f3b: sub rax, rsi
    rax = t329;

    // 0x140d31f3e: add rcx, rsi
    rcx = t330;

    // 0x140d31f45: add rcx, rax
    rcx = v21236;

    // 0x140d31f48: mov r12, qword ptr [rbp - 0x88]
    r12 = v16094;

    // 0x140d31f4f: mov rax, qword ptr [rbp - 0x48]
    rax = v20907;

    // 0x140d31f62: mov r10, qword ptr [rbp - 0xb0]
    r10 = v16341;

    // 0x140d31f69: sub r10, rdx
    r10 = v21284;

    // 0x140d31f7d: add rdx, r8
    rdx = v21294;

    // 0x140d31f80: sub rsi, rdx
    rsi = v21300;

    // 0x140d31f94: add r8, rcx
    r8 = v21333;

    // 0x140d31f97: sub r10, r8
    r10 = v21286;

    // 0x140d31fa8: mov r8, qword ptr [rbp - 0xe0]
    r8 = v16367;

    // 0x140d31faf: imul rsi, r8
    rsi = t331;

    // 0x140d31fb3: sub rsi, rdx
    rsi = v21359;

    // 0x140d31fb6: sub rsi, rcx
    rsi = v21363;

    // 0x140d31fb9: add rcx, rdx
    rcx = v21307;

    // 0x140d31fbc: mov rbx, r13
    rbx = v21192;

    // 0x140d31fbf: or rbx, r9
    rbx = v21387;

    // 0x140d31fc6: mov rdx, r10
    rdx = v21345;

    // 0x140d31fcd: sub rsi, rdx
    rsi = v21371;

    // 0x140d31fd0: sub r10, rdx
    r10 = v21345;

    // 0x140d31fd3: add rcx, rdx
    rcx = v21409;

    // 0x140d31fd6: mov rdx, r14
    rdx = v21222;

    // 0x140d31fd9: imul rsi, r14
    rsi = t332;

    // 0x140d31fdd: sub r10, rsi
    r10 = t333;

    // 0x140d31fe0: add rcx, rsi
    rcx = v21439;

    // 0x140d31fe3: mov r15, qword ptr [rbp - 0x10]
    r15 = v20841;

    // 0x140d31feb: add rcx, r10
    rcx = v21451;

    // 0x140d31ff3: or r15, r13
    r15 = v21192;

    // 0x140d31ffc: mov rcx, r11
    rcx = v21038;

    // 0x140d31fff: mov r14, r11
    r14 = v21038;

    // 0x140d32002: or rcx, qword ptr [rbp - 0x18]
    rcx = v20177;

    // 0x140d32006: mov r13, qword ptr [rbp - 0x40]
    r13 = v19760;

    // 0x140d3201a: or r15, rdx
    r15 = t334;

    // 0x140d3201d: or rsi, r15
    rsi = t335;

    // 0x140d3202a: imul rdi, rsi
    rdi = t336;

    // 0x140d32038: add r9, rdi
    r9 = t337;

    // 0x140d3203b: imul r9, qword ptr [rbp - 0x190]
    r9 = t338;

    // 0x140d32048: imul rax, r8
    rax = t339;

    // 0x140d3204c: imul rax, r15
    rax = t340;

    // 0x140d32050: add rax, r8
    rax = t341;

    // 0x140d32062: mov rdx, qword ptr [rbp - 0x60]
    rdx = v16122;

    // 0x140d32083: mov r10, qword ptr [rbp - 0x198]
    r10 = v16406;

    // 0x140d3208a: mov r9, r10
    r9 = v21640;

    // 0x140d3208d: sub r9, r11
    r9 = t342;

    // 0x140d3209a: add r9, rdx
    r9 = t343;

    // 0x140d3209d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v20956;

    // 0x140d320a5: add r11, rdi
    r11 = v21633;

    // 0x140d320a8: mov rbx, qword ptr [rbp - 0x80]
    rbx = v16380;

    // 0x140d320b6: add rdi, rax
    rdi = v21694;

    // 0x140d320b9: sub r9, rdi
    r9 = v21654;

    // 0x140d320bc: mov rdi, r9
    rdi = v21706;

    // 0x140d320bf: imul rdi, qword ptr [rbp - 0x20]
    rdi = v21714;

    // 0x140d320c4: mov r8, qword ptr [rbp - 0x98]
    r8 = v20705;

    // 0x140d320cb: lea ebx, [r8 + 1]
    rbx = t344;

    // 0x140d320cf: shr r8b, 5
    r8 = t321;

    // 0x140d320d3: and bl, 0x1f
    rbx = t345;

    // 0x140d320d9: adc r8b, 0
    r8 = t346;

    // 0x140d320dd: shl r8b, 5
    r8 = t347;

    // 0x140d320e1: or r8b, bl
    r8 = t348;

    // 0x140d320e4: and r10, 0xffffffffffffff00
    r10 = t349;

    // 0x140d320eb: sub r10, r11
    r10 = t350;

    // 0x140d320ee: sub r10, rax
    r10 = v21776;

    // 0x140d320f1: sub r10, rdi
    r10 = t351;

    // 0x140d320f4: add r10, rdx
    r10 = t352;

    // 0x140d320f7: movzx r8d, r8b
    r8 = t353;

    // 0x140d320fb: add r10, r8
    r10 = t354;

    // 0x140d320fe: add rax, r11
    rax = v21668;

    // 0x140d32101: sub r9, rdi
    r9 = t355;

    // 0x140d32104: add rax, rdi
    rax = t356;

    // 0x140d32107: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20499;

    // 0x140d3210b: imul r10, rdx
    r10 = t357;

    // 0x140d3210f: sub r9, r10
    r9 = t358;

    // 0x140d32112: add rax, r10
    rax = t359;

    // 0x140d3211f: add rdi, rax
    rdi = t360;

    // 0x140d32122: mov r12, qword ptr [rbp - 0x10]
    r12 = v20841;

    // 0x140d3212a: add rdi, r9
    rdi = v21868;

    // 0x140d3212d: mov rax, qword ptr [rbp - 0x88]
    rax = v16094;

    // 0x140d32145: mov rax, qword ptr [rbp - 0xd8]
    rax = v16549;

    // 0x140d3214c: mov r8, rax
    r8 = v21905;

    // 0x140d32157: mov rbx, rax
    rbx = v21905;

    // 0x140d32162: mov r9, r13
    r9 = v21913;

    // 0x140d32173: add r9, r8
    r9 = v21909;

    // 0x140d32182: add r8, rax
    r8 = v21921;

    // 0x140d32185: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v16109;

    // 0x140d3218c: lea r11, [r8 + r10]
    r11 = v21959;

    // 0x140d32190: mov r14, qword ptr [rbp - 0x18]
    r14 = v20177;

    // 0x140d32198: sub rax, r14
    rax = v21921;

    // 0x140d3219b: add rax, rbx
    rax = v21947;

    // 0x140d321a2: add r10, r8
    r10 = v21985;

    // 0x140d321a5: add r8, qword ptr [rbp - 0x148]
    r8 = v18365;

    // 0x140d321ac: mov r13, qword ptr [rbp - 0x78]
    r13 = v17238;

    // 0x140d321b4: sub r10, r14
    r10 = v21989;

    // 0x140d321b7: sub r10, rax
    r10 = v22011;

    // 0x140d321bf: mov rdi, rdx
    rdi = v21844;

    // 0x140d321c2: mov rbx, rdx
    rbx = v21844;

    // 0x140d321c5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20324;

    // 0x140d321c9: or rdi, rdx
    rdi = t361;

    // 0x140d321cc: sub r8, r14
    r8 = v21997;

    // 0x140d321cf: sub r8, rax
    r8 = v22044;

    // 0x140d321d2: sub r8, r10
    r8 = v22052;

    // 0x140d321d5: imul r8, rdi
    r8 = t362;

    // 0x140d321d9: sub r11, r14
    r11 = v21961;

    // 0x140d321dc: sub r11, rax
    r11 = v22072;

    // 0x140d321df: add r14, r9
    r14 = v21933;

    // 0x140d321e2: add r14, rax
    r14 = v22007;

    // 0x140d321e5: sub r11, r10
    r11 = v22080;

    // 0x140d321e8: add r14, r10
    r14 = v22027;

    // 0x140d321eb: sub r11, r8
    r11 = t363;

    // 0x140d321ee: add r14, r8
    r14 = v22068;

    // 0x140d321f5: add r14, r11
    r14 = v22128;

    // 0x140d321f8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16094;

    // 0x140d32210: imul rax, rsi
    rax = t364;

    // 0x140d3221e: add rsi, rax
    rsi = t365;

    // 0x140d32221: imul rsi, qword ptr [rbp - 0x1a8]
    rsi = t366;

    // 0x140d32230: or rcx, qword ptr [rbp - 0x188]
    rcx = v17177;

    // 0x140d32237: mov rax, qword ptr [rbp - 0xf8]
    rax = v16432;

    // 0x140d3223e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v21001;

    // 0x140d32245: add rax, rsi
    rax = v22201;

    // 0x140d3224c: add rsi, qword ptr [rbp - 0x168]
    rsi = v22201;

    // 0x140d32253: sub rsi, rcx
    rsi = v22215;

    // 0x140d32256: imul rsi, r15
    rsi = t367;

    // 0x140d3225a: add rcx, qword ptr [rbp - 0xe8]
    rcx = v17428;

    // 0x140d32261: add rcx, rsi
    rcx = t368;

    // 0x140d3226b: mov rax, rdx
    rax = v22035;

    // 0x140d3226e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16445;

    // 0x140d32287: add rcx, rsi
    rcx = v22264;

    // 0x140d322a6: add rsi, rdx
    rsi = v22286;

    // 0x140d322a9: mov r11, rbx
    r11 = v22033;

    // 0x140d322ac: or r11, r12
    r11 = v22304;

    // 0x140d322b3: add r11, rcx
    r11 = v22276;

    // 0x140d322c0: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v16497;

    // 0x140d322c7: mov rax, rsi
    rax = v22327;

    // 0x140d322cd: mov r15, rax
    r15 = v22331;

    // 0x140d322de: add rdx, rax
    rdx = v22340;

    // 0x140d322e1: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v16484;

    // 0x140d322ec: add r8, rdx
    r8 = v22344;

    // 0x140d322f9: mov rax, rsi
    rax = v22327;

    // 0x140d322ff: mov r9, rax
    r9 = v22370;

    // 0x140d32310: add rdx, rcx
    rdx = v22379;

    // 0x140d32317: add r14, rdx
    r14 = v22383;

    // 0x140d3231a: add r9, qword ptr [rbp - 0x178]
    r9 = v17649;

    // 0x140d32321: adc r14, qword ptr [rbp - 0x180]
    r14 = v17670;

    // 0x140d32331: mov rdx, qword ptr [rbp - 0x90]
    rdx = v16803;

    // 0x140d32341: imul r14, rdx
    r14 = v22411;

    // 0x140d32345: imul r9, rdx
    r9 = v22403;

    // 0x140d32349: add r15, r9
    r15 = v22454;

    // 0x140d3234c: adc r8, r14
    r8 = v22450;

    // 0x140d3235b: mov r12, qword ptr [rbp - 0x58]
    r12 = v19806;

    // 0x140d3236c: mov rax, rsi
    rax = v22327;

    // 0x140d32372: mov rsi, rax
    rsi = v22498;

    // 0x140d32375: add rdx, rcx
    rdx = v22379;

    // 0x140d32378: mov rcx, r10
    rcx = v22352;

    // 0x140d3237f: add rcx, rdx
    rcx = v22505;

    // 0x140d32385: mov rax, r9
    rax = v22454;

    // 0x140d32391: sbb r10, r14
    r10 = v22544;

    // 0x140d32397: sbb rcx, r14
    rcx = v22519;

    // 0x140d323a1: mov r14, rcx
    r14 = v22562;

    // 0x140d323a4: mov r13, rcx
    r13 = v22562;

    // 0x140d323af: mov rdx, rsi
    rdx = v22554;

    // 0x140d323b6: add r15, rdx
    r15 = v22458;

    // 0x140d323b9: adc r8, r14
    r8 = v22466;

    // 0x140d323bc: sub rax, rdx
    rax = v22536;

    // 0x140d323bf: sbb r10, r14
    r10 = v22546;

    // 0x140d323c2: mov r11, qword ptr [rbp - 0x38]
    r11 = v16249;

    // 0x140d323ce: add r15, rax
    r15 = v22606;

    // 0x140d323d1: adc r8, r10
    r8 = v22614;

    // 0x140d323d4: mov rcx, qword ptr [rbp - 0x160]
    rcx = v18948;

    // 0x140d323db: and ecx, dword ptr [rbp - 0xcc]
    rcx = t369;

    // 0x140d323e1: mov ebx, dword ptr [rbp - 0xc8]
    rbx = t370;

    // 0x140d323e7: mov r9, qword ptr [rbp - 0x68]
    r9 = v16141;

    // 0x140d323eb: and ebx, r9d
    rbx = t371;

    // 0x140d323ee: and ecx, ebx
    rcx = t372;

    // 0x140d323f3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v16122;

    // 0x140d323fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v20841;

    // 0x140d32402: or r9, rbx
    r9 = v22706;

    // 0x140d32405: or rcx, r9
    rcx = t373;

    // 0x140d32408: sub rsi, rdx
    rsi = v22554;

    // 0x140d3240b: sbb r13, r14
    r13 = v22583;

    // 0x140d3240e: sub rsi, rax
    rsi = v22724;

    // 0x140d32411: sbb r13, r10
    r13 = v22732;

    // 0x140d32414: mov rax, rcx
    rax = v22717;

    // 0x140d3241b: mov r9, rcx
    r9 = v22717;

    // 0x140d3241e: mul rsi
    rax = t374;
    rdx = t375;

    // 0x140d32421: or rdx, r13
    rdx = v22765;

    // 0x140d32424: add rax, r15
    rax = t376;

    // 0x140d32427: adc rdx, r8
    rdx = t377;

    // 0x140d3242a: mov r12, qword ptr [rbp - 0x88]
    r12 = v16094;

    // 0x140d3244b: mov r8, rdi
    r8 = v22697;

    // 0x140d32451: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v16510;

    // 0x140d32458: sub rsi, rax
    rsi = t378;

    // 0x140d32465: add rsi, rcx
    rsi = t379;

    // 0x140d32468: mov rdx, qword ptr [rbp - 0x50]
    rdx = v20956;

    // 0x140d32470: add rax, rdx
    rax = v22820;

    // 0x140d32473: mov rdi, qword ptr [rbp - 0x100]
    rdi = v16471;

    // 0x140d3247a: sub rdi, rax
    rdi = t380;

    // 0x140d3247d: add rdi, rcx
    rdi = t381;

    // 0x140d32480: mov r15, qword ptr [rbp - 0x78]
    r15 = v17238;

    // 0x140d32488: add rdx, rdi
    rdx = v22881;

    // 0x140d3248b: sub rsi, rdx
    rsi = v22839;

    // 0x140d3249b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21389;

    // 0x140d3249f: imul rdx, rsi
    rdx = v22893;

    // 0x140d324a6: sub rcx, rdi
    rcx = v22916;

    // 0x140d324a9: sub rcx, rdx
    rcx = t382;

    // 0x140d324ac: mov r8, rdx
    r8 = v22912;

    // 0x140d324b9: add rdx, rcx
    rdx = t383;

    // 0x140d324bc: add rdi, rax
    rdi = v22853;

    // 0x140d324bf: sub rsi, r8
    rsi = t384;

    // 0x140d324c2: add rdi, r8
    rdi = t385;

    // 0x140d324c5: mov r14, qword ptr [rbp - 0x30]
    r14 = v20499;

    // 0x140d324c9: imul rdx, r14
    rdx = t386;

    // 0x140d324cd: sub rsi, rdx
    rsi = t387;

    // 0x140d324d0: add rdi, rdx
    rdi = t388;

    // 0x140d324dd: add rax, rdi
    rax = t389;

    // 0x140d324e4: add rax, rsi
    rax = v23000;

    // 0x140d324ef: mov rax, qword ptr [rbp - 0x58]
    rax = v22527;

    // 0x140d324ff: or rax, r9
    rax = t390;

    // 0x140d3250c: imul rcx, rax
    rcx = t391;

    // 0x140d3251a: mul rdx
    rax = t392;
    rdx = t393;

    // 0x140d3251d: or rdx, rcx
    rdx = t394;

    // 0x140d3252a: add rax, rcx
    rax = t395;

    // 0x140d32537: adc rcx, rdx
    rcx = t396;

    // 0x140d3253a: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v16536;

    // 0x140d32545: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v16523;

    // 0x140d32553: add rdx, rsi
    rdx = v23102;

    // 0x140d32556: add rdx, rcx
    rdx = v23096;

    // 0x140d3257f: mov r8, qword ptr [rbp - 0x108]
    r8 = v16315;

    // 0x140d32586: mov rdi, qword ptr [rbp - 0x150]
    rdi = v20081;

    // 0x140d325a1: imul rdx, rax
    rdx = v23184;

    // 0x140d325af: mov r9, qword ptr [rbp - 0x40]
    r9 = v19760;

    // 0x140d325b3: imul rax, r9
    rax = v23198;

    // 0x140d325b7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v16393;

    // 0x140d325e4: mov r10, qword ptr [rbp - 0x28]
    r10 = v20324;

    // 0x140d325e8: imul rdi, r10
    rdi = v23234;

    // 0x140d32616: imul rcx, r9
    rcx = v23306;

    // 0x140d3262c: sub rcx, rdx
    rcx = v23308;

    // 0x140d32640: sub rcx, rsi
    rcx = v23326;

    // 0x140d32643: mov rdi, rcx
    rdi = v23348;

    // 0x140d3264a: sub rcx, rdi
    rcx = v23348;

    // 0x140d3265a: imul r8, r10
    r8 = v23372;

    // 0x140d3266e: imul r9, r14
    r9 = t397;

    // 0x140d32672: sub rcx, r9
    rcx = t398;

    // 0x140d3267f: add r10, rcx
    r10 = t399;

    // 0x140d32686: add rax, rdx
    rax = v23208;

    // 0x140d32689: add rax, rsi
    rax = v23428;

    // 0x140d3268c: add rax, rdi
    rax = v23436;

    // 0x140d32692: add rax, r9
    rax = t400;

    // 0x140d32695: add rax, r10
    rax = v23460;

    // 0x140d32698: add rax, qword ptr [rbp - 0x48]
    rax = t401;

    // 0x140d326a6: add rcx, rax
    rcx = t402;

    // 0x140d326b0: pop rbp
    rbp = v16067;

    // 0x14045b445: mov rsp, r12
    rsp = v22792;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v21248;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v21465;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v21568;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v21591;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10437;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v21882;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v22140;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v22177;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v22243;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10455;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v22317;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10461;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10859;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10469;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t403;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v23012;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v23552;

    // 0x14038d0c9: pop rax
    rax = v23821;

    // 0x14038d18b: pop rbx
    rbx = v23570;

    // 0x14038d18c: pop rax
    rax = v23868;

    // 0x14038d18d: ret
    rsp = 0x7fff001fee30;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t404;
    *(uint8_t*)0x7fff001fee4e = t405;
    *(uint8_t*)0x7fff001fee4d = t406;
    *(uint8_t*)0x7fff001fee4c = t407;
    *(uint8_t*)0x7fff001fee4b = t408;
    *(uint8_t*)0x7fff001fee4a = t409;
    *(uint8_t*)0x7fff001fee49 = t410;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t411;
    *(uint8_t*)0x7fff001fee76 = t412;
    *(uint8_t*)0x7fff001fee75 = t413;
    *(uint8_t*)0x7fff001fee74 = t414;
    *(uint8_t*)0x7fff001fee73 = t415;
    *(uint8_t*)0x7fff001fee72 = t416;
    *(uint8_t*)0x7fff001fee71 = t417;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t418;
    *(uint8_t*)0x7fff001fee96 = t419;
    *(uint8_t*)0x7fff001fee95 = t420;
    *(uint8_t*)0x7fff001fee94 = t421;
    *(uint8_t*)0x7fff001fee93 = t422;
    *(uint8_t*)0x7fff001fee92 = t423;
    *(uint8_t*)0x7fff001fee91 = t424;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t425;
    *(uint8_t*)0x7fff001feece = t426;
    *(uint8_t*)0x7fff001feecd = t427;
    *(uint8_t*)0x7fff001feecc = t428;
    *(uint8_t*)0x7fff001feecb = t429;
    *(uint8_t*)0x7fff001feeca = t430;
    *(uint8_t*)0x7fff001feec9 = t431;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t432;
    *(uint8_t*)0x7fff001fee26 = t433;
    *(uint8_t*)0x7fff001fee25 = t434;
    *(uint8_t*)0x7fff001fee24 = t435;
    *(uint8_t*)0x7fff001fee23 = t436;
    *(uint8_t*)0x7fff001fee22 = t437;
    *(uint8_t*)0x7fff001fee21 = t438;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t439;
    *(uint8_t*)0x7fff001fef2e = t440;
    *(uint8_t*)0x7fff001fef2d = t441;
    *(uint8_t*)0x7fff001fef2c = t442;
    *(uint8_t*)0x7fff001fef2b = t443;
    *(uint8_t*)0x7fff001fef2a = t444;
    *(uint8_t*)0x7fff001fef29 = t445;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t446;
    *(uint8_t*)0x7fff001fef3e = t447;
    *(uint8_t*)0x7fff001fef3d = t448;
    *(uint8_t*)0x7fff001fef3c = t449;
    *(uint8_t*)0x7fff001fef3b = t450;
    *(uint8_t*)0x7fff001fef3a = t451;
    *(uint8_t*)0x7fff001fef39 = t452;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t453;
    *(uint8_t*)0x7fff001fef46 = t454;
    *(uint8_t*)0x7fff001fef45 = t455;
    *(uint8_t*)0x7fff001fef44 = t456;
    *(uint8_t*)0x7fff001fef43 = t457;
    *(uint8_t*)0x7fff001fef42 = t458;
    *(uint8_t*)0x7fff001fef41 = t459;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t460;
    *(uint8_t*)0x7fff001fef66 = t461;
    *(uint8_t*)0x7fff001fef65 = t462;
    *(uint8_t*)0x7fff001fef64 = t463;
    *(uint8_t*)0x7fff001fef63 = t464;
    *(uint8_t*)0x7fff001fef62 = t465;
    *(uint8_t*)0x7fff001fef61 = t466;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t467;
    *(uint8_t*)0x7fff001fef96 = t468;
    *(uint8_t*)0x7fff001fef95 = t469;
    *(uint8_t*)0x7fff001fef94 = t470;
    *(uint8_t*)0x7fff001fef93 = t471;
    *(uint8_t*)0x7fff001fef92 = t472;
    *(uint8_t*)0x7fff001fef91 = t473;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t474;
    *(uint8_t*)0x7fff001fef9e = t475;
    *(uint8_t*)0x7fff001fef9d = t476;
    *(uint8_t*)0x7fff001fef9c = t477;
    *(uint8_t*)0x7fff001fef9b = t478;
    *(uint8_t*)0x7fff001fef9a = t479;
    *(uint8_t*)0x7fff001fef99 = t480;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140482925: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14241b8cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14241b8e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c48b68: push rbp
    *(uint8_t*)0x7fff001fee37 = t460;
    *(uint8_t*)0x7fff001fee36 = t461;
    *(uint8_t*)0x7fff001fee35 = t462;
    *(uint8_t*)0x7fff001fee34 = t463;
    *(uint8_t*)0x7fff001fee33 = t464;
    *(uint8_t*)0x7fff001fee32 = t465;
    *(uint8_t*)0x7fff001fee31 = t466;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c48b77: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x140c48b83: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t488;
    *(uint8_t*)0x7fff001fedee = t489;
    *(uint8_t*)0x7fff001feded = t490;
    *(uint8_t*)0x7fff001fedec = t491;
    *(uint8_t*)0x7fff001fedeb = t492;
    *(uint8_t*)0x7fff001fedea = t493;
    *(uint8_t*)0x7fff001fede9 = t494;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x140c48b8c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t495;
    *(uint8_t*)0x7fff001fede6 = t496;
    *(uint8_t*)0x7fff001fede5 = t497;
    *(uint8_t*)0x7fff001fede4 = t498;
    *(uint8_t*)0x7fff001fede3 = t499;
    *(uint8_t*)0x7fff001fede2 = t500;
    *(uint8_t*)0x7fff001fede1 = t501;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x140c48bbe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb411c415df072b0d;

    // 0x140c48bc4: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v2863;

    // 0x140c48bd7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb411c415df072b0e;

    // 0x140c48bda: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v2835;

    // 0x140c48be4: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v2904;

    // 0x140c48bf2: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t502;
    *(uint8_t*)0x7fff001fed06 = t503;
    *(uint8_t*)0x7fff001fed05 = t504;
    *(uint8_t*)0x7fff001fed04 = t505;
    *(uint8_t*)0x7fff001fed03 = t506;
    *(uint8_t*)0x7fff001fed02 = t507;
    *(uint8_t*)0x7fff001fed01 = t508;
    *(uint64_t*)0x7fff001fed00 = v2833;

    // 0x140c48c11: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t509;
    *(uint8_t*)0x7fff001fed16 = t510;
    *(uint8_t*)0x7fff001fed15 = t511;
    *(uint8_t*)0x7fff001fed14 = t512;
    *(uint8_t*)0x7fff001fed13 = t513;
    *(uint8_t*)0x7fff001fed12 = t514;
    *(uint8_t*)0x7fff001fed11 = t515;
    *(uint64_t*)0x7fff001fed10 = v2958;

    // 0x140c48c32: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2993;

    // 0x140c48c3e: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3006;

    // 0x140c48c4d: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3019;

    // 0x140c48c59: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t516;
    *(uint8_t*)0x7fff001fec6e = t517;
    *(uint8_t*)0x7fff001fec6d = t518;
    *(uint8_t*)0x7fff001fec6c = t519;
    *(uint8_t*)0x7fff001fec6b = t520;
    *(uint8_t*)0x7fff001fec6a = t521;
    *(uint8_t*)0x7fff001fec69 = t522;
    *(uint64_t*)0x7fff001fec68 = v3032;

    // 0x140c48c68: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3045;

    // 0x140c48c77: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3058;

    // 0x140c48c86: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t523;
    *(uint8_t*)0x7fff001fec4e = t524;
    *(uint8_t*)0x7fff001fec4d = t525;
    *(uint8_t*)0x7fff001fec4c = t526;
    *(uint8_t*)0x7fff001fec4b = t527;
    *(uint8_t*)0x7fff001fec4a = t528;
    *(uint8_t*)0x7fff001fec49 = t529;
    *(uint64_t*)0x7fff001fec48 = v3071;

    // 0x140c48c95: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3084;

    // 0x140c48ca4: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3097;

    // 0x140c48cc2: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3114;

    // 0x140c48d3c: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3244;

    // 0x140c48d50: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3264;

    // 0x140c48d5a: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t530;
    *(uint8_t*)0x7fff001fec76 = t531;
    *(uint8_t*)0x7fff001fec75 = t532;
    *(uint8_t*)0x7fff001fec74 = t533;
    *(uint8_t*)0x7fff001fec73 = t534;
    *(uint8_t*)0x7fff001fec72 = t535;
    *(uint8_t*)0x7fff001fec71 = t536;
    *(uint64_t*)0x7fff001fec70 = v3283;

    // 0x140c48d67: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3304;

    // 0x140c48d8a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3351;

    // 0x140c48d94: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3369;

    // 0x140c48dca: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3340;

    // 0x140c48de2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xad46c2ea0a6034fc;

    // 0x140c48de8: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3479;

    // 0x140c48df3: mov qword ptr [rbp - 0x1a8], rsi
    *(uint64_t*)0x7fff001fec88 = v3492;

    // 0x140c48e41: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3585;

    // 0x140c48e48: mov qword ptr [rbp - 0x188], rbx
    *(uint64_t*)0x7fff001feca8 = v3603;

    // 0x140c48ec1: mov qword ptr [rbp - 0x118], r14
    *(uint64_t*)0x7fff001fed18 = v3140;

    // 0x140c48eed: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3714;

    // 0x140c48f01: mov qword ptr [rbp - 0x1b8], r8
    *(uint64_t*)0x7fff001fec78 = v3823;

    // 0x140c48f0d: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v3848;

    // 0x140c48f53: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3928;

    // 0x140c48f6a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3950;

    // 0x140c48f82: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x140c48ff7: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4132;

    // 0x140c4901e: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3983;

    // 0x140c49037: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4209;

    // 0x140c4904b: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v4084;

    // 0x140c49079: mov qword ptr [rbp - 0x1b0], r12
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x140c490a0: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4321;

    // 0x140c49158: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4460;

    // 0x140c4918a: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v4582;

    // 0x140c491a3: mov dword ptr [rbp - 0x110], ebx
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x140c491ce: mov qword ptr [r12 + rdi], rdx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v4607;

    // 0x140c491e8: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c491f0: mov dword ptr [rbp - 0x10c], ecx
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x140c4921b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4765;

    // 0x140c4926c: cmp rsi, 8
    *(bytes<0>*)<sym> = t537;

    // 0x140c49270: adc r15d, 0
    *(bytes<0>*)<sym> = t538;

    // 0x140c49274: mov dword ptr [rax + r12], edx
    *(uint32_t*)0x7fff001fed30 = 0xe680a6a8;

    // 0x140c492f7: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf25783c62887078a;

    // 0x140c492ff: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140c49334: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v5003;

    // 0x140c49347: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc5ea1c805a97fc87;

    // 0x140c49350: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v5159;

    // 0x140c49397: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x32fa95dbc962f56f;

    // 0x140c4939f: mov dword ptr [rbp - 0x104], ecx
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x140c493ff: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5371;

    // 0x140c4941f: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v5421;

    // 0x140c49465: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v5494;

    // 0x140c494a8: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v5574;

    // 0x140c494bf: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4914;

    // 0x140c494d2: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffffe6a8;

    // 0x140c49563: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v5805;

    // 0x140c495c9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5910;

    // 0x140c4960d: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v5982;

    // 0x140c49624: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v6020;

    // 0x140c49652: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6071;

    // 0x140c49707: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v6287;

    // 0x140c4974f: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v6374;

    // 0x140c49783: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v6436;

    // 0x140c49791: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v6465;

    // 0x140c49804: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6607;

    // 0x140c49860: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v6708;

    // 0x140c4986d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6728;

    // 0x140c498fa: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6896;

    // 0x140c4990f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x140c49916: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t540;
    *(uint8_t*)0x7fff001fee2f = t540;

    // 0x140c49956: cmp r15, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x140c4995c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = t542;
    *(uint8_t*)0x7fff001fee2e = t542;

    // 0x140c49996: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7061;

    // 0x140c499ab: mov qword ptr [r9 + rax], rcx
    *(uint64_t*)0x7fff001ff008 = v7076;

    // 0x140c499b9: mov eax, edx
    *(bytes<0>*)<sym> = t543;

    // 0x140c499c8: cmp r15, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x140c499ff: movzx r9d, al
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x140c49a03: or r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t547;

    // 0x140c49a12: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v7205;

    // 0x140c49a5c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7309;

    // 0x140c49a63: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7333;

    // 0x140c49b01: mov qword ptr [rbp - 0x150], r11
    *(uint64_t*)0x7fff001fece0 = v7559;

    // 0x140c49b3a: cmp rdx, r8
    *(bytes<0>*)<sym> = v7591;

    // 0x140c49b6b: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v7702;

    // 0x140c49baa: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v7781;

    // 0x140c49bb9: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140c49bc0: cmp rdx, rax
    *(bytes<0>*)<sym> = v7779;

    // 0x140c49cd9: mov qword ptr [rbp - 0x148], r15
    *(uint64_t*)0x7fff001fece8 = v7696;

    // 0x140c49d18: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v8276;

    // 0x140c49d4b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8350;

    // 0x140c49d56: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v8372;

    // 0x140c49de0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8540;

    // 0x140c49e13: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t548;
    *(uint8_t*)0x7fff001fedc6 = t549;
    *(uint8_t*)0x7fff001fedc5 = t550;
    *(uint8_t*)0x7fff001fedc4 = t551;
    *(uint8_t*)0x7fff001fedc3 = t552;
    *(uint8_t*)0x7fff001fedc2 = t553;
    *(uint8_t*)0x7fff001fedc1 = t554;
    *(uint64_t*)0x7fff001fedc0 = v8597;

    // 0x140c49e30: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8624;

    // 0x140c4a0d4: movzx eax, al
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x140c4a19c: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v9644;

    // 0x140c4a1a7: mov qword ptr [r12 + 8], r10
    *(uint64_t*)0x7fff001fee48 = v9657;

    // 0x140c4a1b3: mov qword ptr [r12 + 0x30], r10
    *(uint64_t*)0x7fff001fee70 = v9670;

    // 0x140c4a1b8: mov qword ptr [r12 + 0x48], r15
    *(uint64_t*)0x7fff001fee88 = v8505;

    // 0x140c4a1c1: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t557;
    *(uint8_t*)0x7fff001fee96 = t558;
    *(uint8_t*)0x7fff001fee95 = t559;
    *(uint8_t*)0x7fff001fee94 = t560;
    *(uint8_t*)0x7fff001fee93 = t561;
    *(uint8_t*)0x7fff001fee92 = t562;
    *(uint8_t*)0x7fff001fee91 = t563;
    *(uint64_t*)0x7fff001fee90 = v9694;

    // 0x140c4a1ca: mov qword ptr [r12 + 0xa8], r10
    *(uint64_t*)0x7fff001feee8 = v9707;

    // 0x140c4a1d2: mov qword ptr [r12 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v8931;

    // 0x140c4a1da: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t564;
    *(uint8_t*)0x7fff001fef3e = t565;
    *(uint8_t*)0x7fff001fef3d = t566;
    *(uint8_t*)0x7fff001fef3c = t567;
    *(uint8_t*)0x7fff001fef3b = t568;
    *(uint8_t*)0x7fff001fef3a = t569;
    *(uint8_t*)0x7fff001fef39 = t570;
    *(uint64_t*)0x7fff001fef38 = v9127;

    // 0x140c4a1e2: mov qword ptr [r12 + 0x100], rbx
    *(uint64_t*)0x7fff001fef40 = v9274;

    // 0x140c4a1ea: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v9395;

    // 0x140c4a1f2: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v9585;

    // 0x140c4a1fa: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9598;

    // 0x140c4a241: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v9862;

    // 0x140c4a2a3: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9936;

    // 0x140c4a2ab: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v9949;

    // 0x140c4a361: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10155;

    // 0x140c4a376: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10176;

    // 0x14027bf43: cmp r8, 8
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x14027bf80: test r8, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v10417;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v10423;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v10427;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t578;
    *(uint8_t*)0x7fff001fee96 = t579;
    *(uint8_t*)0x7fff001fee95 = t580;
    *(uint8_t*)0x7fff001fee94 = t581;
    *(uint8_t*)0x7fff001fee93 = t582;
    *(uint8_t*)0x7fff001fee92 = t583;
    *(uint8_t*)0x7fff001fee91 = t584;
    *(uint64_t*)0x7fff001fee90 = v10429;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t585;
    *(uint8_t*)0x7fff001feece = t586;
    *(uint8_t*)0x7fff001feecd = t587;
    *(uint8_t*)0x7fff001feecc = t588;
    *(uint8_t*)0x7fff001feecb = t589;
    *(uint8_t*)0x7fff001feeca = t590;
    *(uint8_t*)0x7fff001feec9 = t591;
    *(uint64_t*)0x7fff001feec8 = v10437;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10495;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v10723;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v10737;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v10771;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v10784;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t592;
    *(uint8_t*)0x7fff001fee26 = t593;
    *(uint8_t*)0x7fff001fee25 = t594;
    *(uint8_t*)0x7fff001fee24 = t595;
    *(uint8_t*)0x7fff001fee23 = t596;
    *(uint8_t*)0x7fff001fee22 = t597;
    *(uint8_t*)0x7fff001fee21 = t598;
    *(uint64_t*)0x7fff001fee20 = v10467;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v10846;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t599;
    *(uint8_t*)0x7fff001fef2e = t600;
    *(uint8_t*)0x7fff001fef2d = t601;
    *(uint8_t*)0x7fff001fef2c = t602;
    *(uint8_t*)0x7fff001fef2b = t603;
    *(uint8_t*)0x7fff001fef2a = t604;
    *(uint8_t*)0x7fff001fef29 = t605;
    *(uint64_t*)0x7fff001fef28 = v10447;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v10862;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t606;
    *(uint8_t*)0x7fff001fef3e = t607;
    *(uint8_t*)0x7fff001fef3d = t608;
    *(uint8_t*)0x7fff001fef3c = t609;
    *(uint8_t*)0x7fff001fef3b = t610;
    *(uint8_t*)0x7fff001fef3a = t611;
    *(uint8_t*)0x7fff001fef39 = t612;
    *(uint64_t*)0x7fff001fef38 = v10451;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef40 = v10453;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10455;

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
    *(uint64_t*)0x7fff001fef60 = v10459;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v10461;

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
    *(uint8_t*)0x7fff001fef97 = t613;
    *(uint8_t*)0x7fff001fef96 = t614;
    *(uint8_t*)0x7fff001fef95 = t615;
    *(uint8_t*)0x7fff001fef94 = t616;
    *(uint8_t*)0x7fff001fef93 = t617;
    *(uint8_t*)0x7fff001fef92 = t618;
    *(uint8_t*)0x7fff001fef91 = t619;
    *(uint64_t*)0x7fff001fef90 = v10859;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t620;
    *(uint8_t*)0x7fff001fef9e = t621;
    *(uint8_t*)0x7fff001fef9d = t622;
    *(uint8_t*)0x7fff001fef9c = t623;
    *(uint8_t*)0x7fff001fef9b = t624;
    *(uint8_t*)0x7fff001fef9a = t625;
    *(uint8_t*)0x7fff001fef99 = t626;
    *(uint64_t*)0x7fff001fef98 = v10469;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t627;
    *(uint8_t*)0x7fff001fefb6 = t628;
    *(uint8_t*)0x7fff001fefb5 = t629;
    *(uint8_t*)0x7fff001fefb4 = t630;
    *(uint8_t*)0x7fff001fefb3 = t631;
    *(uint8_t*)0x7fff001fefb2 = t632;
    *(uint8_t*)0x7fff001fefb1 = t633;
    *(uint64_t*)0x7fff001fefb0 = v10473;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403f5b4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11133;

    // 0x1401dca30: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11166;

    // 0x1401dca3e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11185;

    // 0x1401dca53: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v11200;

    // 0x140ce908b: push rbp
    *(uint64_t*)0x7fff001fee30 = v10459;

    // 0x140ce909a: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v11261;

    // 0x140ce90a6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11274;

    // 0x140ce90b5: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v11287;

    // 0x140ce90d0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfd54e322801d4c1d;

    // 0x140ce90d6: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v11327;

    // 0x140ce90ea: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfd54e322801d4c1e;

    // 0x140ce90ff: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v11357;

    // 0x140ce9122: mov qword ptr [rbp - 0x108], rdi
    *(uint64_t*)0x7fff001fed28 = v11407;

    // 0x140ce9129: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v11129;

    // 0x140ce9135: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v11437;

    // 0x140ce913e: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t634;
    *(uint8_t*)0x7fff001fedfe = t635;
    *(uint8_t*)0x7fff001fedfd = t636;
    *(uint8_t*)0x7fff001fedfc = t637;
    *(uint8_t*)0x7fff001fedfb = t638;
    *(uint8_t*)0x7fff001fedfa = t639;
    *(uint8_t*)0x7fff001fedf9 = t640;
    *(uint64_t*)0x7fff001fedf8 = v11450;

    // 0x140ce914a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t641;
    *(uint8_t*)0x7fff001fee1e = t642;
    *(uint8_t*)0x7fff001fee1d = t643;
    *(uint8_t*)0x7fff001fee1c = t644;
    *(uint8_t*)0x7fff001fee1b = t645;
    *(uint8_t*)0x7fff001fee1a = t646;
    *(uint8_t*)0x7fff001fee19 = t647;
    *(uint64_t*)0x7fff001fee18 = v11463;

    // 0x140ce9156: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v11476;

    // 0x140ce9162: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v11489;

    // 0x140ce9171: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v11502;

    // 0x140ce9180: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t648;
    *(uint8_t*)0x7fff001fed46 = t649;
    *(uint8_t*)0x7fff001fed45 = t650;
    *(uint8_t*)0x7fff001fed44 = t651;
    *(uint8_t*)0x7fff001fed43 = t652;
    *(uint8_t*)0x7fff001fed42 = t653;
    *(uint8_t*)0x7fff001fed41 = t654;
    *(uint64_t*)0x7fff001fed40 = v11515;

    // 0x140ce918f: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v11528;

    // 0x140ce919b: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v11541;

    // 0x140ce91aa: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v11554;

    // 0x140ce91b9: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t655;
    *(uint8_t*)0x7fff001fed0e = t656;
    *(uint8_t*)0x7fff001fed0d = t657;
    *(uint8_t*)0x7fff001fed0c = t658;
    *(uint8_t*)0x7fff001fed0b = t659;
    *(uint8_t*)0x7fff001fed0a = t660;
    *(uint8_t*)0x7fff001fed09 = t661;
    *(uint64_t*)0x7fff001fed08 = v11567;

    // 0x140ce91c8: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v11580;

    // 0x140ce91d7: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11593;

    // 0x140ce91de: mov byte ptr [rcx + rax], dl
    *(uint8_t*)0x600000000400 = 0x0;

    // 0x140ce92b8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xbb;
    *(uint8_t*)0x7fff001fed26 = 0xcf;
    *(uint8_t*)0x7fff001fed25 = 0xe7;
    *(uint8_t*)0x7fff001fed24 = 0xf3;
    *(uint8_t*)0x7fff001fed23 = 0xff;
    *(uint8_t*)0x7fff001fed22 = 0x7f;
    *(uint8_t*)0x7fff001fed21 = 0xbd;
    *(uint64_t*)0x7fff001fed20 = v11843;

    // 0x140ce92fe: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v11923;

    // 0x140ce9316: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v11945;

    // 0x140ce932a: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v11637;

    // 0x140ce935b: cmp r15, r9
    *(bytes<0>*)<sym> = 0x95d1eaf349a4b130;

    // 0x140ce9362: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12048;

    // 0x140ce9370: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12063;

    // 0x140ce944a: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v12325;

    // 0x140ce9480: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v12307;

    // 0x140ce9496: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v12423;

    // 0x140ce94e2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ce94e8: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v12527;

    // 0x140ce94fd: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12544;

    // 0x140ce952e: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v12618;

    // 0x140ce965f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12964;

    // 0x140ce96a9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdf99c0ed450fdcc5;

    // 0x140ce96b9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13071;

    // 0x140ce96ca: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v12102;

    // 0x140ce96f3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed63 = 0x15;
    *(uint8_t*)0x7fff001fed62 = 0xdd;
    *(uint8_t*)0x7fff001fed61 = 0x45;
    *(uint64_t*)0x7fff001fed60 = v13153;

    // 0x140ce9741: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v13252;

    // 0x140ce9751: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13274;

    // 0x140ce9863: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v13272;

    // 0x140ce9879: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13621;

    // 0x140ce988f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v13666;

    // 0x140ce98c0: mov qword ptr [rbx + rcx], r11
    *(uint64_t*)0x7fff001fed88 = v12743;

    // 0x140ce98c7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13734;

    // 0x140ce98f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13808;

    // 0x140ce9a0e: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v14133;

    // 0x140ce9a78: mov ecx, r14d
    *(bytes<0>*)<sym> = t662;

    // 0x140ce9a85: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v14308;

    // 0x140ce9b7b: or r8d, edi
    *(bytes<0>*)<sym> = t663;

    // 0x140ce9b7e: and r8d, eax
    *(bytes<0>*)<sym> = t664;

    // 0x140ce9ba7: and r8d, eax
    *(bytes<0>*)<sym> = t665;

    // 0x140ce9baa: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t666;
    *(uint8_t*)0x7fff001fedc6 = t667;
    *(uint8_t*)0x7fff001fedc5 = t668;
    *(uint8_t*)0x7fff001fedc4 = t669;
    *(uint8_t*)0x7fff001fedc3 = t670;
    *(uint8_t*)0x7fff001fedc2 = t671;
    *(uint8_t*)0x7fff001fedc1 = t672;
    *(uint64_t*)0x7fff001fedc0 = v14659;

    // 0x140ce9bd4: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t673;
    *(uint8_t*)0x7fff001fedce = t674;
    *(uint8_t*)0x7fff001fedcd = t675;
    *(uint8_t*)0x7fff001fedcc = t676;
    *(uint8_t*)0x7fff001fedcb = t677;
    *(uint8_t*)0x7fff001fedca = t678;
    *(uint8_t*)0x7fff001fedc9 = t679;
    *(uint64_t*)0x7fff001fedc8 = v14702;

    // 0x140ce9be7: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v14735;

    // 0x140ce9c15: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t680;
    *(uint8_t*)0x7fff001fedfe = t681;
    *(uint8_t*)0x7fff001fedfd = t682;
    *(uint8_t*)0x7fff001fedfc = t683;
    *(uint8_t*)0x7fff001fedfb = t684;
    *(uint8_t*)0x7fff001fedfa = t685;
    *(uint8_t*)0x7fff001fedf9 = t686;
    *(uint64_t*)0x7fff001fedf8 = v14790;

    // 0x140ce9c78: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v14893;

    // 0x140ce9d3f: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v14581;

    // 0x140ce9e2f: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v15361;

    // 0x140ce9e37: or r13d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t687;

    // 0x140ce9ece: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v15514;

    // 0x140ce9ed2: mov qword ptr [r12 + 8], rbx
    *(uint64_t*)0x7fff001fee48 = v14583;

    // 0x140ce9edb: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t688;
    *(uint8_t*)0x7fff001fee8e = t689;
    *(uint8_t*)0x7fff001fee8d = t690;
    *(uint8_t*)0x7fff001fee8c = t691;
    *(uint8_t*)0x7fff001fee8b = t692;
    *(uint8_t*)0x7fff001fee8a = t693;
    *(uint8_t*)0x7fff001fee89 = t694;
    *(uint64_t*)0x7fff001fee88 = v15538;

    // 0x140ce9ee4: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t695;
    *(uint8_t*)0x7fff001fee96 = t696;
    *(uint8_t*)0x7fff001fee95 = t697;
    *(uint8_t*)0x7fff001fee94 = t698;
    *(uint8_t*)0x7fff001fee93 = t699;
    *(uint8_t*)0x7fff001fee92 = t700;
    *(uint8_t*)0x7fff001fee91 = t701;
    *(uint64_t*)0x7fff001fee90 = v15551;

    // 0x140ce9eed: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v15564;

    // 0x140ce9ef5: mov qword ptr [r12 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v15143;

    // 0x140ce9efd: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t702;
    *(uint8_t*)0x7fff001fef3e = t703;
    *(uint8_t*)0x7fff001fef3d = t704;
    *(uint8_t*)0x7fff001fef3c = t705;
    *(uint8_t*)0x7fff001fef3b = t706;
    *(uint8_t*)0x7fff001fef3a = t707;
    *(uint8_t*)0x7fff001fef39 = t708;
    *(uint64_t*)0x7fff001fef38 = v15167;

    // 0x140ce9f05: mov qword ptr [r12 + 0x100], rcx
    *(uint64_t*)0x7fff001fef40 = v15258;

    // 0x140ce9f11: mov qword ptr [r12 + 0x120], rcx
    *(uint64_t*)0x7fff001fef60 = v15610;

    // 0x140ce9f19: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v15459;

    // 0x140ce9f21: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v15478;

    // 0x140ce9f33: and esi, r14d
    *(bytes<0>*)<sym> = t709;

    // 0x140ce9f44: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t710;
    *(uint8_t*)0x7fff001fefb6 = t711;
    *(uint8_t*)0x7fff001fefb5 = t712;
    *(uint8_t*)0x7fff001fefb4 = t713;
    *(uint8_t*)0x7fff001fefb3 = t714;
    *(uint8_t*)0x7fff001fefb2 = t715;
    *(uint8_t*)0x7fff001fefb1 = t716;
    *(uint64_t*)0x7fff001fefb0 = v15677;

    // 0x140ce9fac: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v15749;

    // 0x140ce9fb4: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v15768;

    // 0x140cea011: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v15866;

    // 0x140d30ef4: push rbp
    *(uint64_t*)0x7fff001fee30 = v16067;

    // 0x140d30f0a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t717;
    *(uint8_t*)0x7fff001fee1e = t718;
    *(uint8_t*)0x7fff001fee1d = t719;
    *(uint8_t*)0x7fff001fee1c = t720;
    *(uint8_t*)0x7fff001fee1b = t721;
    *(uint8_t*)0x7fff001fee1a = t722;
    *(uint8_t*)0x7fff001fee19 = t723;
    *(uint64_t*)0x7fff001fee18 = v16096;

    // 0x140d30f16: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v16109;

    // 0x140d30f31: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3e5ab6513b44bbca;

    // 0x140d30f3a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16141;

    // 0x140d30f4e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t724;
    *(uint8_t*)0x7fff001fee16 = t725;
    *(uint8_t*)0x7fff001fee15 = t726;
    *(uint8_t*)0x7fff001fee14 = t727;
    *(uint8_t*)0x7fff001fee13 = t728;
    *(uint8_t*)0x7fff001fee12 = t729;
    *(uint8_t*)0x7fff001fee11 = t730;
    *(uint64_t*)0x7fff001fee10 = v16160;

    // 0x140d30f56: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t731;
    *(uint8_t*)0x7fff001fee26 = t732;
    *(uint8_t*)0x7fff001fee25 = t733;
    *(uint8_t*)0x7fff001fee24 = t734;
    *(uint8_t*)0x7fff001fee23 = t735;
    *(uint8_t*)0x7fff001fee22 = t736;
    *(uint8_t*)0x7fff001fee21 = t737;
    *(uint64_t*)0x7fff001fee20 = v16178;

    // 0x140d30f64: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t738;
    *(uint8_t*)0x7fff001fee06 = t739;
    *(uint8_t*)0x7fff001fee05 = t740;
    *(uint8_t*)0x7fff001fee04 = t741;
    *(uint8_t*)0x7fff001fee03 = t742;
    *(uint8_t*)0x7fff001fee02 = t743;
    *(uint8_t*)0x7fff001fee01 = t744;
    *(uint64_t*)0x7fff001fee00 = v16200;

    // 0x140d30f68: cmp rcx, rax
    *(bytes<0>*)<sym> = t745;

    // 0x140d30f6b: adc edx, 0
    *(bytes<0>*)<sym> = t746;

    // 0x140d30f78: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16249;

    // 0x140d30fa8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xd3;
    *(uint8_t*)0x7fff001fed2e = 0xc5;
    *(uint8_t*)0x7fff001fed2d = 0xcb;
    *(uint8_t*)0x7fff001fed2c = 0xdd;
    *(uint8_t*)0x7fff001fed2b = 0xe;
    *(uint8_t*)0x7fff001fed2a = 0xcc;
    *(uint8_t*)0x7fff001fed29 = 0x53;
    *(uint64_t*)0x7fff001fed28 = v16315;

    // 0x140d30fb4: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x82;
    *(uint8_t*)0x7fff001fecc6 = 0x3d;
    *(uint8_t*)0x7fff001fecc5 = 0xf2;
    *(uint8_t*)0x7fff001fecc4 = 0x35;
    *(uint8_t*)0x7fff001fecc3 = 0x4;
    *(uint8_t*)0x7fff001fecc2 = 0xbc;
    *(uint8_t*)0x7fff001fecc1 = 0x74;
    *(uint64_t*)0x7fff001fecc0 = v16328;

    // 0x140d30fc0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16341;

    // 0x140d30fcc: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t747;
    *(uint8_t*)0x7fff001feca6 = t748;
    *(uint8_t*)0x7fff001feca5 = t749;
    *(uint8_t*)0x7fff001feca4 = t750;
    *(uint8_t*)0x7fff001feca3 = t751;
    *(uint8_t*)0x7fff001feca2 = t752;
    *(uint8_t*)0x7fff001feca1 = t753;
    *(uint64_t*)0x7fff001feca0 = v16354;

    // 0x140d30fd8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t754;
    *(uint8_t*)0x7fff001fed56 = t755;
    *(uint8_t*)0x7fff001fed55 = t756;
    *(uint8_t*)0x7fff001fed54 = t757;
    *(uint8_t*)0x7fff001fed53 = t758;
    *(uint8_t*)0x7fff001fed52 = t759;
    *(uint8_t*)0x7fff001fed51 = t760;
    *(uint64_t*)0x7fff001fed50 = v16367;

    // 0x140d30fe7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v16380;

    // 0x140d30ff3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v16393;

    // 0x140d31002: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t761;
    *(uint8_t*)0x7fff001fec9e = t762;
    *(uint8_t*)0x7fff001fec9d = t763;
    *(uint8_t*)0x7fff001fec9c = t764;
    *(uint8_t*)0x7fff001fec9b = t765;
    *(uint8_t*)0x7fff001fec9a = t766;
    *(uint8_t*)0x7fff001fec99 = t767;
    *(uint64_t*)0x7fff001fec98 = v16406;

    // 0x140d31011: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t768;
    *(uint8_t*)0x7fff001fec8e = t769;
    *(uint8_t*)0x7fff001fec8d = t770;
    *(uint8_t*)0x7fff001fec8c = t771;
    *(uint8_t*)0x7fff001fec8b = t772;
    *(uint8_t*)0x7fff001fec8a = t773;
    *(uint8_t*)0x7fff001fec89 = t774;
    *(uint64_t*)0x7fff001fec88 = v16419;

    // 0x140d31020: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v16432;

    // 0x140d3102f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v16445;

    // 0x140d3103e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t775;
    *(uint8_t*)0x7fff001fee0e = t776;
    *(uint8_t*)0x7fff001fee0d = t777;
    *(uint8_t*)0x7fff001fee0c = t778;
    *(uint8_t*)0x7fff001fee0b = t779;
    *(uint8_t*)0x7fff001fee0a = t780;
    *(uint8_t*)0x7fff001fee09 = t781;
    *(uint64_t*)0x7fff001fee08 = v16458;

    // 0x140d3104a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t782;
    *(uint8_t*)0x7fff001fed36 = t783;
    *(uint8_t*)0x7fff001fed35 = t784;
    *(uint8_t*)0x7fff001fed34 = t785;
    *(uint8_t*)0x7fff001fed33 = t786;
    *(uint8_t*)0x7fff001fed32 = t787;
    *(uint8_t*)0x7fff001fed31 = t788;
    *(uint64_t*)0x7fff001fed30 = v16471;

    // 0x140d31059: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v16484;

    // 0x140d31068: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v16497;

    // 0x140d31077: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t789;
    *(uint8_t*)0x7fff001fec76 = t790;
    *(uint8_t*)0x7fff001fec75 = t791;
    *(uint8_t*)0x7fff001fec74 = t792;
    *(uint8_t*)0x7fff001fec73 = t793;
    *(uint8_t*)0x7fff001fec72 = t794;
    *(uint8_t*)0x7fff001fec71 = t795;
    *(uint64_t*)0x7fff001fec70 = v16510;

    // 0x140d31086: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16523;

    // 0x140d31095: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16536;

    // 0x140d31134: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint32_t*)0x7fff001fedc4 = 0x1;

    // 0x140d31166: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v16691;

    // 0x140d3117c: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v16803;

    // 0x140d311ce: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v16908;

    // 0x140d31244: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16549;

    // 0x140d31270: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v17008;

    // 0x140d312ae: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v17177;

    // 0x140d312c2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x76ab1f9b30f39fc9;

    // 0x140d312e4: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17238;

    // 0x140d3134a: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v17350;

    // 0x140d31357: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x61;
    *(uint8_t*)0x7fff001fecde = 0xac;
    *(uint8_t*)0x7fff001fecdd = 0x10;
    *(uint8_t*)0x7fff001fecdc = 0x8c;
    *(uint8_t*)0x7fff001fecdb = 0x91;
    *(uint8_t*)0x7fff001fecda = 0xae;
    *(uint8_t*)0x7fff001fecd9 = 0x41;
    *(uint64_t*)0x7fff001fecd8 = v17369;

    // 0x140d31383: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x66;
    *(uint8_t*)0x7fff001fed4e = 0x92;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0xea;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v17428;

    // 0x140d313e2: mov dword ptr [r11 + rdi], r8d
    *(uint32_t*)0x7fff001fed10 = 0x9633e0ea;

    // 0x140d31435: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x75;
    *(uint8_t*)0x7fff001fecbe = 0xaf;
    *(uint8_t*)0x7fff001fecbd = 0x71;
    *(uint8_t*)0x7fff001fecbc = 0x9f;
    *(uint8_t*)0x7fff001fecbb = 0xe;
    *(uint8_t*)0x7fff001fecba = 0x9f;
    *(uint8_t*)0x7fff001fecb9 = 0x1;
    *(uint64_t*)0x7fff001fecb8 = v17649;

    // 0x140d31446: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
    *(uint64_t*)0x7fff001fecb0 = v17670;

    // 0x140d31558: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xfd;
    *(uint64_t*)0x7fff001fed88 = v17340;

    // 0x140d31580: movdqu xmmword ptr [rsi + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint8_t*)0x7fff001fed17 = 0x75;
    *(uint8_t*)0x7fff001fed16 = 0xaf;
    *(uint8_t*)0x7fff001fed15 = 0x71;
    *(uint8_t*)0x7fff001fed14 = 0x9f;
    *(uint8_t*)0x7fff001fed13 = 0xe;
    *(uint8_t*)0x7fff001fed12 = 0x9f;
    *(uint8_t*)0x7fff001fed11 = 0x1;
    *(uint128_t*)0x7fff001fed10 = 0xffffffffffffffff75af719f0e9f0102;

    // 0x140d3158f: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xb3;
    *(uint8_t*)0x7fff001fedd6 = 0xda;
    *(uint8_t*)0x7fff001fedd5 = 0x8d;
    *(uint8_t*)0x7fff001fedd4 = 0xb4;
    *(uint8_t*)0x7fff001fedd3 = 0x43;
    *(uint8_t*)0x7fff001fedd2 = 0x49;
    *(uint8_t*)0x7fff001fedd1 = 0x66;
    *(uint64_t*)0x7fff001fedd0 = v16122;

    // 0x140d315f6: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18214;

    // 0x140d3161b: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x17 = t796;
    *(uint8_t*)0x16 = t797;
    *(uint8_t*)0x15 = t798;
    *(uint8_t*)0x14 = t799;
    *(uint8_t*)0x13 = t800;
    *(uint8_t*)0x12 = t801;
    *(uint8_t*)0x11 = t802;
    *(uint64_t*)0x10 = v18245;

    // 0x140d31633: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t803;
    *(uint8_t*)0x7fff001fed96 = t804;
    *(uint8_t*)0x7fff001fed95 = t805;
    *(uint8_t*)0x7fff001fed94 = t806;
    *(uint8_t*)0x7fff001fed93 = t807;
    *(uint8_t*)0x7fff001fed92 = t808;
    *(uint8_t*)0x7fff001fed91 = t809;
    *(uint64_t*)0x7fff001fed90 = v18272;

    // 0x140d31648: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t810;
    *(uint8_t*)0x7fff001fee1e = t811;
    *(uint8_t*)0x7fff001fee1d = t812;
    *(uint8_t*)0x7fff001fee1c = t813;
    *(uint8_t*)0x7fff001fee1b = t814;
    *(uint8_t*)0x7fff001fee1a = t815;
    *(uint8_t*)0x7fff001fee19 = t816;
    *(uint64_t*)0x7fff001fee18 = v18301;

    // 0x140d3164c: cmp rsi, rax
    *(bytes<0>*)<sym> = t817;

    // 0x140d3164f: adc edi, 0
    *(bytes<0>*)<sym> = t818;

    // 0x140d3167b: cmp r15, rsi
    *(bytes<0>*)<sym> = t819;

    // 0x140d3167e: mov r11d, edi
    *(bytes<0>*)<sym> = t820;

    // 0x140d31681: adc r11d, 0
    *(bytes<0>*)<sym> = t821;

    // 0x140d316a6: cmp rdx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t822;

    // 0x140d316ae: adc eax, 0
    *(bytes<0>*)<sym> = t823;

    // 0x140d316f3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v18558;

    // 0x140d31712: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v16094;

    // 0x140d3171f: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t824;
    *(uint8_t*)0x7fff001fecee = t825;
    *(uint8_t*)0x7fff001feced = t826;
    *(uint8_t*)0x7fff001fecec = t827;
    *(uint8_t*)0x7fff001feceb = t828;
    *(uint8_t*)0x7fff001fecea = t829;
    *(uint8_t*)0x7fff001fece9 = t830;
    *(uint64_t*)0x7fff001fece8 = v18365;

    // 0x140d31730: cmp r12, rcx
    *(bytes<0>*)<sym> = v18658;

    // 0x140d31733: adc r10d, 0
    *(bytes<0>*)<sym> = t831;

    // 0x140d31737: cmp rsi, 1
    *(bytes<0>*)<sym> = t832;

    // 0x140d3173b: adc r10d, -1
    *(bytes<0>*)<sym> = t833;

    // 0x140d3173f: sub r10d, edi
    *(bytes<0>*)<sym> = t834;

    // 0x140d317b0: cmp r12, rax
    *(bytes<0>*)<sym> = t835;

    // 0x140d317b6: mov r12d, ecx
    *(bytes<0>*)<sym> = t836;

    // 0x140d317b9: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t837;
    *(uint32_t*)0x7fff001fed64 = t836;

    // 0x140d317f1: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t838;
    *(uint8_t*)0x7fff001fed9e = t839;
    *(uint8_t*)0x7fff001fed9d = t840;
    *(uint8_t*)0x7fff001fed9c = t841;
    *(uint8_t*)0x7fff001fed9b = t842;
    *(uint8_t*)0x7fff001fed9a = t843;
    *(uint8_t*)0x7fff001fed99 = t844;
    *(uint64_t*)0x7fff001fed98 = v18820;

    // 0x140d31804: cmp r15, rax
    *(bytes<0>*)<sym> = t845;

    // 0x140d3180a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18948;

    // 0x140d3183d: mov eax, edx
    *(bytes<0>*)<sym> = t846;

    // 0x140d3184f: cmp r15, rcx
    *(bytes<0>*)<sym> = t847;

    // 0x140d3185a: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t848;

    // 0x140d31860: movzx eax, al
    *(bytes<0>*)<sym> = t849;
    *(bytes<0>*)<sym> = t850;

    // 0x140d31863: and eax, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x140d3187e: mov qword ptr [r13 + rdx], r14
    *(uint8_t*)0x7 = t824;
    *(uint8_t*)0x6 = t825;
    *(uint8_t*)0x5 = t826;
    *(uint8_t*)0x4 = t827;
    *(uint8_t*)0x3 = t828;
    *(uint8_t*)0x2 = t829;
    *(uint8_t*)0x1 = t830;
    *(uint64_t*)0x0 = v18365;

    // 0x140d318c0: mov qword ptr [rax + rdx], rbx
    *(uint64_t*)0x8 = v18526;

    // 0x140d318f4: cmp rdx, qword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t852;

    // 0x140d318ff: adc edx, 0
    *(bytes<0>*)<sym> = t853;

    // 0x140d31910: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t854;
    *(uint8_t*)0x7fff001fee06 = t855;
    *(uint8_t*)0x7fff001fee05 = t856;
    *(uint8_t*)0x7fff001fee04 = t857;
    *(uint8_t*)0x7fff001fee03 = t858;
    *(uint8_t*)0x7fff001fee02 = t859;
    *(uint8_t*)0x7fff001fee01 = t860;
    *(uint64_t*)0x7fff001fee00 = v19140;

    // 0x140d31917: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t861;
    *(uint8_t*)0x7fff001fee26 = t862;
    *(uint8_t*)0x7fff001fee25 = t863;
    *(uint8_t*)0x7fff001fee24 = t864;
    *(uint8_t*)0x7fff001fee23 = t865;
    *(uint8_t*)0x7fff001fee22 = t866;
    *(uint8_t*)0x7fff001fee21 = t867;
    *(uint64_t*)0x7fff001fee20 = v19283;

    // 0x140d31971: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t868;
    *(uint8_t*)0x7fff001fecf6 = t869;
    *(uint8_t*)0x7fff001fecf5 = t870;
    *(uint8_t*)0x7fff001fecf4 = t871;
    *(uint8_t*)0x7fff001fecf3 = t872;
    *(uint8_t*)0x7fff001fecf2 = t873;
    *(uint8_t*)0x7fff001fecf1 = t874;
    *(uint64_t*)0x7fff001fecf0 = v19411;

    // 0x140d319eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0x55;
    *(uint64_t*)0x7fff001fecf8 = v19539;

    // 0x140d31a99: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t875;
    *(uint8_t*)0x7fff001fee26 = t876;
    *(uint8_t*)0x7fff001fee25 = t877;
    *(uint8_t*)0x7fff001fee24 = t878;
    *(uint8_t*)0x7fff001fee23 = t879;
    *(uint8_t*)0x7fff001fee22 = t880;
    *(uint8_t*)0x7fff001fee21 = t881;
    *(uint64_t*)0x7fff001fee20 = v19734;

    // 0x140d31aac: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19760;

    // 0x140d31ac3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x12c71d94f3e3f5b3;

    // 0x140d31acc: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v19806;

    // 0x140d31b13: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5a39037153f6b391;

    // 0x140d31b64: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe5aa02d3773033ac;

    // 0x140d31b72: mov qword ptr [rbx + rdi], r14
    *(uint8_t*)0x7 = t882;
    *(uint8_t*)0x6 = t883;
    *(uint8_t*)0x5 = t884;
    *(uint8_t*)0x4 = t885;
    *(uint8_t*)0x3 = t886;
    *(uint8_t*)0x2 = t887;
    *(uint8_t*)0x1 = t888;
    *(uint64_t*)0x0 = v19989;

    // 0x140d31b7c: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140d31bab: mov qword ptr [r11 + rdi], r14
    *(uint8_t*)0xf = t882;
    *(uint8_t*)0xe = t883;
    *(uint8_t*)0xd = t884;
    *(uint8_t*)0xc = t885;
    *(uint8_t*)0xb = t886;
    *(uint8_t*)0xa = t887;
    *(uint8_t*)0x9 = t888;
    *(uint64_t*)0x8 = v19989;

    // 0x140d31bb9: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xc;
    *(uint8_t*)0x7fff001fece6 = 0xb;
    *(uint8_t*)0x7fff001fece5 = 0x5c;
    *(uint8_t*)0x7fff001fece4 = 0xc1;
    *(uint8_t*)0x7fff001fece3 = 0xcc;
    *(uint8_t*)0x7fff001fece2 = 0x6a;
    *(uint8_t*)0x7fff001fece1 = 0x1;
    *(uint64_t*)0x7fff001fece0 = v20081;

    // 0x140d31c06: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v20177;

    // 0x140d31c66: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v20305;

    // 0x140d31c74: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20324;

    // 0x140d31d02: and eax, edx
    *(bytes<0>*)<sym> = t889;

    // 0x140d31d04: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t890;
    *(uint8_t*)0x7fff001fee06 = t891;
    *(uint8_t*)0x7fff001fee05 = t892;
    *(uint8_t*)0x7fff001fee04 = t893;
    *(uint8_t*)0x7fff001fee03 = t894;
    *(uint8_t*)0x7fff001fee02 = t895;
    *(uint8_t*)0x7fff001fee01 = t896;
    *(uint64_t*)0x7fff001fee00 = v20499;

    // 0x140d31d1c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x64cc20673184bbe8;

    // 0x140d31d62: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe42ee441706776ae;

    // 0x140d31da4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x246a5efff6d595ee;

    // 0x140d31db5: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t897;
    *(uint8_t*)0x7fff001fed9e = t898;
    *(uint8_t*)0x7fff001fed9d = t899;
    *(uint8_t*)0x7fff001fed9c = t900;
    *(uint8_t*)0x7fff001fed9b = t901;
    *(uint8_t*)0x7fff001fed9a = t902;
    *(uint8_t*)0x7fff001fed99 = t903;
    *(uint64_t*)0x7fff001fed98 = v20705;

    // 0x140d31dfa: mov qword ptr [rcx + r8], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x55;
    *(uint64_t*)0x7fff001ff008 = v20762;

    // 0x140d31e4d: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v20841;

    // 0x140d31e54: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t904;
    *(uint8_t*)0x7fff001fedee = t905;
    *(uint8_t*)0x7fff001feded = t906;
    *(uint8_t*)0x7fff001fedec = t907;
    *(uint8_t*)0x7fff001fedeb = t908;
    *(uint8_t*)0x7fff001fedea = t909;
    *(uint8_t*)0x7fff001fede9 = t910;
    *(uint64_t*)0x7fff001fede8 = v20907;

    // 0x140d31ea3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20956;

    // 0x140d31ebd: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x99;
    *(uint8_t*)0x7fff001fed7e = 0x6d;
    *(uint8_t*)0x7fff001fed7d = 0xfd;
    *(uint8_t*)0x7fff001fed7c = 0xa0;
    *(uint8_t*)0x7fff001fed7b = 0x15;
    *(uint8_t*)0x7fff001fed7a = 0xc1;
    *(uint8_t*)0x7fff001fed79 = 0xe;
    *(uint64_t*)0x7fff001fed78 = v21001;

    // 0x140d31f53: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t911;
    *(uint8_t*)0x7fff001fee46 = t912;
    *(uint8_t*)0x7fff001fee45 = t913;
    *(uint8_t*)0x7fff001fee44 = t914;
    *(uint8_t*)0x7fff001fee43 = t915;
    *(uint8_t*)0x7fff001fee42 = t916;
    *(uint8_t*)0x7fff001fee41 = t917;
    *(uint64_t*)0x7fff001fee40 = v21258;

    // 0x140d31f57: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t918;
    *(uint8_t*)0x7fff001fee4e = t919;
    *(uint8_t*)0x7fff001fee4d = t920;
    *(uint8_t*)0x7fff001fee4c = t921;
    *(uint8_t*)0x7fff001fee4b = t922;
    *(uint8_t*)0x7fff001fee4a = t923;
    *(uint8_t*)0x7fff001fee49 = t924;
    *(uint64_t*)0x7fff001fee48 = v21248;

    // 0x140d31fc2: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21389;

    // 0x140d31fee: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t925;
    *(uint8_t*)0x7fff001fee76 = t926;
    *(uint8_t*)0x7fff001fee75 = t927;
    *(uint8_t*)0x7fff001fee74 = t928;
    *(uint8_t*)0x7fff001fee73 = t929;
    *(uint8_t*)0x7fff001fee72 = t930;
    *(uint8_t*)0x7fff001fee71 = t931;
    *(uint64_t*)0x7fff001fee70 = v21465;

    // 0x140d32012: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x140d32043: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t932;
    *(uint8_t*)0x7fff001fee8e = t933;
    *(uint8_t*)0x7fff001fee8d = t934;
    *(uint8_t*)0x7fff001fee8c = t935;
    *(uint8_t*)0x7fff001fee8b = t936;
    *(uint8_t*)0x7fff001fee8a = t937;
    *(uint8_t*)0x7fff001fee89 = t938;
    *(uint64_t*)0x7fff001fee88 = v21568;

    // 0x140d32053: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t939;
    *(uint8_t*)0x7fff001fee96 = t940;
    *(uint8_t*)0x7fff001fee95 = t941;
    *(uint8_t*)0x7fff001fee94 = t942;
    *(uint8_t*)0x7fff001fee93 = t943;
    *(uint8_t*)0x7fff001fee92 = t944;
    *(uint8_t*)0x7fff001fee91 = t945;
    *(uint64_t*)0x7fff001fee90 = v21591;

    // 0x140d320cb: lea ebx, [r8 + 1]
    *(bytes<0>*)<sym> = t946;

    // 0x140d320d6: cmp bl, 1
    *(bytes<0>*)<sym> = t947;

    // 0x140d320f7: movzx r8d, r8b
    *(bytes<0>*)<sym> = t948;
    *(bytes<0>*)<sym> = t949;

    // 0x140d32134: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t950;
    *(uint8_t*)0x7fff001fef2e = t951;
    *(uint8_t*)0x7fff001fef2d = t952;
    *(uint8_t*)0x7fff001fef2c = t953;
    *(uint8_t*)0x7fff001fef2b = t954;
    *(uint8_t*)0x7fff001fef2a = t955;
    *(uint8_t*)0x7fff001fef29 = t956;
    *(uint64_t*)0x7fff001fef28 = v21882;

    // 0x140d321ff: mov qword ptr [rdi + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t957;
    *(uint8_t*)0x7fff001fef36 = t958;
    *(uint8_t*)0x7fff001fef35 = t959;
    *(uint8_t*)0x7fff001fef34 = t960;
    *(uint8_t*)0x7fff001fef33 = t961;
    *(uint8_t*)0x7fff001fef32 = t962;
    *(uint8_t*)0x7fff001fef31 = t963;
    *(uint64_t*)0x7fff001fef30 = v22140;

    // 0x140d32229: mov qword ptr [rdi + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t964;
    *(uint8_t*)0x7fff001fef3e = t965;
    *(uint8_t*)0x7fff001fef3d = t966;
    *(uint8_t*)0x7fff001fef3c = t967;
    *(uint8_t*)0x7fff001fef3b = t968;
    *(uint8_t*)0x7fff001fef3a = t969;
    *(uint8_t*)0x7fff001fef39 = t970;
    *(uint64_t*)0x7fff001fef38 = v22177;

    // 0x140d32264: mov qword ptr [rdi + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t971;
    *(uint8_t*)0x7fff001fef46 = t972;
    *(uint8_t*)0x7fff001fef45 = t973;
    *(uint8_t*)0x7fff001fef44 = t974;
    *(uint8_t*)0x7fff001fef43 = t975;
    *(uint8_t*)0x7fff001fef42 = t976;
    *(uint8_t*)0x7fff001fef41 = t977;
    *(uint64_t*)0x7fff001fef40 = v22243;

    // 0x140d3233a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22432;

    // 0x140d3239a: mov qword ptr [rdi + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v22317;

    // 0x140d323a7: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22527;

    // 0x140d323db: and ecx, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t978;

    // 0x140d323e1: mov ebx, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t848;

    // 0x140d323eb: and ebx, r9d
    *(bytes<0>*)<sym> = t979;

    // 0x140d323ee: and ecx, ebx
    *(bytes<0>*)<sym> = t980;

    // 0x140d32431: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t981;
    *(uint8_t*)0x7fff001fefae = t982;
    *(uint8_t*)0x7fff001fefad = t983;
    *(uint8_t*)0x7fff001fefac = t984;
    *(uint8_t*)0x7fff001fefab = t985;
    *(uint8_t*)0x7fff001fefaa = t986;
    *(uint8_t*)0x7fff001fefa9 = t987;
    *(uint64_t*)0x7fff001fefa8 = v22784;

    // 0x140d32439: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t988;
    *(uint8_t*)0x7fff001fefa6 = t989;
    *(uint8_t*)0x7fff001fefa5 = t990;
    *(uint8_t*)0x7fff001fefa4 = t991;
    *(uint8_t*)0x7fff001fefa3 = t992;
    *(uint8_t*)0x7fff001fefa2 = t993;
    *(uint8_t*)0x7fff001fefa1 = t994;
    *(uint64_t*)0x7fff001fefa0 = v22776;

    // 0x140d324e7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t995;
    *(uint8_t*)0x7fff001fefb6 = t996;
    *(uint8_t*)0x7fff001fefb5 = t997;
    *(uint8_t*)0x7fff001fefb4 = t998;
    *(uint8_t*)0x7fff001fefb3 = t999;
    *(uint8_t*)0x7fff001fefb2 = t1000;
    *(uint8_t*)0x7fff001fefb1 = t1001;
    *(uint64_t*)0x7fff001fefb0 = v23012;

    // 0x140d32559: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v23119;

    // 0x140d32561: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v23106;

    // 0x140d325ef: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v23266;

    // 0x140d32604: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x6f;
    *(uint8_t*)0x7fff001fefe6 = 0xe0;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0x4d;
    *(uint8_t*)0x7fff001fefe3 = 0xc6;
    *(uint8_t*)0x7fff001fefe2 = 0xf9;
    *(uint8_t*)0x7fff001fefe1 = 0xc4;
    *(uint64_t*)0x7fff001fefe0 = v23287;

    // 0x14045b448: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x14045b44d;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t1002;

    // 0x14045b455: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x14045b459;

    // 0x1403cb779: call 0x14038d063
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x3c;
    *(uint8_t*)0x7fff001fee31 = 0xb7;
    *(uint64_t*)0x7fff001fee30 = 0x1403cb77e;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t1003;
    *(uint8_t*)0x7fff001fee46 = t1004;
    *(uint8_t*)0x7fff001fee45 = t1005;
    *(uint8_t*)0x7fff001fee44 = t1006;
    *(uint8_t*)0x7fff001fee43 = t1007;
    *(uint8_t*)0x7fff001fee42 = t1008;
    *(uint8_t*)0x7fff001fee41 = t1009;
    *(uint64_t*)0x7fff001fee40 = v23520;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t1010;
    *(uint8_t*)0x7fff001fee6e = t1011;
    *(uint8_t*)0x7fff001fee6d = t1012;
    *(uint8_t*)0x7fff001fee6c = t1013;
    *(uint8_t*)0x7fff001fee6b = t1014;
    *(uint8_t*)0x7fff001fee6a = t1015;
    *(uint8_t*)0x7fff001fee69 = t1016;
    *(uint64_t*)0x7fff001fee68 = v23526;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee87 = t1017;
    *(uint8_t*)0x7fff001fee86 = t1018;
    *(uint8_t*)0x7fff001fee85 = t1019;
    *(uint8_t*)0x7fff001fee84 = t1020;
    *(uint8_t*)0x7fff001fee83 = t1021;
    *(uint8_t*)0x7fff001fee82 = t1022;
    *(uint8_t*)0x7fff001fee81 = t1023;
    *(uint64_t*)0x7fff001fee80 = v23530;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t1024;
    *(uint8_t*)0x7fff001fee8e = t1025;
    *(uint8_t*)0x7fff001fee8d = t1026;
    *(uint8_t*)0x7fff001fee8c = t1027;
    *(uint8_t*)0x7fff001fee8b = t1028;
    *(uint8_t*)0x7fff001fee8a = t1029;
    *(uint8_t*)0x7fff001fee89 = t1030;
    *(uint64_t*)0x7fff001fee88 = v23532;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t1031;
    *(uint8_t*)0x7fff001feec6 = t1032;
    *(uint8_t*)0x7fff001feec5 = t1033;
    *(uint8_t*)0x7fff001feec4 = t1034;
    *(uint8_t*)0x7fff001feec3 = t1035;
    *(uint8_t*)0x7fff001feec2 = t1036;
    *(uint8_t*)0x7fff001feec1 = t1037;
    *(uint64_t*)0x7fff001feec0 = v23540;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee2f = t1038;
    *(uint8_t*)0x7fff001fee2e = t1039;
    *(uint8_t*)0x7fff001fee2d = t1040;
    *(uint8_t*)0x7fff001fee2c = t1041;
    *(uint8_t*)0x7fff001fee2b = t1042;
    *(uint8_t*)0x7fff001fee2a = t1043;
    *(uint8_t*)0x7fff001fee29 = t1044;
    *(uint64_t*)0x7fff001fee28 = v23552;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v23807;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d0b8: push rax
    *(uint8_t*)0x7fff001fee2f = t1045;
    *(uint8_t*)0x7fff001fee2e = t1046;
    *(uint8_t*)0x7fff001fee2d = t1047;
    *(uint8_t*)0x7fff001fee2c = t1048;
    *(uint8_t*)0x7fff001fee2b = t1049;
    *(uint8_t*)0x7fff001fee2a = t1050;
    *(uint8_t*)0x7fff001fee29 = t1051;
    *(uint64_t*)0x7fff001fee28 = v23821;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x7f;
    *(uint8_t*)0x7fff001feee4 = 0xff;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x1f;
    *(uint8_t*)0x7fff001feee1 = 0xef;
    *(uint64_t*)0x7fff001feee0 = v23855;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x38;
    *(uint8_t*)0x7fff001fee29 = 0xd0;
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee27 = t1052;
    *(uint8_t*)0x7fff001fee26 = t1053;
    *(uint8_t*)0x7fff001fee25 = t1054;
    *(uint8_t*)0x7fff001fee24 = t1055;
    *(uint8_t*)0x7fff001fee23 = t1056;
    *(uint8_t*)0x7fff001fee22 = t1057;
    *(uint8_t*)0x7fff001fee21 = t1058;
    *(uint64_t*)0x7fff001fee20 = v23868;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t1059;
    *(uint8_t*)0x7fff001fee1e = t1060;
    *(uint8_t*)0x7fff001fee1d = t1061;
    *(uint8_t*)0x7fff001fee1c = t1062;
    *(uint8_t*)0x7fff001fee1b = t1063;
    *(uint8_t*)0x7fff001fee1a = t1064;
    *(uint8_t*)0x7fff001fee19 = t1065;
    *(uint64_t*)0x7fff001fee18 = v23570;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x3d;
    *(uint64_t*)0x7fff001feef8 = v23930;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;
```
