# Devirtualized pseudocode — chain driver_1403db0ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403db0ff` |
| seed | `0xf3c33df312381418` |
| insns_emulated | `4000` |
| expected_insns | `1645` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25094` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2409 |
| raw mem_writes | 4870 |
| stmts after lifting | 4669 |
| constant-only writes before fold | 2668 |
| constant-only writes after fold  | 2668 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1991 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25096
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = (v3178 - v2792)
    t3 = (v3193 - v2879)
    t4 = (v3309 + v3201)
    t5 = (v2879 + v3180)
    t6 = (v3476 + v3684)
    t7 = (v3478 + v3763)
    t8 = (v8547 ^ v8574)
    t9 = (v8566 ^ v8574)
   t10 = (v8583 - v8576)
   t11 = (v8628 + v8576)
   t12 = -(v8632)
   t13 = (v8654 * v8656)
   t14 = (v8662 * v8656)
   t15 = (v8656 - v8632)
   t16 = (v8668 - v8650)
   t17 = (v8658 - v8632)
   t18 = (v8690 - v8650)
   t19 = (v8664 - v8632)
   t20 = (v8718 - v8650)
   t21 = (v8734 - v8714)
   t22 = (v8774 - v8650)
   t23 = (v8790 - v8714)
   t24 = (v8650 + v8632)
   t25 = (v8676 - v8798)
   t26 = (v8808 + v8798)
   t27 = (v8898 + v8902)
   t28 = (v8912 * v8902)
   t29 = (v8914 + v8900)
   t30 = (v8968 - v8964)
   t31 = (v8970 + v8896)
   t32 = (v8904 - v8964)
   t33 = (v8986 - v8982)
   t34 = (v8994 + v8896)
   t35 = (v8994 + v9010)
   t36 = (v9010 + v8980)
   t37 = (v8956 - v8964)
   t38 = (v9034 - v8982)
   t39 = (v9026 - v8982)
   t40 = (v9052 + v8982)
   t41 = (v9106 - v9102)
   t42 = (v9068 - v9102)
   t43 = (v9092 + v9102)
   t44 = (v9170 + v9162)
   t45 = (v9306 * v9308)
   t46 = (v9308 * v9318)
   t47 = (v9334 + v4048)
   t48 = zext<?>(v9387)
   t49 = zext<?>(v9395)
   t50 = zext<?>(v9469)
   t51 = (v9502 >> 0x1f)
   t52 = zext<?>(v9513)
   t53 = zext<?>(v9516)
   t54 = concat(0x0, (((~(v9533) & ~(v9537)) == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v9558)
   t57 = zext<?>(v9569)
   t58 = zext<?>(v9577)
   t59 = zext<?>(v9586)
   t60 = zext<?>(v9595)
   t61 = (v9587 << 0x1f)
   t62 = (v9626 >> 0x3e)
   t63 = concat(0x0, extract<7:0>(v9628))
   t64 = concat(0x0, (((~(v9646) & ~(v9650)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v9654)
   t66 = concat(extract<63:8>(v9655), ((v9668 == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, ((((~(v9533) & ~(v9537)) == 1) ? 0x1 : 0x0) & ((v9668 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, (((((~(v9533) & ~(v9537)) == 1) ? 0x1 : 0x0) & ((v9668 == 1) ? 0x1 : 0x0)) | (((~(v9646) & ~(v9650)) == 1) ? 0x1 : 0x0)))
   t69 = concat(extract<63:8>(v9596), (((~(v9688) & ~(v9692)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v9696)
   t71 = zext<?>(v9705)
   t72 = concat(extract<63:8>(v9706), ((v9719 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (extract<7:0>(v9628) + (((((~(v9533) & ~(v9537)) == 1) ? 0x1 : 0x0) & ((v9668 == 1) ? 0x1 : 0x0)) | (((~(v9646) & ~(v9650)) == 1) ? 0x1 : 0x0))))
   t74 = concat(0x0, ((((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0) & ((v9719 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, (((((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0) & ((v9719 == 1) ? 0x1 : 0x0)) | (((~(v9688) & ~(v9692)) == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, ((((((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0) & ((v9719 == 1) ? 0x1 : 0x0)) | (((~(v9688) & ~(v9692)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9628)))
   t77 = concat(0x0, ((extract<7:0>(v9628) + (((((~(v9533) & ~(v9537)) == 1) ? 0x1 : 0x0) & ((v9668 == 1) ? 0x1 : 0x0)) | (((~(v9646) & ~(v9650)) == 1) ? 0x1 : 0x0))) - ((((((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0) & ((v9719 == 1) ? 0x1 : 0x0)) | (((~(v9688) & ~(v9692)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9628))))
   t78 = (v9769 & v9610)
   t79 = zext<?>(v9779)
   t80 = (v9780 << 0x3e)
   t81 = (v9791 + v9782)
   t82 = (v9859 - v9811)
   t83 = zext<?>(v9895)
   t84 = (v9932 >> 0x18)
   t85 = zext<?>(v9941)
   t86 = zext<?>(v9944)
   t87 = concat(0x0, (((~(v9961) & ~(v9965)) == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((~(v9978) & ~(v9982)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v9986)
   t90 = zext<?>(v9997)
   t91 = zext<?>(v10005)
   t92 = zext<?>(v10014)
   t93 = zext<?>(v10023)
   t94 = (v10015 << 0x18)
   t95 = (v9930 >> 0x30)
   t96 = zext<?>(v10072)
   t97 = concat(0x0, (((~(v10089) & ~(v10093)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v10097)
   t99 = concat(0x0, ((v10118 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v10122)
  t101 = zext<?>(v10130)
  t102 = concat(0x0, (((~(v10147) & ~(v10151)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v10220)
  t104 = zext<?>(v10229)
  t105 = concat(0x0, ((v10250 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v10254)
  t107 = zext<?>(v10262)
  t108 = zext<?>(v10270)
  t109 = zext<?>(v10279)
  t110 = zext<?>(v10288)
  t111 = zext<?>(v10297)
  t112 = (v10306 & v10038)
  t113 = (v10298 << 0x30)
  t114 = (v10308 - v9811)
  t115 = (v10322 + v10315)
  t116 = (v10330 - v10338)
  t117 = (v10338 + v9811)
  t118 = (v10633 - v10641)
  t119 = (v10749 * v3463)
  t120 = (v10924 - v10894)
  t121 = (v10926 - v10920)
  t122 = -(v10942)
  t123 = (v10972 + v10942)
  t124 = (v10996 + v10988)
  t125 = (v11945 ^ v11943)
  t126 = (v11947 * v11943)
  t127 = (v11958 >> 0x3c)
  t128 = (v11967 >> 0x20)
  t129 = (v11969 >> (zext<64>(extract<7:0>(v11960)) & 0x3f))
  t130 = (v11976 ^ v11954)
  t131 = (v11992 ^ v11990)
  t132 = (v11994 * v11990)
  t133 = (v12005 >> 0x3c)
  t134 = (v12014 >> 0x20)
  t135 = (v12016 >> (zext<64>(extract<7:0>(v12007)) & 0x3f))
  t136 = (v11983 * v11943)
  t137 = (v12023 ^ v12001)
  t138 = (v12034 * v11990)
  t139 = (v12030 ^ v12041)
  t140 = (v12054 ^ v12052)
  t141 = (v12067 * v12052)
  t142 = (v12078 >> 0x3c)
  t143 = (v12087 >> 0x20)
  t144 = (v12089 >> (zext<64>(extract<7:0>(v12080)) & 0x3f))
  t145 = (v12103 ^ v12045)
  t146 = (v12096 ^ v12074)
  t147 = (v12112 * v12052)
  t148 = (v12119 ^ v12041)
  t149 = (v12141 ^ v12134)
  t150 = (v12143 | v12105)
  t151 = concat(extract<63:8>(v12074), ((v12179 == 1) ? 0x1 : 0x0))
  t152 = (v11941 ^ v12183)
  t153 = (v12185 * v12183)
  t154 = (v12196 >> 0x3c)
  t155 = (v12205 >> 0x20)
  t156 = (v12207 >> (zext<64>(extract<7:0>(v12198)) & 0x3f))
  t157 = (v12214 ^ v12192)
  t158 = (v12221 * v12183)
  t159 = concat(extract<63:8>(v12074), 0x0)
  t160 = (v12228 ^ v12041)
  t161 = concat(0x0, ((v12261 == 1) ? 0x1 : 0x0))
  t162 = (v12269 ^ v12267)
  t163 = (v12271 * v12267)
  t164 = (v12282 >> 0x3c)
  t165 = (v12291 >> 0x20)
  t166 = (v12293 >> (zext<64>(extract<7:0>(v12284)) & 0x3f))
  t167 = (v12300 ^ v12278)
  t168 = (v12327 * v12267)
  t169 = (v12340 ^ v12338)
  t170 = (v12342 * v12338)
  t171 = (v12353 >> 0x3c)
  t172 = (v12362 >> 0x20)
  t173 = (v12364 >> (zext<64>(extract<7:0>(v12355)) & 0x3f))
  t174 = (v12371 ^ v12349)
  t175 = (v12378 * v12338)
  t176 = (v12385 ^ v12334)
  t177 = concat(0x7fff001fee, ((v12417 == 1) ? 0x1 : 0x0))
  t178 = (v12427 ^ v12425)
  t179 = (v12440 * v12425)
  t180 = (v12451 >> 0x3c)
  t181 = (v12460 >> 0x20)
  t182 = (v12462 >> (zext<64>(extract<7:0>(v12453)) & 0x3f))
  t183 = (v12469 ^ v12447)
  t184 = (v12476 * v12425)
  t185 = (v12483 ^ v12334)
  t186 = concat(extract<63:8>(v12334), ((v12513 == 1) ? 0x1 : 0x0))
  t187 = (v12265 ^ v12521)
  t188 = (v12523 * v12521)
  t189 = (v12534 >> 0x3c)
  t190 = (v12543 >> 0x20)
  t191 = (v12545 >> (zext<64>(extract<7:0>(v12536)) & 0x3f))
  t192 = (v12552 ^ v12530)
  t193 = (v12559 * v12521)
  t194 = (v12566 ^ v12407)
  t195 = concat(extract<63:8>(v12536), ((v12585 == 1) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v12334), (((v12513 == 1) ? 0x1 : 0x0) & ((v12417 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v12334), ((((v12513 == 1) ? 0x1 : 0x0) & ((v12417 == 1) ? 0x1 : 0x0)) & ((v12585 == 1) ? 0x1 : 0x0)))
  t198 = zext<?>(v12629)
  t199 = (v13125 >> 0x25)
  t200 = (v13146 & v13204)
  t201 = (v13179 >> 0x26)
  t202 = zext<?>(v13235)
  t203 = (v13148 & v13204)
  t204 = (v13259 << 0x26)
  t205 = (v13267 | v13244)
  t206 = (v13294 - v13292)
  t207 = (v13304 + v13296)
  t208 = (v13384 * v13371)
  t209 = (v13392 ^ v13390)
  t210 = (v13394 * v13390)
  t211 = (v13405 >> 0x3c)
  t212 = (v13414 >> 0x20)
  t213 = (v13416 >> (zext<64>(extract<7:0>(v13407)) & 0x3f))
  t214 = (v13423 ^ v13401)
  t215 = (v13442 * v13390)
  t216 = (v13455 ^ v13453)
  t217 = (v13457 * v13453)
  t218 = (v13468 >> 0x3c)
  t219 = (v13477 >> 0x20)
  t220 = (v13479 >> (zext<64>(extract<7:0>(v13470)) & 0x3f))
  t221 = (v13486 ^ v13464)
  t222 = (v13493 * v13453)
  t223 = (v13449 ^ v13500)
  t224 = (v13513 ^ v13511)
  t225 = (v13515 * v13511)
  t226 = (v13526 >> 0x3c)
  t227 = (v13535 >> 0x20)
  t228 = (v13537 >> (zext<64>(extract<7:0>(v13528)) & 0x3f))
  t229 = (v13551 + v13504)
  t230 = (v13544 ^ v13522)
  t231 = (v13561 * v13511)
  t232 = (v13568 ^ v13500)
  t233 = (v13581 ^ v13579)
  t234 = (v13594 * v13579)
  t235 = (v13605 >> 0x3c)
  t236 = (v13614 >> 0x20)
  t237 = (v13616 >> (zext<64>(extract<7:0>(v13607)) & 0x3f))
  t238 = (v13630 ^ v13572)
  t239 = (v13623 ^ v13601)
  t240 = (v13639 * v13579)
  t241 = (v13646 ^ v13500)
  t242 = (v13657 ^ v13650)
  t243 = (v13659 | v13632)
  t244 = concat(0x0, ((v13678 == 1) ? 0x1 : 0x0))
  t245 = (v13386 ^ v13852)
  t246 = (v13854 * v13852)
  t247 = (v13865 >> 0x3c)
  t248 = (v13874 >> 0x20)
  t249 = (v13876 >> (zext<64>(extract<7:0>(v13867)) & 0x3f))
  t250 = (v13883 ^ v13861)
  t251 = (v13903 * v13852)
  t252 = (v13910 ^ v13500)
  t253 = concat(0x0, ((v13929 == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v13935)
  t255 = (v13553 * v13936)
  t256 = (v13980 - v13952)
  t257 = (v14102 - v14094)
  t258 = (v14112 + v14104)
  t259 = (v14124 ^ v14122)
  t260 = (v14126 * v14122)
  t261 = (v14137 >> 0x3c)
  t262 = (v14146 >> 0x20)
  t263 = (v14148 >> (zext<64>(extract<7:0>(v14139)) & 0x3f))
  t264 = (v14155 ^ v14133)
  t265 = (v14174 * v14122)
  t266 = (v14181 ^ v12041)
  t267 = (v14203 - v14166)
  t268 = (v14217 - v14166)
  t269 = (v14237 ^ v14235)
  t270 = (v14239 * v14235)
  t271 = (v14250 >> 0x3c)
  t272 = (v14259 >> 0x20)
  t273 = (v14261 >> (zext<64>(extract<7:0>(v14252)) & 0x3f))
  t274 = (v14275 + v14227)
  t275 = (v14268 ^ v14246)
  t276 = (v14285 * v14235)
  t277 = (v14292 ^ v12334)
  t278 = (v14317 - v14166)
  t279 = (v14343 - v14309)
  t280 = (v14365 + v14357)
  t281 = (v14309 + v13680)
  t282 = (v14383 + v14397)
  t283 = (v14452 * v13693)
  t284 = (v14458 * v13936)
  t285 = (v14491 - v14481)
  t286 = (v14506 + v14498)
  t287 = (v13693 - v14481)
  t288 = (v14558 ^ v13371)
  t289 = (v14567 - v14481)
  t290 = (v14588 * v14560)
  t291 = (v14590 - v14481)
  t292 = (v14720 * v14722)
  t293 = (v14724 - v14728)
  t294 = (v14730 * v13936)
  t295 = (v14738 + v14728)
  t296 = (v14750 * v14722)
  t297 = (v14756 * v14722)
  t298 = (v14722 - v14742)
  t299 = (v14752 - v14742)
  t300 = (v14758 - v14742)
  t301 = (v14899 * v14901)
  t302 = (v14938 * v14901)
  t303 = (v14988 & v14998)
  t304 = (v15023 >> 0x28)
  t305 = zext<?>(v15034)
  t306 = zext<?>(v15050)
  t307 = zext<?>(v15074)
  t308 = (v15075 << 0x28)
  t309 = (v14977 - v15090)
  t310 = (v15117 * v15110)
  t311 = (v15125 + v15090)
  t312 = (v15148 - v15090)
  t313 = (v15150 * v15110)
  t314 = (v15158 + v15090)
  t315 = (v15181 * v15183)
  t316 = (v15344 * v15097)
  t317 = (v15371 - v15356)
  t318 = (v15389 * v15391)
  t319 = (v15391 - v15381)
  t320 = (v15393 - v15381)
  t321 = concat(extract<63:8>(v15461), ((v12585 == 1) ? 0x1 : 0x0))
  t322 = concat(extract<63:8>(v15461), (((v12585 == 1) ? 0x1 : 0x0) & ((v12513 == 1) ? 0x1 : 0x0)))
  t323 = concat(extract<63:8>(v15461), ((((v12585 == 1) ? 0x1 : 0x0) & ((v12513 == 1) ? 0x1 : 0x0)) & ((v12417 == 1) ? 0x1 : 0x0)))
  t324 = zext<?>(v15497)
  t325 = zext<?>(v15502)
  t326 = (v15097 * v15606)
  t327 = (v15628 * v15630)
  t328 = (v15630 - v15626)
  t329 = (v15606 - v15650)
  t330 = (v15632 - v15626)
  t331 = (v15700 - v15626)
  t332 = (v14296 - v15877)
  t333 = (v15919 + v15911)
  t334 = (v15972 + v14185)
  t335 = (v16027 * v16029)
  t336 = (v16035 * v16029)
  t337 = (v16041 + v16037)
  t338 = (v16063 + v16055)
  t339 = (v16085 + v16077)
  t340 = (v16107 + v16099)
  t341 = (v16121 + v16129)
  t342 = (v16131 + 0x94e6e)
  t343 = (v16031 + v15986)
  t344 = (v16199 + v16191)
  t345 = (v16201 + v14407)
  t346 = (v16383 * v16381)
  t347 = (v16389 >> 0x20)
  t348 = (v16398 >> 0x3c)
  t349 = (v16391 >> (zext<64>(extract<7:0>(v16400)) & 0x3f))
  t350 = (v16407 ^ v16385)
  t351 = (v16416 * v16381)
  t352 = (v16423 ^ v16377)
  t353 = (v16379 << 0x30)
  t354 = (v16434 | v16273)
  t355 = (v16448 * v16427)
  t356 = -(v16450)
  t357 = (v16466 * v16427)
  t358 = (v16472 ^ v16377)
  t359 = (v16474 ^ v16468)
  t360 = (v16488 * v16427)
  t361 = (v16494 - v16490)
  t362 = extract<63:56>(v2048)
  t363 = extract<55:48>(v2048)
  t364 = extract<47:40>(v2048)
  t365 = extract<39:32>(v2048)
  t366 = extract<31:24>(v2048)
  t367 = extract<23:16>(v2048)
  t368 = extract<15:8>(v2048)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2051)
  t398 = extract<55:48>(v2051)
  t399 = extract<47:40>(v2051)
  t400 = extract<39:32>(v2051)
  t401 = extract<31:24>(v2051)
  t402 = extract<23:16>(v2051)
  t403 = extract<15:8>(v2051)
  t404 = extract<63:56>(v2053)
  t405 = extract<55:48>(v2053)
  t406 = extract<47:40>(v2053)
  t407 = extract<39:32>(v2053)
  t408 = extract<31:24>(v2053)
  t409 = extract<23:16>(v2053)
  t410 = extract<15:8>(v2053)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2057)
  t419 = extract<55:48>(v2057)
  t420 = extract<47:40>(v2057)
  t421 = extract<39:32>(v2057)
  t422 = extract<31:24>(v2057)
  t423 = extract<23:16>(v2057)
  t424 = extract<15:8>(v2057)
  t425 = extract<63:56>(v2403)
  t426 = extract<55:48>(v2403)
  t427 = extract<47:40>(v2403)
  t428 = extract<39:32>(v2403)
  t429 = extract<31:24>(v2403)
  t430 = extract<23:16>(v2403)
  t431 = extract<15:8>(v2403)
  t432 = extract<63:56>(v2059)
  t433 = extract<55:48>(v2059)
  t434 = extract<47:40>(v2059)
  t435 = extract<39:32>(v2059)
  t436 = extract<31:24>(v2059)
  t437 = extract<23:16>(v2059)
  t438 = extract<15:8>(v2059)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2792)
  t447 = extract<55:48>(v2792)
  t448 = extract<47:40>(v2792)
  t449 = extract<39:32>(v2792)
  t450 = extract<31:24>(v2792)
  t451 = extract<23:16>(v2792)
  t452 = extract<15:8>(v2792)
  t453 = extract<63:56>(v3346)
  t454 = extract<55:48>(v3346)
  t455 = extract<47:40>(v3346)
  t456 = extract<39:32>(v3346)
  t457 = extract<31:24>(v3346)
  t458 = extract<23:16>(v3346)
  t459 = extract<15:8>(v3346)
  t460 = extract<63:56>(v3359)
  t461 = extract<55:48>(v3359)
  t462 = extract<47:40>(v3359)
  t463 = extract<39:32>(v3359)
  t464 = extract<31:24>(v3359)
  t465 = extract<23:16>(v3359)
  t466 = extract<15:8>(v3359)
  t467 = extract<63:56>(v3385)
  t468 = extract<55:48>(v3385)
  t469 = extract<47:40>(v3385)
  t470 = extract<39:32>(v3385)
  t471 = extract<31:24>(v3385)
  t472 = extract<23:16>(v3385)
  t473 = extract<15:8>(v3385)
  t474 = extract<63:56>(v3411)
  t475 = extract<55:48>(v3411)
  t476 = extract<47:40>(v3411)
  t477 = extract<39:32>(v3411)
  t478 = extract<31:24>(v3411)
  t479 = extract<23:16>(v3411)
  t480 = extract<15:8>(v3411)
  t481 = extract<63:56>(v3424)
  t482 = extract<55:48>(v3424)
  t483 = extract<47:40>(v3424)
  t484 = extract<39:32>(v3424)
  t485 = extract<31:24>(v3424)
  t486 = extract<23:16>(v3424)
  t487 = extract<15:8>(v3424)
  t488 = extract<63:56>(v3437)
  t489 = extract<55:48>(v3437)
  t490 = extract<47:40>(v3437)
  t491 = extract<39:32>(v3437)
  t492 = extract<31:24>(v3437)
  t493 = extract<23:16>(v3437)
  t494 = extract<15:8>(v3437)
  t495 = extract<63:56>(v3450)
  t496 = extract<55:48>(v3450)
  t497 = extract<47:40>(v3450)
  t498 = extract<39:32>(v3450)
  t499 = extract<31:24>(v3450)
  t500 = extract<23:16>(v3450)
  t501 = extract<15:8>(v3450)
  t502 = extract<63:56>(v3463)
  t503 = extract<55:48>(v3463)
  t504 = extract<47:40>(v3463)
  t505 = extract<39:32>(v3463)
  t506 = extract<31:24>(v3463)
  t507 = extract<23:16>(v3463)
  t508 = extract<15:8>(v3463)
  t509 = extract<63:56>(v3703)
  t510 = extract<55:48>(v3703)
  t511 = extract<47:40>(v3703)
  t512 = extract<39:32>(v3703)
  t513 = extract<31:24>(v3703)
  t514 = extract<23:16>(v3703)
  t515 = extract<15:8>(v3703)
  t516 = extract<63:56>(v3782)
  t517 = extract<55:48>(v3782)
  t518 = extract<47:40>(v3782)
  t519 = extract<39:32>(v3782)
  t520 = extract<31:24>(v3782)
  t521 = extract<23:16>(v3782)
  t522 = extract<15:8>(v3782)
  t523 = extract<63:56>(v9186)
  t524 = extract<55:48>(v9186)
  t525 = extract<47:40>(v9186)
  t526 = extract<39:32>(v9186)
  t527 = extract<31:24>(v9186)
  t528 = extract<23:16>(v9186)
  t529 = extract<15:8>(v9186)
  t530 = extract<63:56>(v9362)
  t531 = extract<55:48>(v9362)
  t532 = extract<47:40>(v9362)
  t533 = extract<39:32>(v9362)
  t534 = extract<31:24>(v9362)
  t535 = extract<23:16>(v9362)
  t536 = extract<15:8>(v9362)
  t537 = extract<31:0>(v9385)
  t538 = (v9395 & 0x7fffffff)
  t539 = extract<31:0>(v9506)
  t540 = -(v9469)
  t541 = (v9513 + extract<31:0>(v9539))
  t542 = (v9558 & 0x7fffffff)
  t543 = (v9558 - v9516)
  t544 = (v9577 - extract<31:0>(v9556))
  t545 = (0x7fffffff & v9586)
  t546 = -(v9569)
  t547 = (extract<31:0>(v9506) + extract<31:0>(v9539))
  t548 = (v9654 & 0x7fffffff)
  t549 = (v9595 - v9569)
  t550 = (v9516 + extract<31:0>(v9556))
  t551 = -(v9696)
  t552 = (v9705 & 0x7fffffff)
  t553 = ((extract<7:0>(v9628) + (((((~(v9533) & ~(v9537)) == 1) ? 0x1 : 0x0) & ((v9668 == 1) ? 0x1 : 0x0)) | (((~(v9646) & ~(v9650)) == 1) ? 0x1 : 0x0))) - ((((((~(v9550) & ~(v9554)) == 1) ? 0x1 : 0x0) & ((v9719 == 1) ? 0x1 : 0x0)) | (((~(v9688) & ~(v9692)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9628)))
  t554 = zext<?>(v9778)
  t555 = extract<63:56>(v9869)
  t556 = extract<55:48>(v9869)
  t557 = extract<47:40>(v9869)
  t558 = extract<39:32>(v9869)
  t559 = extract<31:24>(v9869)
  t560 = extract<23:16>(v9869)
  t561 = extract<15:8>(v9869)
  t562 = (v9395 & 0xffffff)
  t563 = extract<31:0>(v9934)
  t564 = -(v9895)
  t565 = (v9941 + extract<31:0>(v9967))
  t566 = (v9986 & 0xffffff)
  t567 = (v9986 - v9944)
  t568 = (v10005 - extract<31:0>(v9984))
  t569 = (0xffffff & v10014)
  t570 = extract<63:56>(v10052)
  t571 = extract<55:48>(v10052)
  t572 = extract<47:40>(v10052)
  t573 = extract<39:32>(v10052)
  t574 = extract<31:24>(v10052)
  t575 = extract<23:16>(v10052)
  t576 = extract<15:8>(v10052)
  t577 = extract<31:0>(v10052)
  t578 = -(v9997)
  t579 = (extract<31:0>(v9934) + extract<31:0>(v9967))
  t580 = (v10097 & 0xffffff)
  t581 = (extract<31:0>(v10120) & extract<31:0>(v9967))
  t582 = (v10122 | extract<31:0>(v10095))
  t583 = (v10023 - v9997)
  t584 = extract<63:56>(v8888)
  t585 = extract<55:48>(v8888)
  t586 = extract<47:40>(v8888)
  t587 = extract<39:32>(v8888)
  t588 = extract<31:24>(v8888)
  t589 = extract<23:16>(v8888)
  t590 = extract<15:8>(v8888)
  t591 = extract<63:56>(v10179)
  t592 = extract<55:48>(v10179)
  t593 = extract<47:40>(v10179)
  t594 = extract<39:32>(v10179)
  t595 = extract<31:24>(v10179)
  t596 = extract<23:16>(v10179)
  t597 = extract<15:8>(v10179)
  t598 = extract<63:56>(v10205)
  t599 = extract<55:48>(v10205)
  t600 = extract<47:40>(v10205)
  t601 = extract<39:32>(v10205)
  t602 = extract<31:24>(v10205)
  t603 = extract<23:16>(v10205)
  t604 = extract<15:8>(v10205)
  t605 = (v9944 + extract<31:0>(v9984))
  t606 = -(v10220)
  t607 = (v10229 & 0xffffff)
  t608 = (extract<31:0>(v10252) & extract<31:0>(v9984))
  t609 = (v10254 | extract<31:0>(v10218))
  t610 = (v10262 + v10072)
  t611 = (v10279 + v10130)
  t612 = (v10288 - v10270)
  t613 = extract<63:56>(v10362)
  t614 = extract<55:48>(v10362)
  t615 = extract<47:40>(v10362)
  t616 = extract<39:32>(v10362)
  t617 = extract<31:24>(v10362)
  t618 = extract<23:16>(v10362)
  t619 = extract<15:8>(v10362)
  t620 = extract<63:56>(v10610)
  t621 = extract<55:48>(v10610)
  t622 = extract<47:40>(v10610)
  t623 = extract<39:32>(v10610)
  t624 = extract<31:24>(v10610)
  t625 = extract<23:16>(v10610)
  t626 = extract<15:8>(v10610)
  t627 = extract<63:56>(v10655)
  t628 = extract<55:48>(v10655)
  t629 = extract<47:40>(v10655)
  t630 = extract<39:32>(v10655)
  t631 = extract<31:24>(v10655)
  t632 = extract<23:16>(v10655)
  t633 = extract<15:8>(v10655)
  t634 = extract<63:56>(v10713)
  t635 = extract<55:48>(v10713)
  t636 = extract<47:40>(v10713)
  t637 = extract<39:32>(v10713)
  t638 = extract<31:24>(v10713)
  t639 = extract<23:16>(v10713)
  t640 = extract<15:8>(v10713)
  t641 = extract<63:56>(v10757)
  t642 = extract<55:48>(v10757)
  t643 = extract<47:40>(v10757)
  t644 = extract<39:32>(v10757)
  t645 = extract<31:24>(v10757)
  t646 = extract<23:16>(v10757)
  t647 = extract<15:8>(v10757)
  t648 = extract<63:56>(v11010)
  t649 = extract<55:48>(v11010)
  t650 = extract<47:40>(v11010)
  t651 = extract<39:32>(v11010)
  t652 = extract<31:24>(v11010)
  t653 = extract<23:16>(v11010)
  t654 = extract<15:8>(v11010)
  t655 = extract<63:56>(v11332)
  t656 = extract<55:48>(v11332)
  t657 = extract<47:40>(v11332)
  t658 = extract<39:32>(v11332)
  t659 = extract<31:24>(v11332)
  t660 = extract<23:16>(v11332)
  t661 = extract<15:8>(v11332)
  t662 = extract<63:56>(v11941)
  t663 = extract<55:48>(v11941)
  t664 = extract<47:40>(v11941)
  t665 = extract<39:32>(v11941)
  t666 = extract<31:24>(v11941)
  t667 = extract<23:16>(v11941)
  t668 = extract<15:8>(v11941)
  t669 = extract<63:56>(v12041)
  t670 = extract<55:48>(v12041)
  t671 = extract<47:40>(v12041)
  t672 = extract<39:32>(v12041)
  t673 = extract<31:24>(v12041)
  t674 = extract<23:16>(v12041)
  t675 = extract<15:8>(v12041)
  t676 = (v12239 - v12246)
  t677 = (v12400 - v12409)
  t678 = ((v12417 == 1) ? 0x1 : 0x0)
  t679 = extract<63:56>(v12265)
  t680 = extract<55:48>(v12265)
  t681 = extract<47:40>(v12265)
  t682 = extract<39:32>(v12265)
  t683 = extract<31:24>(v12265)
  t684 = extract<23:16>(v12265)
  t685 = extract<15:8>(v12265)
  t686 = extract<63:56>(v12334)
  t687 = extract<55:48>(v12334)
  t688 = extract<47:40>(v12334)
  t689 = extract<39:32>(v12334)
  t690 = extract<31:24>(v12334)
  t691 = extract<23:16>(v12334)
  t692 = extract<15:8>(v12334)
  t693 = (v12487 - v12505)
  t694 = ((v12513 == 1) ? 0x1 : 0x0)
  t695 = (v12570 - v12577)
  t696 = ((v12585 == 1) ? 0x1 : 0x0)
  t697 = ((((v12513 == 1) ? 0x1 : 0x0) & ((v12417 == 1) ? 0x1 : 0x0)) & ((v12585 == 1) ? 0x1 : 0x0))
  t698 = zext<?>(v12628)
  t699 = (extract<31:0>(v13220) + zext<?>(v13229))
  t700 = extract<63:56>(v13274)
  t701 = extract<55:48>(v13274)
  t702 = extract<47:40>(v13274)
  t703 = extract<39:32>(v13274)
  t704 = extract<31:24>(v13274)
  t705 = extract<23:16>(v13274)
  t706 = extract<15:8>(v13274)
  t707 = extract<63:56>(v13371)
  t708 = extract<55:48>(v13371)
  t709 = extract<47:40>(v13371)
  t710 = extract<39:32>(v13371)
  t711 = extract<31:24>(v13371)
  t712 = extract<23:16>(v13371)
  t713 = extract<15:8>(v13371)
  t714 = extract<63:56>(v13386)
  t715 = extract<55:48>(v13386)
  t716 = extract<47:40>(v13386)
  t717 = extract<39:32>(v13386)
  t718 = extract<31:24>(v13386)
  t719 = extract<23:16>(v13386)
  t720 = extract<15:8>(v13386)
  t721 = extract<63:56>(v13695)
  t722 = extract<55:48>(v13695)
  t723 = extract<47:40>(v13695)
  t724 = extract<39:32>(v13695)
  t725 = extract<31:24>(v13695)
  t726 = extract<23:16>(v13695)
  t727 = extract<15:8>(v13695)
  t728 = extract<63:56>(v13721)
  t729 = extract<55:48>(v13721)
  t730 = extract<47:40>(v13721)
  t731 = extract<39:32>(v13721)
  t732 = extract<31:24>(v13721)
  t733 = extract<23:16>(v13721)
  t734 = extract<15:8>(v13721)
  t735 = extract<63:56>(v13734)
  t736 = extract<55:48>(v13734)
  t737 = extract<47:40>(v13734)
  t738 = extract<39:32>(v13734)
  t739 = extract<31:24>(v13734)
  t740 = extract<23:16>(v13734)
  t741 = extract<15:8>(v13734)
  t742 = extract<63:56>(v13747)
  t743 = extract<55:48>(v13747)
  t744 = extract<47:40>(v13747)
  t745 = extract<39:32>(v13747)
  t746 = extract<31:24>(v13747)
  t747 = extract<23:16>(v13747)
  t748 = extract<15:8>(v13747)
  t749 = (v13914 - v13921)
  t750 = (extract<31:0>(v13933) & extract<31:0>(v13850))
  t751 = extract<63:56>(v14185)
  t752 = extract<55:48>(v14185)
  t753 = extract<47:40>(v14185)
  t754 = extract<39:32>(v14185)
  t755 = extract<31:24>(v14185)
  t756 = extract<23:16>(v14185)
  t757 = extract<15:8>(v14185)
  t758 = extract<63:56>(v14407)
  t759 = extract<55:48>(v14407)
  t760 = extract<47:40>(v14407)
  t761 = extract<39:32>(v14407)
  t762 = extract<31:24>(v14407)
  t763 = extract<23:16>(v14407)
  t764 = extract<15:8>(v14407)
  t765 = extract<63:56>(v13936)
  t766 = extract<55:48>(v13936)
  t767 = extract<47:40>(v13936)
  t768 = extract<39:32>(v13936)
  t769 = extract<31:24>(v13935)
  t770 = extract<23:16>(v13935)
  t771 = extract<15:8>(v13935)
  t772 = extract<63:56>(v14560)
  t773 = extract<55:48>(v14560)
  t774 = extract<47:40>(v14560)
  t775 = extract<39:32>(v14560)
  t776 = extract<31:24>(v14560)
  t777 = extract<23:16>(v14560)
  t778 = extract<15:8>(v14560)
  t779 = extract<63:56>(v14696)
  t780 = extract<55:48>(v14696)
  t781 = extract<47:40>(v14696)
  t782 = extract<39:32>(v14696)
  t783 = extract<31:24>(v14696)
  t784 = extract<23:16>(v14696)
  t785 = extract<15:8>(v14696)
  t786 = extract<63:56>(v14688)
  t787 = extract<55:48>(v14688)
  t788 = extract<47:40>(v14688)
  t789 = extract<39:32>(v14688)
  t790 = extract<31:24>(v14688)
  t791 = extract<23:16>(v14688)
  t792 = extract<15:8>(v14688)
  t793 = extract<63:56>(v14878)
  t794 = extract<55:48>(v14878)
  t795 = extract<47:40>(v14878)
  t796 = extract<39:32>(v14878)
  t797 = extract<31:24>(v14878)
  t798 = extract<23:16>(v14878)
  t799 = extract<15:8>(v14878)
  t800 = extract<63:56>(v14956)
  t801 = extract<55:48>(v14956)
  t802 = extract<47:40>(v14956)
  t803 = extract<39:32>(v14956)
  t804 = extract<31:24>(v14956)
  t805 = extract<23:16>(v14956)
  t806 = extract<15:8>(v14956)
  t807 = extract<31:0>(v15025)
  t808 = (extract<31:0>(v15025) + zext<?>(v15044))
  t809 = (v15050 - (v15034 + zext<?>(v15068)))
  t810 = extract<63:56>(v15129)
  t811 = extract<55:48>(v15129)
  t812 = extract<47:40>(v15129)
  t813 = extract<39:32>(v15129)
  t814 = extract<31:24>(v15129)
  t815 = extract<23:16>(v15129)
  t816 = extract<15:8>(v15129)
  t817 = extract<63:56>(v15162)
  t818 = extract<55:48>(v15162)
  t819 = extract<47:40>(v15162)
  t820 = extract<39:32>(v15162)
  t821 = extract<31:24>(v15162)
  t822 = extract<23:16>(v15162)
  t823 = extract<15:8>(v15162)
  t824 = extract<63:56>(v15461)
  t825 = extract<55:48>(v15461)
  t826 = extract<47:40>(v15461)
  t827 = extract<39:32>(v15461)
  t828 = extract<31:24>(v15461)
  t829 = extract<23:16>(v15461)
  t830 = extract<15:8>(v15461)
  t831 = ((((v12585 == 1) ? 0x1 : 0x0) & ((v12513 == 1) ? 0x1 : 0x0)) & ((v12417 == 1) ? 0x1 : 0x0))
  t832 = zext<?>(v15496)
  t833 = (v15497 | 0xe0c8a07f)
  t834 = extract<63:56>(v15762)
  t835 = extract<55:48>(v15762)
  t836 = extract<47:40>(v15762)
  t837 = extract<39:32>(v15762)
  t838 = extract<31:24>(v15762)
  t839 = extract<23:16>(v15762)
  t840 = extract<15:8>(v15762)
  t841 = extract<63:56>(v16255)
  t842 = extract<55:48>(v16255)
  t843 = extract<47:40>(v16255)
  t844 = extract<39:32>(v16255)
  t845 = extract<31:24>(v16255)
  t846 = extract<23:16>(v16255)
  t847 = extract<15:8>(v16255)
  t848 = extract<63:56>(v16263)
  t849 = extract<55:48>(v16263)
  t850 = extract<47:40>(v16263)
  t851 = extract<39:32>(v16263)
  t852 = extract<31:24>(v16263)
  t853 = extract<23:16>(v16263)
  t854 = extract<15:8>(v16263)
  t855 = extract<63:56>(v16295)
  t856 = extract<55:48>(v16295)
  t857 = extract<47:40>(v16295)
  t858 = extract<39:32>(v16295)
  t859 = extract<31:24>(v16295)
  t860 = extract<23:16>(v16295)
  t861 = extract<15:8>(v16295)
  t862 = extract<63:56>(v16293)
  t863 = extract<55:48>(v16293)
  t864 = extract<47:40>(v16293)
  t865 = extract<39:32>(v16293)
  t866 = extract<31:24>(v16293)
  t867 = extract<23:16>(v16293)
  t868 = extract<15:8>(v16293)
  t869 = extract<7:0>(v16441)
  t870 = (0x2 * extract<7:0>(v16441))
  t871 = (0x3 * extract<7:0>(v16441))
  t872 = (0x4 * extract<7:0>(v16441))
  t873 = (0x5 * extract<7:0>(v16441))
  t874 = (0x6 * extract<7:0>(v16441))
  t875 = (0x7 * extract<7:0>(v16441))
  t876 = (0x8 * extract<7:0>(v16441))
  t877 = (0x9 * extract<7:0>(v16441))
  t878 = (0xa * extract<7:0>(v16441))
  t879 = (0xb * extract<7:0>(v16441))
  t880 = (0xc * extract<7:0>(v16441))
  t881 = (0xd * extract<7:0>(v16441))
  t882 = (0xe * extract<7:0>(v16441))
  t883 = (0xf * extract<7:0>(v16441))
  t884 = (0x10 * extract<7:0>(v16441))
  t885 = (0x11 * extract<7:0>(v16441))
  t886 = (0x12 * extract<7:0>(v16441))
  t887 = (0x13 * extract<7:0>(v16441))
  t888 = (0x14 * extract<7:0>(v16441))
  t889 = (0x15 * extract<7:0>(v16441))
  t890 = (0x16 * extract<7:0>(v16441))
  t891 = (0x17 * extract<7:0>(v16441))
  t892 = (0x18 * extract<7:0>(v16441))
  t893 = (0x19 * extract<7:0>(v16441))
  t894 = (0x1a * extract<7:0>(v16441))
  t895 = (0x1b * extract<7:0>(v16441))
  t896 = (0x1c * extract<7:0>(v16441))
  t897 = (0x1d * extract<7:0>(v16441))
  t898 = (0x1e * extract<7:0>(v16441))
  t899 = (0x1f * extract<7:0>(v16441))
  t900 = (0x20 * extract<7:0>(v16441))
  t901 = (0x21 * extract<7:0>(v16441))
  t902 = (0x22 * extract<7:0>(v16441))
  t903 = (0x23 * extract<7:0>(v16441))
  t904 = (0x24 * extract<7:0>(v16441))
  t905 = (0x25 * extract<7:0>(v16441))
  t906 = (0x26 * extract<7:0>(v16441))
  t907 = (0x27 * extract<7:0>(v16441))
  t908 = (0x28 * extract<7:0>(v16441))
  t909 = (0x29 * extract<7:0>(v16441))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140016b36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a63b0d: mov rbp, rsp
    rbp = v2770;

    // 0x141a63b17: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x141a63b1c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141a63b28: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141a63b34: sub rax, r11
    rax = t1;

    // 0x141a63b63: imul rax, rdx
    rax = v2811;

    // 0x141a63b79: mov rbx, rdx
    rbx = v2900;

    // 0x141a63b80: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141a63bb6: mov r9, rcx
    r9 = v2966;

    // 0x141a63bb9: mov r10, rcx
    r10 = v2966;

    // 0x141a63bbc: xor r9, r8
    r9 = v2968;

    // 0x141a63bc3: mov rcx, r9
    rcx = v2981;

    // 0x141a63bca: mov rdi, r9
    rdi = v2981;

    // 0x141a63bf2: mov r9, r10
    r9 = v2972;

    // 0x141a63bf5: xor r9, r8
    r9 = v3031;

    // 0x141a63bfc: mov rcx, r9
    rcx = v3042;

    // 0x141a63c03: mov rsi, r9
    rsi = v3042;

    // 0x141a63c21: mov r9, r10
    r9 = v2972;

    // 0x141a63c24: mov r13, r10
    r13 = v2972;

    // 0x141a63c2e: xor r9, r8
    r9 = v3089;

    // 0x141a63c35: mov rcx, r9
    rcx = v3113;

    // 0x141a63c3c: mov r10, r9
    r10 = v3113;

    // 0x141a63c6a: mov rdi, r14
    rdi = v2928;

    // 0x141a63c6d: mov r14, r11
    r14 = v2792;

    // 0x141a63c77: sub rdi, r11
    rdi = t2;

    // 0x141a63c7a: sub rdi, rax
    rdi = t3;

    // 0x141a63c80: or r9, rcx
    r9 = v3144;

    // 0x141a63c91: mov r10, r13
    r10 = v3093;

    // 0x141a63c94: xor r10, r9
    r10 = v3225;

    // 0x141a63c9b: mov rcx, r10
    rcx = v3236;

    // 0x141a63ca2: mov r11, r10
    r11 = v3236;

    // 0x141a63ccb: imul rcx, rdx
    rcx = v3012;

    // 0x141a63ccf: add rcx, rdi
    rcx = t4;

    // 0x141a63cd2: add rax, r14
    rax = t5;

    // 0x141a63cd9: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141a63ce4: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141a63cf0: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141a63d08: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141a63d14: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141a63d23: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141a63d32: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141a63d41: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141a63d50: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141a63d5f: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141a63d6e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141a63d76: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141a63d96: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x141a63da4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2915;

    // 0x141a63dac: or rcx, r13
    rcx = v3480;

    // 0x141a63db9: mov r8, rcx
    r8 = v3531;

    // 0x141a63dbc: mov r14, rcx
    r14 = v3531;

    // 0x141a63dbf: xor r8, rdi
    r8 = v3538;

    // 0x141a63dc6: mov rcx, r8
    rcx = v3551;

    // 0x141a63dcd: mov r11, r8
    r11 = v3551;

    // 0x141a63dd4: shr r11, cl
    r11 = v3566;

    // 0x141a63df5: mov rdi, r14
    rdi = v3542;

    // 0x141a63df8: xor rdi, rsi
    rdi = v3601;

    // 0x141a63dff: mov rcx, rdi
    rcx = v3612;

    // 0x141a63e06: mov r8, rdi
    r8 = v3612;

    // 0x141a63e17: mov rsi, rax
    rsi = v3493;

    // 0x141a63e31: mov rcx, rsi
    rcx = v3654;

    // 0x141a63e3e: add r10, rcx
    r10 = t6;

    // 0x141a63e7a: add r9, rcx
    r9 = t7;

    // 0x141a63eae: mov r8, r14
    r8 = v3542;

    // 0x141a63eb1: xor r8, rdi
    r8 = v3837;

    // 0x141a63eb8: mov rcx, r8
    rcx = v3859;

    // 0x141a63ebf: mov r9, r8
    r9 = v3859;

    // 0x141a63ef1: mov r9, r14
    r9 = v3542;

    // 0x141a63ef4: xor r9, r8
    r9 = v3926;

    // 0x141a63efb: mov rcx, r9
    rcx = v3937;

    // 0x141a63f02: mov r10, r9
    r10 = v3937;

    // 0x141a63f51: imul rdx, rdi
    rdx = v3582;

    // 0x141a63fb0: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2972;

    // 0x141a63fb7: mov rax, rbx
    rax = v4170;

    // 0x141a63fba: xor rax, r11
    rax = v4168;

    // 0x141a63fc1: mov rcx, rax
    rcx = v4181;

    // 0x141a63fc8: mov rdi, rax
    rdi = v4181;

    // 0x141a63fdc: mov r9, rbx
    r9 = v4170;

    // 0x141a63fdf: mov r10, rbx
    r10 = v4170;

    // 0x141a63fe2: xor r9, r8
    r9 = v4210;

    // 0x141a63fe9: mov rcx, r9
    rcx = v4223;

    // 0x141a63ff0: mov rdx, r9
    rdx = v4223;

    // 0x141a64022: mov r8, r10
    r8 = v4214;

    // 0x141a64025: xor r8, rdi
    r8 = v4290;

    // 0x141a6402c: mov rcx, r8
    rcx = v4301;

    // 0x141a64033: mov r9, r8
    r9 = v4301;

    // 0x141a6405e: mov r9, r10
    r9 = v4214;

    // 0x141a64061: xor r9, r8
    r9 = v4357;

    // 0x141a64068: mov rcx, r9
    rcx = v4368;

    // 0x141a6406f: mov r10, r9
    r10 = v4368;

    // 0x141a6408d: mov r11, r13
    r11 = v3480;

    // 0x141a64090: xor r11, r8
    r11 = v4415;

    // 0x141a64097: mov rcx, r11
    rcx = v4426;

    // 0x141a640a5: mov r12, r11
    r12 = v4426;

    // 0x141a640b9: mov rdx, r13
    rdx = v3480;

    // 0x141a640bc: xor rdx, r14
    rdx = v4466;

    // 0x141a640c3: mov rcx, rdx
    rcx = v4477;

    // 0x141a640ca: mov rax, rdx
    rax = v4477;

    // 0x141a64109: mov r14, r13
    r14 = v3480;

    // 0x141a6410c: xor r14, rdx
    r14 = v4553;

    // 0x141a64113: mov rcx, r14
    rcx = v4564;

    // 0x141a6411a: mov r11, r14
    r11 = v4564;

    // 0x141a64138: mov r14, r13
    r14 = v3480;

    // 0x141a6413b: xor r14, rdx
    r14 = v4611;

    // 0x141a64142: mov rcx, r14
    rcx = v4622;

    // 0x141a64149: mov r12, r14
    r12 = v4622;

    // 0x141a6417a: mov rdx, qword ptr [rbp - 8]
    rdx = v4081;

    // 0x141a64207: or rdi, rbx
    rdi = v4283;

    // 0x141a6422a: or rdi, r9
    rdi = v4508;

    // 0x141a64273: mov r8, rcx
    r8 = v5115;

    // 0x141a64276: mov rdx, rcx
    rdx = v5115;

    // 0x141a64280: mov rcx, r8
    rcx = v5130;

    // 0x141a64287: mov rdi, r8
    rdi = v5130;

    // 0x141a642a2: mov r9, rdx
    r9 = v5121;

    // 0x141a642ac: mov rcx, r9
    rcx = v5181;

    // 0x141a642b3: mov r13, r9
    r13 = v5181;

    // 0x141a642d1: mov r9, rdx
    r9 = v5121;

    // 0x141a642e2: mov rcx, r9
    rcx = v5250;

    // 0x141a642e9: mov r10, r9
    r10 = v5250;

    // 0x141a64319: or r8, rcx
    r8 = v5281;

    // 0x141a64320: mov r8, rdx
    r8 = v5121;

    // 0x141a64334: mov rcx, r8
    rcx = v5342;

    // 0x141a6433b: mov r9, r8
    r9 = v5342;

    // 0x141a64366: mov rdx, rax
    rdx = v5403;

    // 0x141a6437a: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x141a64381: mov r12, qword ptr [rbp - 0x60]
    r12 = v3495;

    // 0x141a64385: mov rdi, r12
    rdi = v5434;

    // 0x141a643ac: imul r8, qword ptr [rbp - 0x28]
    r8 = v5448;

    // 0x141a643b1: mov r10, qword ptr [rbp - 0x10]
    r10 = v2930;

    // 0x141a643bb: imul rsi, rdx
    rsi = v4160;

    // 0x141a643d7: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5515;

    // 0x141a64400: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x141a64438: mov r14, qword ptr [rbp - 0x48]
    r14 = v2915;

    // 0x141a6443c: mov rdi, r14
    rdi = v5641;

    // 0x141a6443f: xor rdi, rbx
    rdi = v5639;

    // 0x141a64446: mov rcx, rdi
    rcx = v5652;

    // 0x141a6444d: mov rax, rdi
    rax = v5652;

    // 0x141a64461: mov r9, r14
    r9 = v5641;

    // 0x141a64464: xor r9, rdx
    r9 = v5681;

    // 0x141a6446b: mov rcx, r9
    rcx = v5692;

    // 0x141a64472: mov r11, r9
    r11 = v5692;

    // 0x141a64483: mov rcx, rax
    rcx = v5728;

    // 0x141a6448d: mov rax, qword ptr [rbp - 0x18]
    rax = v2900;

    // 0x141a6449d: mov r10, rax
    r10 = v5745;

    // 0x141a644a0: add r8, rsi
    r8 = v5620;

    // 0x141a644c4: mov r9, rcx
    r9 = v5732;

    // 0x141a644ed: mov r11, r14
    r11 = v5641;

    // 0x141a644f0: xor r11, rdi
    r11 = v5844;

    // 0x141a644f7: mov rcx, r11
    rcx = v5855;

    // 0x141a644fe: mov rbx, r11
    rbx = v5855;

    // 0x141a64532: or rcx, rsi
    rcx = v5824;

    // 0x141a64543: xor r14, rsi
    r14 = v5958;

    // 0x141a6454a: mov rcx, r14
    rcx = v5967;

    // 0x141a64551: mov rbx, r14
    rbx = v5967;

    // 0x141a64574: mov rax, qword ptr [rbp - 0x100]
    rax = v4122;

    // 0x141a6457f: mov rcx, qword ptr [rbp - 8]
    rcx = v4696;

    // 0x141a645a0: mov r11, r12
    r11 = v5434;

    // 0x141a645a3: imul rcx, rax
    rcx = v6072;

    // 0x141a645a7: mov r9, rax
    r9 = v6065;

    // 0x141a645aa: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2836;

    // 0x141a645ae: or rsi, r10
    rsi = v5766;

    // 0x141a645b4: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x141a645c8: add rdx, r8
    rdx = v6129;

    // 0x141a645df: mov rax, qword ptr [rbp - 0xd0]
    rax = v3398;

    // 0x141a645f0: mov rcx, rdx
    rcx = v6169;

    // 0x141a64603: mov rcx, rax
    rcx = v6165;

    // 0x141a64619: imul rdi, r9
    rdi = v6189;

    // 0x141a6462d: mov rdi, rdx
    rdi = v6169;

    // 0x141a64640: mov r12, qword ptr [rbp - 0x30]
    r12 = v2866;

    // 0x141a64644: imul rbx, r12
    rbx = v6229;

    // 0x141a6465b: mov r10, qword ptr [rbp - 0x28]
    r10 = v4025;

    // 0x141a6465f: imul r8, r10
    r8 = v6258;

    // 0x141a64677: mov rdi, rdx
    rdi = v6169;

    // 0x141a6469a: imul r8, r9
    r8 = v6344;

    // 0x141a6469e: mov r14, r9
    r14 = v6080;

    // 0x141a646cf: mov r9, r12
    r9 = v6266;

    // 0x141a646d2: imul rdi, r12
    rdi = v6387;

    // 0x141a646f0: mov rdx, r10
    rdx = v6298;

    // 0x141a646f3: imul r8, r10
    r8 = v6414;

    // 0x141a64707: mov rcx, r11
    rcx = v6074;

    // 0x141a64737: imul rdi, r14
    rdi = v6518;

    // 0x141a6475b: imul rdi, rdx
    rdi = v6584;

    // 0x141a6475f: imul rcx, r9
    rcx = v6557;

    // 0x141a64763: mov r11, r9
    r11 = v6440;

    // 0x141a6477c: mov rax, r10
    rax = v6528;

    // 0x141a64786: mov r10, qword ptr [rbp - 0x18]
    r10 = v2900;

    // 0x141a6478e: add rax, r8
    rax = v6646;

    // 0x141a647c2: mov r9, qword ptr [rbp - 0x118]
    r9 = v5403;

    // 0x141a647c9: imul rdi, r9
    rdi = v6707;

    // 0x141a647fe: imul rax, r11
    rax = v6742;

    // 0x141a64830: add rax, r8
    rax = v6815;

    // 0x141a64844: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5121;

    // 0x141a64852: mov rcx, rdx
    rcx = v6857;

    // 0x141a64859: mov rsi, rdx
    rsi = v6857;

    // 0x141a64884: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3372;

    // 0x141a6488b: mov rdx, rsi
    rdx = v6916;

    // 0x141a64895: mov rcx, rdx
    rcx = v6927;

    // 0x141a6489c: mov rax, rdx
    rax = v6927;

    // 0x141a648a6: mov r14, rsi
    r14 = v6916;

    // 0x141a648a9: mov r15, rsi
    r15 = v6916;

    // 0x141a648bd: mov rcx, r14
    rcx = v6969;

    // 0x141a648c4: mov rsi, r14
    rsi = v6969;

    // 0x141a648ec: mov rax, r15
    rax = v6958;

    // 0x141a64900: mov rcx, rax
    rcx = v7047;

    // 0x141a64907: mov r8, rax
    r8 = v7047;

    // 0x141a64928: mov rax, qword ptr [rbp - 0x20]
    rax = v6304;

    // 0x141a64940: mov rdx, r15
    rdx = v6958;

    // 0x141a64954: mov rcx, rdx
    rcx = v7151;

    // 0x141a6495b: mov rdi, rdx
    rdi = v7151;

    // 0x141a64965: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5537;

    // 0x141a64969: mov r10, qword ptr [rbp - 0x10]
    r10 = v5747;

    // 0x141a6496d: mov r14, qword ptr [rbp - 0x98]
    r14 = v5768;

    // 0x141a64999: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6137;

    // 0x141a649ae: mov rsi, rcx
    rsi = v7235;

    // 0x141a649bb: mov rdx, rdi
    rdx = v7229;

    // 0x141a649be: xor rdx, rax
    rdx = v7244;

    // 0x141a649c5: mov rcx, rdx
    rcx = v7255;

    // 0x141a649cc: mov r10, rdx
    r10 = v7255;

    // 0x141a649ee: mov rdx, rdi
    rdx = v7229;

    // 0x141a649f1: mov r8, rdi
    r8 = v7229;

    // 0x141a649f4: xor rdx, rax
    rdx = v7313;

    // 0x141a649fb: mov rcx, rdx
    rcx = v7326;

    // 0x141a64a02: mov rdi, rdx
    rdi = v7326;

    // 0x141a64a13: imul r11, rsi
    r11 = v6906;

    // 0x141a64a17: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x141a64a1e: mov r15, qword ptr [rbp - 0x30]
    r15 = v2866;

    // 0x141a64a36: imul rax, rcx
    rax = v7396;

    // 0x141a64a5a: mov rdi, r8
    rdi = v7317;

    // 0x141a64a5d: mov r14, r8
    r14 = v7317;

    // 0x141a64a60: xor rdi, rdx
    rdi = v7434;

    // 0x141a64a67: mov rcx, rdi
    rcx = v7447;

    // 0x141a64a6e: mov r8, rdi
    r8 = v7447;

    // 0x141a64aa1: mov r8, r14
    r8 = v7438;

    // 0x141a64aa4: mov rdi, r14
    rdi = v7438;

    // 0x141a64aae: xor r8, r9
    r8 = v7520;

    // 0x141a64ab5: mov rcx, r8
    rcx = v7544;

    // 0x141a64abc: mov r14, r8
    r14 = v7544;

    // 0x141a64add: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7105;

    // 0x141a64ae9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6446;

    // 0x141a64b00: mov rbx, rcx
    rbx = v7631;

    // 0x141a64b11: mov rsi, rdi
    rsi = v7524;

    // 0x141a64b14: xor rsi, rdx
    rsi = v7651;

    // 0x141a64b1b: mov rcx, rsi
    rcx = v7662;

    // 0x141a64b22: mov rdi, rsi
    rdi = v7662;

    // 0x141a64b49: mov rsi, qword ptr [rbp - 8]
    rsi = v6080;

    // 0x141a64b5e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2915;

    // 0x141a64b62: xor rdi, rdx
    rdi = v7755;

    // 0x141a64b69: mov rcx, rdi
    rcx = v7766;

    // 0x141a64b70: mov r9, rdi
    r9 = v7766;

    // 0x141a64b90: add r8, rax
    r8 = v7709;

    // 0x141a64b93: mov rax, r9
    rax = v7806;

    // 0x141a64ba3: mov rdi, r14
    rdi = v7618;

    // 0x141a64ba6: xor rdi, rdx
    rdi = v7846;

    // 0x141a64bad: mov rcx, rdi
    rcx = v7857;

    // 0x141a64bb4: mov r9, rdi
    r9 = v7857;

    // 0x141a64bdc: mov rdx, r14
    rdx = v7618;

    // 0x141a64bdf: xor rdx, rax
    rdx = v7907;

    // 0x141a64be6: mov rcx, rdx
    rcx = v7918;

    // 0x141a64bed: mov rdi, rdx
    rdi = v7918;

    // 0x141a64c18: mov rdi, r14
    rdi = v7618;

    // 0x141a64c1b: mov rbx, r14
    rbx = v7618;

    // 0x141a64c1e: xor rdi, rax
    rdi = v7974;

    // 0x141a64c25: mov rcx, rdi
    rcx = v7987;

    // 0x141a64c2c: mov r10, rdi
    r10 = v7987;

    // 0x141a64c4d: imul r12, rsi
    r12 = v7888;

    // 0x141a64c54: mov rax, qword ptr [rbp - 0x18]
    rax = v2900;

    // 0x141a64c88: mov r11, r14
    r11 = v7618;

    // 0x141a64c92: xor r11, rdi
    r11 = v8096;

    // 0x141a64c99: mov rcx, r11
    rcx = v8118;

    // 0x141a64ca0: mov r14, r11
    r14 = v8118;

    // 0x141a64cb4: mov r15, qword ptr [rbp - 0x90]
    r15 = v6827;

    // 0x141a64cbb: mov r13, qword ptr [rbp - 0x120]
    r13 = v6660;

    // 0x141a64ccf: mov r15, rax
    r15 = v8049;

    // 0x141a64cf0: mov rax, rdi
    rax = v8207;

    // 0x141a64d01: mov rdi, rbx
    rdi = v7978;

    // 0x141a64d04: xor rdi, rdx
    rdi = v8227;

    // 0x141a64d0b: mov rcx, rdi
    rcx = v8238;

    // 0x141a64d12: mov rbx, rdi
    rbx = v8238;

    // 0x141a64d2d: mov rcx, rbx
    rcx = v8278;

    // 0x141a64d36: sub rcx, r10
    rcx = v8306;

    // 0x141a64d62: mov r11, qword ptr [rbp - 0x140]
    r11 = v3542;

    // 0x141a64d69: xor r11, rdi
    r11 = v8353;

    // 0x141a64d70: mov rcx, r11
    rcx = v8364;

    // 0x141a64d77: mov r9, r11
    r9 = v8364;

    // 0x141a64d7a: mov r14, r11
    r14 = v8364;

    // 0x141a64d87: mov r11, qword ptr [rbp - 0x70]
    r11 = v3824;

    // 0x141a64da2: sub r9, r10
    r9 = v8432;

    // 0x141a64da5: sub r9, rdx
    r9 = v8440;

    // 0x141a64dbc: add rsi, r10
    rsi = v8466;

    // 0x141a64dbf: add rsi, rdx
    rsi = v8474;

    // 0x141a64dd7: add rdx, rcx
    rdx = v8492;

    // 0x141a64de8: mov r15, qword ptr [rbp - 0x40]
    r15 = v2807;

    // 0x141a64e16: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3463;

    // 0x141a64e1d: xor rdx, rcx
    rdx = t8;

    // 0x141a64e20: xor rax, rcx
    rax = t9;

    // 0x141a64e23: sub rax, rdx
    rax = t10;

    // 0x141a64e2f: mov r9, qword ptr [rbp - 0x50]
    r9 = v7603;

    // 0x141a64e33: mov r14, r9
    r14 = v8615;

    // 0x141a64e39: mov r12, qword ptr [rbp - 0x60]
    r12 = v7284;

    // 0x141a64e3d: imul rax, r12
    rax = v8590;

    // 0x141a64e41: add rax, rdx
    rax = t11;

    // 0x141a64e44: sub r14, rax
    r14 = t12;

    // 0x141a64e47: mov r13, qword ptr [rbp - 0x28]
    r13 = v7376;

    // 0x141a64e4b: imul r14, r13
    r14 = v8640;

    // 0x141a64e59: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3346;

    // 0x141a64e60: imul rdi, rdx
    rdi = t13;

    // 0x141a64e6e: imul rsi, rdx
    rsi = t14;

    // 0x141a64e72: sub rdx, rax
    rdx = t15;

    // 0x141a64e75: sub rdx, r14
    rdx = t16;

    // 0x141a64e78: mov r8, rdx
    r8 = v8676;

    // 0x141a64e80: sub rdi, rax
    rdi = t17;

    // 0x141a64e83: sub rdi, r14
    rdi = t18;

    // 0x141a64e86: sub rdi, r8
    rdi = v8698;

    // 0x141a64e89: imul rdi, qword ptr [rbp - 8]
    rdi = v8706;

    // 0x141a64e8e: sub rsi, rax
    rsi = t19;

    // 0x141a64e91: sub rsi, r14
    rsi = t20;

    // 0x141a64e94: sub rsi, r8
    rsi = v8726;

    // 0x141a64ea3: sub rsi, rdi
    rsi = t21;

    // 0x141a64ea6: sub r9, rax
    r9 = t12;

    // 0x141a64ea9: sub r9, r14
    r9 = t22;

    // 0x141a64eac: sub r9, r8
    r9 = v8782;

    // 0x141a64eaf: lea rcx, [r8 + rdi]
    rcx = v8714;

    // 0x141a64eb3: sub r9, rdi
    r9 = t23;

    // 0x141a64eb6: add r14, rax
    r14 = t24;

    // 0x141a64eb9: sub rdx, rcx
    rdx = t25;

    // 0x141a64ebc: add r14, rcx
    r14 = t26;

    // 0x141a64ebf: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8070;

    // 0x141a64ec7: sub rdx, rsi
    rdx = v8816;

    // 0x141a64eca: sub r9, rsi
    r9 = v8800;

    // 0x141a64ecd: add r14, rsi
    r14 = v8824;

    // 0x141a64ed0: mov r10, qword ptr [rbp - 0x20]
    r10 = v8207;

    // 0x141a64ed8: sub r9, rdx
    r9 = v8846;

    // 0x141a64edb: add r14, rdx
    r14 = v8854;

    // 0x141a64ee2: add r14, r9
    r14 = v8876;

    // 0x141a64eef: mov r11, qword ptr [rbp - 0x168]
    r11 = v3684;

    // 0x141a64efa: mov rax, qword ptr [rbp - 0xb8]
    rax = v3359;

    // 0x141a64f01: add r11, rax
    r11 = t27;

    // 0x141a64f0e: imul rdx, rax
    rdx = t28;

    // 0x141a64f12: mov rcx, r15
    rcx = v8536;

    // 0x141a64f1d: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3372;

    // 0x141a64f24: mov rsi, r15
    rsi = v8937;

    // 0x141a64f2d: add rdx, rdi
    rdx = t29;

    // 0x141a64f30: imul rsi, r12
    rsi = v8948;

    // 0x141a64f34: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3703;

    // 0x141a64f3b: sub rdi, rsi
    rdi = t30;

    // 0x141a64f3e: lea rcx, [rdi + r9]
    rcx = t31;

    // 0x141a64f42: mov r8, rdi
    r8 = v8970;

    // 0x141a64f45: imul rcx, r13
    rcx = v8978;

    // 0x141a64f49: sub r11, rsi
    r11 = t32;

    // 0x141a64f4c: sub r11, rcx
    r11 = t33;

    // 0x141a64f4f: lea rdi, [r11 + r9]
    rdi = t34;

    // 0x141a64f53: mov r12, qword ptr [rbp - 0x10]
    r12 = v7631;

    // 0x141a64f5b: sub r9, rdi
    r9 = v8896;

    // 0x141a64f5e: add r11, r9
    r11 = t35;

    // 0x141a64f61: add r9, r8
    r9 = t36;

    // 0x141a64f64: sub rdx, rsi
    rdx = t37;

    // 0x141a64f67: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3664;

    // 0x141a64f75: sub rdx, rcx
    rdx = t38;

    // 0x141a64f78: sub r9, rcx
    r9 = t39;

    // 0x141a64f7b: add r8, rcx
    r8 = t40;

    // 0x141a64f7e: sub rdx, rdi
    rdx = v9060;

    // 0x141a64f81: add r8, rdi
    r8 = v9076;

    // 0x141a64f84: mov rdi, qword ptr [rbp - 8]
    rdi = v7737;

    // 0x141a64f88: imul rdx, rdi
    rdx = v9084;

    // 0x141a64f8c: mov rcx, r11
    rcx = v9018;

    // 0x141a64f8f: sub rcx, rdx
    rcx = t41;

    // 0x141a64f92: sub r9, rdx
    r9 = t42;

    // 0x141a64f95: add r8, rdx
    r8 = t43;

    // 0x141a64f98: or r10, rbx
    r10 = v8832;

    // 0x141a64fa3: sub r9, rcx
    r9 = v9116;

    // 0x141a64fa6: add r8, rcx
    r8 = v9124;

    // 0x141a64fb3: add rcx, r8
    rcx = t44;

    // 0x141a64fb6: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8399;

    // 0x141a64fbe: add rcx, r9
    rcx = v9172;

    // 0x141a64fc8: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6048;

    // 0x141a64fcf: or rcx, qword ptr [rbp - 0x130]
    rcx = v5831;

    // 0x141a64fd6: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5929;

    // 0x141a64fdd: or rdx, rcx
    rdx = v9207;

    // 0x141a64fe8: mov rax, qword ptr [rbp - 0x68]
    rax = v2836;

    // 0x141a64fec: or rax, r10
    rax = v9132;

    // 0x141a64fef: or rcx, rdi
    rcx = v9100;

    // 0x141a64ff2: mov r9, rsi
    r9 = v9180;

    // 0x141a64ff5: or rcx, rsi
    rcx = v9243;

    // 0x141a64ff8: or rcx, r12
    rcx = v9252;

    // 0x141a64ffb: or rcx, rax
    rcx = v9259;

    // 0x141a64ffe: mov r10, rcx
    r10 = v9266;

    // 0x141a65005: or rdx, rax
    rdx = v9236;

    // 0x141a6501d: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2792;

    // 0x141a65024: imul rcx, r8
    rcx = t45;

    // 0x141a6503e: add rdi, rcx
    rdi = v9310;

    // 0x141a65041: imul r8, rsi
    r8 = t46;

    // 0x141a65049: add r8, qword ptr [rbp - 0xb0]
    r8 = t47;

    // 0x141a65050: add r8, rdx
    r8 = v9342;

    // 0x141a65057: add r8, rdi
    r8 = v9326;

    // 0x141a65061: mov r13, qword ptr [rbp - 0x50]
    r13 = v7603;

    // 0x141a65068: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3385;

    // 0x141a6506c: or eax, ecx
    rax = t48;

    // 0x141a6506e: lea r12d, [rcx + r13]
    r12 = t49;

    // 0x141a65072: mov rdx, rcx
    rdx = v9385;

    // 0x141a65075: mov ecx, r12d
    rcx = t49;

    // 0x141a6507a: mov r11, rcx
    r11 = v9402;

    // 0x141a65084: mov rax, qword ptr [rbp - 0x48]
    rax = v2915;

    // 0x141a65088: sub r15, rax
    r15 = v8937;

    // 0x141a6508b: imul r15, r10
    r15 = v9425;

    // 0x141a6508f: add r15, rax
    r15 = v9433;

    // 0x141a650a3: mov ebx, r12d
    rbx = t49;

    // 0x141a650a6: and ebx, eax
    rbx = t50;

    // 0x141a650ab: mov rcx, r13
    rcx = v9381;

    // 0x141a650b8: mov rdi, rdx
    rdi = v9398;

    // 0x141a650bb: mov r9, rdx
    r9 = v9398;

    // 0x141a650be: shr rdi, 0x1f
    rdi = t51;

    // 0x141a650c2: lea r8d, [rcx + rdi]
    r8 = t52;

    // 0x141a650c6: or ecx, edi
    rcx = t53;

    // 0x141a650cc: seta dl
    rdx = t54;

    // 0x141a650d4: seta sil
    rsi = t55;

    // 0x141a650d8: add r8d, edx
    r8 = t56;

    // 0x141a650db: mov ebx, r8d
    rbx = t56;

    // 0x141a650de: and ebx, eax
    rbx = t57;

    // 0x141a650e0: sub r8d, ecx
    r8 = t58;

    // 0x141a650e3: sub r8d, esi
    r8 = t59;

    // 0x141a650e6: and eax, r8d
    rax = t60;

    // 0x141a650e9: shl r8, 0x1f
    r8 = t61;

    // 0x141a650ed: or r11, r8
    r11 = v9603;

    // 0x141a650f0: mov r15, r13
    r15 = v9381;

    // 0x141a650f7: mov r8, r9
    r8 = v9504;

    // 0x141a650fa: shr r8, 0x3e
    r8 = t62;

    // 0x141a65101: or r9b, r8b
    r9 = t63;

    // 0x141a65107: seta r10b
    r10 = t64;

    // 0x141a6510b: add edi, edx
    rdi = t65;

    // 0x141a65113: sete dil
    rdi = t66;

    // 0x141a65117: and dl, dil
    rdx = t67;

    // 0x141a6511a: or dl, r10b
    rdx = t68;

    // 0x141a6511f: seta al
    rax = t69;

    // 0x141a65122: add ecx, esi
    rcx = t70;

    // 0x141a65124: neg ecx
    rcx = t71;

    // 0x141a6512c: sete cl
    rcx = t72;

    // 0x141a6512f: add r15b, r8b
    r15 = t63;

    // 0x141a65132: add r15b, dl
    r15 = t73;

    // 0x141a65135: and sil, cl
    rsi = t74;

    // 0x141a65138: or sil, al
    rsi = t75;

    // 0x141a6513b: add sil, r9b
    rsi = t76;

    // 0x141a6513e: sub r15b, sil
    r15 = t77;

    // 0x141a6514b: and rcx, r11
    rcx = t78;

    // 0x141a6514e: movzx eax, r15b
    rax = t79;

    // 0x141a65152: shl rax, 0x3e
    rax = t80;

    // 0x141a65156: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3480;

    // 0x141a6515d: sub rcx, rdx
    rcx = v9771;

    // 0x141a65160: add rcx, rax
    rcx = t81;

    // 0x141a65163: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9799;

    // 0x141a65168: add rcx, rdx
    rcx = v9807;

    // 0x141a6516b: mov rax, qword ptr [rbp - 0x18]
    rax = v9132;

    // 0x141a6516f: or rax, qword ptr [rbp - 8]
    rax = v7737;

    // 0x141a65177: mov rdx, rax
    rdx = v9821;

    // 0x141a6517a: or rdx, qword ptr [rbp - 0x10]
    rdx = v9839;

    // 0x141a65182: mov rax, qword ptr [rbp - 0xe0]
    rax = v3411;

    // 0x141a65189: sub rax, rcx
    rax = t82;

    // 0x141a6518c: imul rax, rdx
    rax = v9861;

    // 0x141a651a1: and r12d, eax
    r12 = t83;

    // 0x141a651a4: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9402;

    // 0x141a651ae: mov rdx, r13
    rdx = v9381;

    // 0x141a651bb: mov r10, qword ptr [rbp - 0x78]
    r10 = v3385;

    // 0x141a651bf: mov r15, r10
    r15 = v9930;

    // 0x141a651c2: shr r15, 0x18
    r15 = t84;

    // 0x141a651c6: lea r8d, [rdx + r15]
    r8 = t85;

    // 0x141a651ca: or edx, r15d
    rdx = t86;

    // 0x141a651d2: seta sil
    rsi = t87;

    // 0x141a651db: seta bl
    rbx = t88;

    // 0x141a651de: add r8d, esi
    r8 = t89;

    // 0x141a651e1: mov edi, r8d
    rdi = t89;

    // 0x141a651e4: and edi, eax
    rdi = t90;

    // 0x141a651e6: sub r8d, edx
    r8 = t91;

    // 0x141a651e9: sub r8d, ebx
    r8 = t92;

    // 0x141a651ec: and eax, r8d
    rax = t93;

    // 0x141a651ef: shl r8, 0x18
    r8 = t94;

    // 0x141a651f3: or r11, r8
    r11 = v10031;

    // 0x141a651fa: shr r10, 0x30
    r10 = t95;

    // 0x141a65205: or r8d, r10d
    r8 = t96;

    // 0x141a6520e: seta r10b
    r10 = t97;

    // 0x141a65212: add r15d, esi
    r15 = t98;

    // 0x141a6521f: sete r9b
    r9 = t99;

    // 0x141a65223: and r9d, esi
    r9 = t100;

    // 0x141a65226: or r9d, r10d
    r9 = t101;

    // 0x141a6522d: mov r12, qword ptr [rbp - 0x188]
    r12 = v2673;

    // 0x141a65234: mov rax, qword ptr [rbp - 0x30]
    rax = v8515;

    // 0x141a65241: mov rax, qword ptr [rbp - 0xb8]
    rax = v9186;

    // 0x141a6524d: mov rax, qword ptr [rbp - 0xb0]
    rax = v9437;

    // 0x141a65259: mov rax, qword ptr [rbp - 0xd8]
    rax = v9362;

    // 0x141a65265: seta sil
    rsi = t102;

    // 0x141a65269: add edx, ebx
    rdx = t103;

    // 0x141a6526b: neg edx
    rdx = t104;

    // 0x141a65275: sete al
    rax = t105;

    // 0x141a65278: and eax, ebx
    rax = t106;

    // 0x141a6527a: or eax, esi
    rax = t107;

    // 0x141a6527c: add eax, r8d
    rax = t108;

    // 0x141a6527f: add r13d, dword ptr [rbp - 0x78]
    r13 = t109;

    // 0x141a65283: add r13d, r9d
    r13 = t110;

    // 0x141a65286: sub r13d, eax
    r13 = t111;

    // 0x141a65293: and rax, r11
    rax = t112;

    // 0x141a65296: shl r13, 0x30
    r13 = t113;

    // 0x141a6529a: sub rax, rcx
    rax = t114;

    // 0x141a6529d: add rax, r13
    rax = t115;

    // 0x141a652a0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9869;

    // 0x141a652a7: sub rax, rdx
    rax = t116;

    // 0x141a652aa: add rdx, rcx
    rdx = t117;

    // 0x141a652ad: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8399;

    // 0x141a652b5: add rdx, rax
    rdx = v10348;

    // 0x141a652c0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2915;

    // 0x141a652c4: mov rax, rdx
    rax = v10381;

    // 0x141a652cd: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4999;

    // 0x141a652d4: or rdi, rax
    rdi = v10392;

    // 0x141a652e5: mov r8, qword ptr [rbp - 0x150]
    r8 = v5620;

    // 0x141a652ef: mov r15, qword ptr [rbp - 0x60]
    r15 = v7284;

    // 0x141a652f3: imul r8, r15
    r8 = v10409;

    // 0x141a652f7: mov rax, qword ptr [rbp - 8]
    rax = v7737;

    // 0x141a652fb: mov r10, qword ptr [rbp - 0x28]
    r10 = v7376;

    // 0x141a652ff: or rax, r10
    rax = v10423;

    // 0x141a65302: mov r14, qword ptr [rbp - 0x10]
    r14 = v7631;

    // 0x141a65306: or rax, r14
    rax = v10427;

    // 0x141a6530d: mov r9, r8
    r9 = v10419;

    // 0x141a65310: mov r8, rdi
    r8 = v10394;

    // 0x141a65316: imul rax, rdx
    rax = v10449;

    // 0x141a65320: mov r11, qword ptr [rbp - 0x58]
    r11 = v8070;

    // 0x141a6532b: sub rdx, rcx
    rdx = v10483;

    // 0x141a6532e: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4122;

    // 0x141a65341: mov r13, qword ptr [rbp - 0x20]
    r13 = v8207;

    // 0x141a65349: sub rdi, rdx
    rdi = v10509;

    // 0x141a6534c: sub rdi, rcx
    rdi = v10539;

    // 0x141a6534f: add rax, rcx
    rax = v10479;

    // 0x141a65352: add rax, rdx
    rax = v10535;

    // 0x141a65359: add rax, rdi
    rax = v10571;

    // 0x141a65364: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3424;

    // 0x141a6536b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7438;

    // 0x141a65372: sub rax, rcx
    rax = v10594;

    // 0x141a65375: imul rax, qword ptr [rbp - 0x40]
    rax = v10598;

    // 0x141a6537a: add rax, rcx
    rax = v10606;

    // 0x141a65385: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5458;

    // 0x141a6538c: mov r8, qword ptr [rbp - 0x38]
    r8 = v2794;

    // 0x141a65393: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3437;

    // 0x141a6539a: sub rcx, rax
    rcx = t118;

    // 0x141a653a1: add rcx, rax
    rcx = v10641;

    // 0x141a653ac: mov rax, r10
    rax = v10425;

    // 0x141a653af: or rax, rbx
    rax = v10674;

    // 0x141a653b2: or rax, r14
    rax = v10676;

    // 0x141a653b9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2972;

    // 0x141a653c0: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3450;

    // 0x141a653c7: sub rdx, rcx
    rdx = v10699;

    // 0x141a653ca: imul rax, rdx
    rax = v10701;

    // 0x141a653ce: add rax, rcx
    rax = v10709;

    // 0x141a653d9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9286;

    // 0x141a653e0: or rcx, rbx
    rcx = v10356;

    // 0x141a653fb: add rcx, rax
    rcx = v10747;

    // 0x141a653fe: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t119;

    // 0x141a65419: mov rdx, rax
    rdx = v10772;

    // 0x141a65456: add rax, rsi
    rax = v10859;

    // 0x141a65459: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3742;

    // 0x141a65460: add rdx, qword ptr [rbp - 0x88]
    rdx = v10882;

    // 0x141a65467: mov r9, r15
    r9 = v10417;

    // 0x141a6546a: imul rax, r15
    rax = v10874;

    // 0x141a6547e: mov rcx, rdx
    rcx = v10908;

    // 0x141a65481: mov rsi, rdx
    rsi = v10908;

    // 0x141a65484: imul rcx, r10
    rcx = v10916;

    // 0x141a65488: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3782;

    // 0x141a6548f: sub rdx, rax
    rdx = t120;

    // 0x141a65492: sub rdx, rcx
    rdx = t121;

    // 0x141a65495: imul rdx, qword ptr [rbp - 0x68]
    rdx = v10934;

    // 0x141a6549a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v3724;

    // 0x141a654ad: sub rsi, rdx
    rsi = t122;

    // 0x141a654b0: add rdi, rdx
    rdi = t123;

    // 0x141a654bd: add rax, rdi
    rax = t124;

    // 0x141a654c4: add rax, rsi
    rax = v10998;

    // 0x141a654d9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7806;

    // 0x141a654e7: add rax, rcx
    rax = v11031;

    // 0x141a654ea: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8278;

    // 0x141a65519: add rdx, rcx
    rdx = v11083;

    // 0x141a6552e: mov rax, r15
    rax = v10417;

    // 0x141a65531: imul rdx, r9
    rdx = v11114;

    // 0x141a65542: imul rcx, r10
    rcx = v11124;

    // 0x141a65550: imul rax, rsi
    rax = v11136;

    // 0x141a6555e: sub rdx, rsi
    rdx = v11142;

    // 0x141a6556e: imul rdi, qword ptr [rbp - 8]
    rdi = v11172;

    // 0x141a65587: sub rdx, r8
    rdx = v11184;

    // 0x141a6559b: sub rdx, r9
    rdx = v11206;

    // 0x141a655b9: add rax, rsi
    rax = v11258;

    // 0x141a655bf: add rax, r8
    rax = v11274;

    // 0x141a655c2: add rax, r9
    rax = v11282;

    // 0x141a655c5: add rax, r10
    rax = v11290;

    // 0x141a655e0: pop rbp
    rbp = v2057;

    // 0x142368f83: mov rbp, rsp
    rbp = v11337;

    // 0x142368f8d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142368f95: mov r8, qword ptr [r12 + 0xf0]
    r8 = v10575;

    // 0x142368f9d: mov rax, qword ptr [r12 + 0x198]
    rax = v11095;

    // 0x142368fa5: mov rdi, r12
    rdi = v10153;

    // 0x142368fdd: mov r10, rdx
    r10 = v11423;

    // 0x142368ff6: mov rdx, rsi
    rdx = v11369;

    // 0x142369010: add rdx, rsi
    rdx = v11494;

    // 0x142369023: mov rsi, rax
    rsi = v11363;

    // 0x142369053: mov r11, r8
    r11 = v11361;

    // 0x142369056: xor r11, r9
    r11 = v11583;

    // 0x14236905d: mov rcx, r11
    rcx = v11594;

    // 0x142369064: mov r10, r11
    r10 = v11594;

    // 0x14236907b: mov rbx, r8
    rbx = v11361;

    // 0x14236907e: mov rdx, r8
    rdx = v11361;

    // 0x142369081: xor rbx, r11
    rbx = v11630;

    // 0x142369088: mov rcx, rbx
    rcx = v11643;

    // 0x14236908f: mov rax, rbx
    rax = v11643;

    // 0x1423690cd: mov r11, rdx
    r11 = v11634;

    // 0x1423690d4: xor r11, r10
    r11 = v11734;

    // 0x1423690db: mov rcx, r11
    rcx = v11756;

    // 0x1423690e2: mov rbx, r11
    rbx = v11756;

    // 0x14236911c: mov rbx, rdx
    rbx = v11634;

    // 0x14236911f: xor rbx, r11
    rbx = v11843;

    // 0x142369126: mov rcx, rbx
    rcx = v11854;

    // 0x14236912d: mov r14, rbx
    r14 = v11854;

    // 0x142369163: mov rax, qword ptr [r12 + 0x170]
    rax = v11010;

    // 0x142369175: mov r15, rax
    r15 = v11941;

    // 0x142369178: xor r15, r14
    r15 = t125;

    // 0x14236917b: imul r15, r14
    r15 = t126;

    // 0x14236917f: mov rcx, r15
    rcx = v11954;

    // 0x142369182: shr rcx, 0x3c
    rcx = t127;

    // 0x142369186: mov rbx, r15
    rbx = v11954;

    // 0x142369189: shr rbx, 0x20
    rbx = t128;

    // 0x14236918d: shr rbx, cl
    rbx = t129;

    // 0x142369190: xor rbx, r15
    rbx = t130;

    // 0x14236919d: mov r13, rax
    r13 = v11941;

    // 0x1423691a0: xor r13, r15
    r13 = t131;

    // 0x1423691a3: imul r13, r15
    r13 = t132;

    // 0x1423691a7: mov rcx, r13
    rcx = v12001;

    // 0x1423691aa: shr rcx, 0x3c
    rcx = t133;

    // 0x1423691ae: mov rdx, r13
    rdx = v12001;

    // 0x1423691b1: shr rdx, 0x20
    rdx = t134;

    // 0x1423691b5: shr rdx, cl
    rdx = t135;

    // 0x1423691b8: imul rbx, r14
    rbx = t136;

    // 0x1423691bc: xor rdx, r13
    rdx = t137;

    // 0x1423691bf: imul rdx, r15
    rdx = t138;

    // 0x1423691c3: xor rbx, rdx
    rbx = t139;

    // 0x1423691d0: mov r15, rax
    r15 = v11941;

    // 0x1423691da: xor r15, r14
    r15 = t140;

    // 0x1423691dd: imul r15, r14
    r15 = t141;

    // 0x1423691e1: mov rcx, r15
    rcx = v12074;

    // 0x1423691e4: shr rcx, 0x3c
    rcx = t142;

    // 0x1423691e8: mov r13, r15
    r13 = v12074;

    // 0x1423691eb: shr r13, 0x20
    r13 = t143;

    // 0x1423691ef: shr r13, cl
    r13 = t144;

    // 0x1423691fc: xor rcx, rbx
    rcx = t145;

    // 0x1423691ff: xor r13, r15
    r13 = t146;

    // 0x142369202: imul r13, r14
    r13 = t147;

    // 0x14236920d: xor r13, rdx
    r13 = t148;

    // 0x14236921a: xor r14, r13
    r14 = t149;

    // 0x14236921d: mov rbx, rsi
    rbx = v11530;

    // 0x142369227: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11540;

    // 0x14236922e: or r14, rcx
    r14 = t150;

    // 0x142369231: sete r15b
    r15 = t151;

    // 0x14236923f: xor rax, r14
    rax = t152;

    // 0x142369242: imul rax, r14
    rax = t153;

    // 0x142369246: mov rcx, rax
    rcx = v12192;

    // 0x142369249: shr rcx, 0x3c
    rcx = t154;

    // 0x14236924d: mov r13, rax
    r13 = v12192;

    // 0x142369250: shr r13, 0x20
    r13 = t155;

    // 0x142369254: shr r13, cl
    r13 = t156;

    // 0x142369257: xor r13, rax
    r13 = t157;

    // 0x14236925a: imul r13, r14
    r13 = t158;

    // 0x14236925e: and r15b, sil
    r15 = t159;

    // 0x142369261: xor r13, rdx
    r13 = t160;

    // 0x142369274: sete r8b
    r8 = t161;

    // 0x142369278: mov rdx, qword ptr [rdi + 0x50]
    rdx = v10205;

    // 0x142369286: mov r14, rdx
    r14 = v12265;

    // 0x142369289: xor r14, rax
    r14 = t162;

    // 0x14236928c: imul r14, rax
    r14 = t163;

    // 0x142369290: mov rcx, r14
    rcx = v12278;

    // 0x142369293: shr rcx, 0x3c
    rcx = t164;

    // 0x142369297: mov rsi, r14
    rsi = v12278;

    // 0x14236929a: shr rsi, 0x20
    rsi = t165;

    // 0x14236929e: shr rsi, cl
    rsi = t166;

    // 0x1423692ac: xor rsi, r14
    rsi = t167;

    // 0x1423692af: imul rsi, rax
    rsi = t168;

    // 0x1423692bd: mov r14, rdx
    r14 = v12265;

    // 0x1423692c0: xor r14, rax
    r14 = t169;

    // 0x1423692c3: imul r14, rax
    r14 = t170;

    // 0x1423692c7: mov rcx, r14
    rcx = v12349;

    // 0x1423692ca: shr rcx, 0x3c
    rcx = t171;

    // 0x1423692ce: mov r13, r14
    r13 = v12349;

    // 0x1423692d1: shr r13, 0x20
    r13 = t172;

    // 0x1423692d5: shr r13, cl
    r13 = t173;

    // 0x1423692d8: xor r13, r14
    r13 = t174;

    // 0x1423692db: imul r13, rax
    r13 = t175;

    // 0x1423692df: mov r10, qword ptr [rbp - 0x90]
    r10 = v11570;

    // 0x1423692ec: xor r13, rsi
    r13 = t176;

    // 0x1423692ef: mov rbx, rsi
    rbx = v12334;

    // 0x1423692ff: sete dil
    rdi = t177;

    // 0x142369311: mov r14, rdx
    r14 = v12265;

    // 0x142369318: xor r14, rax
    r14 = t178;

    // 0x14236931b: imul r14, rax
    r14 = t179;

    // 0x14236931f: mov rcx, r14
    rcx = v12447;

    // 0x142369322: shr rcx, 0x3c
    rcx = t180;

    // 0x142369326: mov r13, r14
    r13 = v12447;

    // 0x142369329: shr r13, 0x20
    r13 = t181;

    // 0x14236932d: shr r13, cl
    r13 = t182;

    // 0x142369330: xor r13, r14
    r13 = t183;

    // 0x142369333: imul r13, rax
    r13 = t184;

    // 0x142369337: xor r13, rsi
    r13 = t185;

    // 0x14236934e: sete sil
    rsi = t186;

    // 0x142369360: xor rdx, rax
    rdx = t187;

    // 0x142369363: imul rdx, rax
    rdx = t188;

    // 0x142369367: mov rcx, rdx
    rcx = v12530;

    // 0x14236936a: shr rcx, 0x3c
    rcx = t189;

    // 0x14236936e: mov r13, rdx
    r13 = v12530;

    // 0x142369371: shr r13, 0x20
    r13 = t190;

    // 0x142369375: shr r13, cl
    r13 = t191;

    // 0x142369378: xor r13, rdx
    r13 = t192;

    // 0x14236937b: imul r13, rax
    r13 = t193;

    // 0x14236937f: xor r13, rbx
    r13 = t194;

    // 0x14236938f: sete cl
    rcx = t195;

    // 0x142369395: or r9, qword ptr [rbp - 0x48]
    r9 = v11841;

    // 0x14236939c: or r11, qword ptr [rbp - 0x20]
    r11 = v12600;

    // 0x1423693a0: and sil, dil
    rsi = t196;

    // 0x1423693a3: and sil, cl
    rsi = t197;

    // 0x1423693a6: movzx eax, sil
    rax = t198;

    // 0x1423693bf: or r8, rcx
    r8 = v12650;

    // 0x1423693ce: or r11, rcx
    r11 = v12607;

    // 0x1423693d1: or r11, r8
    r11 = v12694;

    // 0x1423693d4: or r11, rax
    r11 = v12701;

    // 0x1423693e1: imul rax, r11
    rax = v12715;

    // 0x1423693f2: mov r14, rcx
    r14 = v12723;

    // 0x1423693ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v11530;

    // 0x142369406: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10153;

    // 0x14236940d: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14236941f: mov rax, rcx
    rax = v12750;

    // 0x142369422: mov rdi, rcx
    rdi = v12750;

    // 0x142369435: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11423;

    // 0x142369440: add r9, rcx
    r9 = v12786;

    // 0x142369472: add r9, rax
    r9 = v12844;

    // 0x1423694a3: add rdi, rax
    rdi = v12873;

    // 0x1423694a6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11451;

    // 0x1423694cf: sub rcx, rax
    rcx = v12952;

    // 0x1423694e3: add rdi, rax
    rdi = v12978;

    // 0x1423694ea: mov r13, r10
    r13 = v12389;

    // 0x1423694ed: mov r10, qword ptr [rbp - 0x70]
    r10 = v11634;

    // 0x1423694f1: mov rsi, r10
    rsi = v13000;

    // 0x142369502: mov rax, rsi
    rax = v13004;

    // 0x142369508: mov rcx, rax
    rcx = v13015;

    // 0x14236950b: add rdi, r8
    rdi = v12986;

    // 0x142369520: mov rdx, r10
    rdx = v13000;

    // 0x142369559: add rax, rcx
    rax = v13020;

    // 0x14236955e: mov r8, qword ptr [r12 + 0x100]
    r8 = v10655;

    // 0x142369566: mov rbx, rax
    rbx = v13109;

    // 0x14236956c: add rbx, rbx
    rbx = v13129;

    // 0x14236956f: lea rcx, [rax + r8]
    rcx = v13125;

    // 0x142369573: mov r10, rcx
    r10 = v13144;

    // 0x142369576: sub rcx, rbx
    rcx = v13144;

    // 0x14236957c: mov rbx, rax
    rbx = v13109;

    // 0x142369585: mov rdx, r8
    rdx = v13125;

    // 0x142369588: shr r8, 0x25
    r8 = t199;

    // 0x14236958c: mov r14, rax
    r14 = v13109;

    // 0x1423695a3: and r10, r8
    r10 = t200;

    // 0x1423695a6: shr rdx, 0x26
    rdx = t201;

    // 0x1423695ad: adc ebx, edx
    rbx = t202;

    // 0x1423695af: and rcx, r8
    rcx = t203;

    // 0x1423695b5: sbb ebx, eax
    rbx = t202;

    // 0x1423695b7: shl rbx, 0x26
    rbx = t204;

    // 0x1423695bb: or rbx, rcx
    rbx = t205;

    // 0x1423695c9: mov rcx, rbx
    rcx = v13274;

    // 0x1423695cc: sub rcx, rax
    rcx = t206;

    // 0x1423695d9: add r8, rcx
    r8 = t207;

    // 0x1423695f1: sub rcx, r8
    rcx = v13323;

    // 0x142369601: add r8, rax
    r8 = v13292;

    // 0x142369611: mov rax, qword ptr [r12 + 0x150]
    rax = v10757;

    // 0x142369627: imul r10, rax
    r10 = t208;

    // 0x142369635: mov r8, r10
    r8 = v13386;

    // 0x142369638: xor r8, rsi
    r8 = t209;

    // 0x14236963b: imul r8, rsi
    r8 = t210;

    // 0x14236963f: mov rcx, r8
    rcx = v13401;

    // 0x142369642: shr rcx, 0x3c
    rcx = t211;

    // 0x142369646: mov rax, r8
    rax = v13401;

    // 0x142369649: shr rax, 0x20
    rax = t212;

    // 0x14236964d: shr rax, cl
    rax = t213;

    // 0x142369654: add r15, rdx
    r15 = v13363;

    // 0x142369657: xor rax, r8
    rax = t214;

    // 0x14236965a: imul rax, rsi
    rax = t215;

    // 0x142369668: mov rsi, r10
    rsi = v13386;

    // 0x14236966b: xor rsi, rdx
    rsi = t216;

    // 0x14236966e: imul rsi, rdx
    rsi = t217;

    // 0x142369672: mov rcx, rsi
    rcx = v13464;

    // 0x142369675: shr rcx, 0x3c
    rcx = t218;

    // 0x142369679: mov r13, rsi
    r13 = v13464;

    // 0x14236967c: shr r13, 0x20
    r13 = t219;

    // 0x142369680: shr r13, cl
    r13 = t220;

    // 0x142369683: xor r13, rsi
    r13 = t221;

    // 0x142369686: imul r13, rdx
    r13 = t222;

    // 0x14236968a: xor rax, r13
    rax = t223;

    // 0x142369697: mov r14, r10
    r14 = v13386;

    // 0x14236969a: xor r14, r8
    r14 = t224;

    // 0x14236969d: imul r14, r8
    r14 = t225;

    // 0x1423696a1: mov rcx, r14
    rcx = v13522;

    // 0x1423696a4: shr rcx, 0x3c
    rcx = t226;

    // 0x1423696a8: mov rsi, r14
    rsi = v13522;

    // 0x1423696ab: shr rsi, 0x20
    rsi = t227;

    // 0x1423696af: shr rsi, cl
    rsi = t228;

    // 0x1423696bc: add rdx, rax
    rdx = t229;

    // 0x1423696bf: xor rsi, r14
    rsi = t230;

    // 0x1423696c2: imul rsi, r8
    rsi = t231;

    // 0x1423696c6: xor rsi, r13
    rsi = t232;

    // 0x1423696d3: mov r8, r10
    r8 = v13386;

    // 0x1423696dd: xor r8, rax
    r8 = t233;

    // 0x1423696e0: imul r8, rax
    r8 = t234;

    // 0x1423696e4: mov rcx, r8
    rcx = v13601;

    // 0x1423696e7: shr rcx, 0x3c
    rcx = t235;

    // 0x1423696eb: mov r14, r8
    r14 = v13601;

    // 0x1423696ee: shr r14, 0x20
    r14 = t236;

    // 0x1423696f2: shr r14, cl
    r14 = t237;

    // 0x1423696ff: xor rcx, rsi
    rcx = t238;

    // 0x142369702: xor r14, r8
    r14 = t239;

    // 0x142369705: imul r14, rax
    r14 = t240;

    // 0x142369709: xor r14, r13
    r14 = t241;

    // 0x142369716: xor rsi, r14
    rsi = t242;

    // 0x14236971b: or rsi, rcx
    rsi = t243;

    // 0x14236971e: mov rcx, qword ptr [r12]
    rcx = v10155;

    // 0x142369726: mov r8, qword ptr [r12 + 8]
    r8 = v8888;

    // 0x14236972b: mov rcx, qword ptr [r12 + 0x30]
    rcx = v10179;

    // 0x142369737: mov rcx, qword ptr [r12 + 0x48]
    rcx = v10192;

    // 0x142369743: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142369752: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v10362;

    // 0x142369761: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1423697b6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11502;

    // 0x1423697cf: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12794;

    // 0x1423697ec: sete al
    rax = t244;

    // 0x1423697f9: xor r10, r9
    r10 = t245;

    // 0x1423697fc: imul r10, r9
    r10 = t246;

    // 0x142369800: mov rcx, r10
    rcx = v13861;

    // 0x142369803: shr rcx, 0x3c
    rcx = t247;

    // 0x142369807: mov r11, r10
    r11 = v13861;

    // 0x14236980a: shr r11, 0x20
    r11 = t248;

    // 0x14236980e: shr r11, cl
    r11 = t249;

    // 0x14236981f: xor r11, r10
    r11 = t250;

    // 0x142369822: imul r11, r9
    r11 = t251;

    // 0x142369826: xor r11, r13
    r11 = t252;

    // 0x14236983c: sete r14b
    r14 = t253;

    // 0x142369840: and r14d, eax
    r14 = t254;

    // 0x142369843: mov rax, qword ptr [rbp - 0x50]
    rax = v11823;

    // 0x14236984b: imul rdx, r14
    rdx = t255;

    // 0x14236984f: mov r15, qword ptr [rbp - 0x68]
    r15 = v11530;

    // 0x142369856: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11423;

    // 0x14236986a: sub r9, rdx
    r9 = t256;

    // 0x142369882: mov rsi, rax
    rsi = v14005;

    // 0x142369893: mov rdi, qword ptr [rbp - 0x70]
    rdi = v11634;

    // 0x142369897: xor rdi, rax
    rdi = v14025;

    // 0x14236989e: mov rcx, rdi
    rcx = v14036;

    // 0x1423698a5: mov r10, rdi
    r10 = v14036;

    // 0x1423698be: add r9, rdx
    r9 = v13952;

    // 0x1423698c1: mov rax, r10
    rax = v14076;

    // 0x1423698c4: sub rax, r9
    rax = t257;

    // 0x1423698d1: add rdi, rax
    rdi = t258;

    // 0x1423698de: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11941;

    // 0x1423698e5: xor rdx, rax
    rdx = t259;

    // 0x1423698e8: imul rdx, rax
    rdx = t260;

    // 0x1423698ec: mov rcx, rdx
    rcx = v14133;

    // 0x1423698ef: shr rcx, 0x3c
    rcx = t261;

    // 0x1423698f3: mov r10, rdx
    r10 = v14133;

    // 0x1423698f6: shr r10, 0x20
    r10 = t262;

    // 0x1423698fa: shr r10, cl
    r10 = t263;

    // 0x142369901: add rdi, r9
    rdi = v14094;

    // 0x142369904: xor r10, rdx
    r10 = t264;

    // 0x142369907: imul r10, rax
    r10 = t265;

    // 0x14236990b: xor r10, qword ptr [rbp - 0x108]
    r10 = t266;

    // 0x142369920: sub rax, rdi
    rax = t267;

    // 0x14236992b: mov rdx, r10
    rdx = v14185;

    // 0x14236992e: sub rdx, rdi
    rdx = t268;

    // 0x142369931: sub rdx, rax
    rdx = v14219;

    // 0x14236993e: mov r11, qword ptr [rbp - 0x78]
    r11 = v12265;

    // 0x142369942: xor r11, r10
    r11 = t269;

    // 0x142369945: imul r11, r10
    r11 = t270;

    // 0x142369949: mov rcx, r11
    rcx = v14246;

    // 0x14236994c: shr rcx, 0x3c
    rcx = t271;

    // 0x142369950: mov r13, r11
    r13 = v14246;

    // 0x142369953: shr r13, 0x20
    r13 = t272;

    // 0x142369957: shr r13, cl
    r13 = t273;

    // 0x142369964: add rcx, rdx
    rcx = t274;

    // 0x142369967: xor r13, r11
    r13 = t275;

    // 0x14236996a: imul r13, r10
    r13 = t276;

    // 0x14236996e: xor r13, qword ptr [rbp - 0xe8]
    r13 = t277;

    // 0x14236997e: add rsi, rdi
    rsi = v14166;

    // 0x142369981: mov rdx, r13
    rdx = v14296;

    // 0x142369984: sub rdx, rdi
    rdx = t278;

    // 0x142369987: sub rdx, rax
    rdx = v14319;

    // 0x14236998a: sub rdx, rcx
    rdx = v14327;

    // 0x142369997: sub rax, rsi
    rax = t279;

    // 0x14236999f: sub rdx, rax
    rdx = v14335;

    // 0x1423699ac: add rcx, rdx
    rcx = t280;

    // 0x1423699af: add rsi, qword ptr [rbp - 0x40]
    rsi = t281;

    // 0x1423699b3: add rsi, rax
    rsi = v14375;

    // 0x1423699b6: mov r9, qword ptr [rbp - 0x88]
    r9 = v12632;

    // 0x1423699cb: add rsi, rax
    rsi = t282;

    // 0x1423699ce: add rsi, rcx
    rsi = v14399;

    // 0x1423699de: mov rdx, rbx
    rdx = v13833;

    // 0x1423699ee: imul rax, r8
    rax = t283;

    // 0x1423699f2: sub rax, rdx
    rax = v14454;

    // 0x1423699f5: imul rax, r14
    rax = t284;

    // 0x1423699fd: add rax, rdx
    rax = v14466;

    // 0x142369a0d: sub rcx, rax
    rcx = t285;

    // 0x142369a1a: add rdx, rcx
    rdx = t286;

    // 0x142369a37: mov r15, qword ptr [rbp - 0x10]
    r15 = v14005;

    // 0x142369a3b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13962;

    // 0x142369a3f: or r15, rsi
    r15 = v14537;

    // 0x142369a46: sub r8, rax
    r8 = t287;

    // 0x142369a49: mov rcx, rdi
    rcx = v14527;

    // 0x142369a4c: xor rcx, qword ptr [rbp - 0x38]
    rcx = t288;

    // 0x142369a50: mov r10, rcx
    r10 = v14560;

    // 0x142369a57: sub r10, rax
    r10 = t289;

    // 0x142369a64: imul r11, rcx
    r11 = t290;

    // 0x142369a68: sub r11, rax
    r11 = t291;

    // 0x142369a6b: add rax, rdx
    rax = v14481;

    // 0x142369a6e: sub r8, rdx
    r8 = v14550;

    // 0x142369a71: sub r10, rdx
    r10 = v14580;

    // 0x142369a74: sub r11, rdx
    r11 = v14594;

    // 0x142369a7c: add rax, r8
    rax = v14602;

    // 0x142369a7f: sub r10, r8
    r10 = v14618;

    // 0x142369a82: sub r11, r8
    r11 = v14626;

    // 0x142369a85: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12681;

    // 0x142369a8d: add rax, r10
    rax = v14638;

    // 0x142369a90: sub r11, r10
    r11 = v14654;

    // 0x142369a97: add r11, rax
    r11 = v14668;

    // 0x142369a9a: mov rax, qword ptr [rbp - 0x30]
    rax = v14407;

    // 0x142369ab1: mov r10, qword ptr [rbp - 0xb8]
    r10 = v13695;

    // 0x142369ab8: imul rdx, r10
    rdx = t292;

    // 0x142369abc: mov rax, qword ptr [rbp - 0xb0]
    rax = v13747;

    // 0x142369ac3: sub rdx, rax
    rdx = t293;

    // 0x142369ac6: imul rdx, r14
    rdx = t294;

    // 0x142369aca: add rdx, rax
    rdx = t295;

    // 0x142369ad7: imul rax, r10
    rax = t296;

    // 0x142369ae5: imul r8, r10
    r8 = t297;

    // 0x142369ae9: sub r10, rdx
    r10 = t298;

    // 0x142369af0: sub rax, rdx
    rax = t299;

    // 0x142369af3: sub rax, rsi
    rax = v14774;

    // 0x142369afb: sub r8, rdx
    r8 = t300;

    // 0x142369afe: sub r8, rsi
    r8 = v14794;

    // 0x142369b05: sub r8, rax
    r8 = v14802;

    // 0x142369b08: sub r10, r11
    r10 = v14762;

    // 0x142369b0b: add rdx, r11
    rdx = v14742;

    // 0x142369b0e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12650;

    // 0x142369b15: or rsi, rcx
    rsi = v14662;

    // 0x142369b18: or rsi, qword ptr [rbp - 0x80]
    rsi = v12309;

    // 0x142369b20: sub r8, r10
    r8 = v14812;

    // 0x142369b23: add rdx, r10
    rdx = v14828;

    // 0x142369b26: mov r14, r9
    r14 = v14391;

    // 0x142369b2d: add rdx, r8
    rdx = v14864;

    // 0x142369b43: mov r9, qword ptr [rbp - 0x78]
    r9 = v12265;

    // 0x142369b47: imul rdx, r9
    rdx = t301;

    // 0x142369b4b: or rsi, r15
    rsi = v14539;

    // 0x142369b4e: mov r8, rsi
    r8 = v14907;

    // 0x142369b63: add r10, rdx
    r10 = v14903;

    // 0x142369b74: imul rax, r9
    rax = t302;

    // 0x142369b78: add r8, rax
    r8 = v14940;

    // 0x142369b7f: add r8, r10
    r8 = v14926;

    // 0x142369b87: mov rax, rbx
    rax = v13833;

    // 0x142369b8a: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13721;

    // 0x142369b91: or rax, rcx
    rax = v14977;

    // 0x142369b94: lea rdx, [rbx + rcx]
    rdx = v14977;

    // 0x142369b98: mov r8, rdx
    r8 = v14986;

    // 0x142369ba8: mov r10, rbx
    r10 = v13833;

    // 0x142369bae: and r8, r9
    r8 = t303;

    // 0x142369bb5: mov r11, rcx
    r11 = v14977;

    // 0x142369bb8: shr r11, 0x28
    r11 = t304;

    // 0x142369bbe: or eax, r11d
    rax = t305;

    // 0x142369bc4: adc ebx, r11d
    rbx = t306;

    // 0x142369bcd: sbb ebx, eax
    rbx = t307;

    // 0x142369bcf: shl rbx, 0x28
    rbx = t308;

    // 0x142369bd3: or rbx, rdx
    rbx = v15083;

    // 0x142369bd6: mov r8, qword ptr [rbp - 0x28]
    r8 = v13936;

    // 0x142369bda: mov rax, r8
    rax = v15097;

    // 0x142369bdd: mov r9, r14
    r9 = v14872;

    // 0x142369be0: or rax, r14
    rax = v15099;

    // 0x142369be3: or rax, rsi
    rax = v15103;

    // 0x142369be6: sub rcx, rbx
    rcx = t309;

    // 0x142369be9: imul rcx, rax
    rcx = t310;

    // 0x142369bed: add rcx, rbx
    rcx = t311;

    // 0x142369bf8: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13734;

    // 0x142369bff: sub rcx, rbx
    rcx = t312;

    // 0x142369c02: imul rcx, rax
    rcx = t313;

    // 0x142369c06: add rcx, rbx
    rcx = t314;

    // 0x142369c1b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v13274;

    // 0x142369c22: imul rax, rcx
    rax = t315;

    // 0x142369c26: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11634;

    // 0x142369c2a: sub rcx, rdx
    rcx = v15183;

    // 0x142369c32: sub rdi, rdx
    rdi = v14527;

    // 0x142369c35: add rdx, rcx
    rdx = v15199;

    // 0x142369c38: sub rax, rdx
    rax = v15185;

    // 0x142369c40: add rdx, rax
    rdx = v15227;

    // 0x142369c43: sub rdi, rcx
    rdi = v15203;

    // 0x142369c46: add rcx, rax
    rcx = v15227;

    // 0x142369c49: sub rdi, rax
    rdi = v15239;

    // 0x142369c4f: mov r14, qword ptr [rbp - 0x48]
    r14 = v12663;

    // 0x142369c57: add rdx, rcx
    rdx = v15273;

    // 0x142369c5a: sub rdi, rcx
    rdi = v15255;

    // 0x142369c5d: mov r11, r9
    r11 = v15101;

    // 0x142369c60: mov r10, qword ptr [rbp - 0x20]
    r10 = v12681;

    // 0x142369c64: or r11, r10
    r11 = v15295;

    // 0x142369c6b: add rdi, rdx
    rdi = v15277;

    // 0x142369c76: mov rax, qword ptr [rbp - 0x130]
    rax = v13085;

    // 0x142369c85: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v13386;

    // 0x142369c8c: mov rax, qword ptr [rbp - 0xd8]
    rax = v13816;

    // 0x142369c93: sub rcx, rax
    rcx = v15340;

    // 0x142369c96: imul rcx, r8
    rcx = t316;

    // 0x142369c9a: add rcx, rax
    rcx = v15352;

    // 0x142369c9d: or r15, r14
    r15 = v15271;

    // 0x142369ca0: mov rax, qword ptr [rbp - 0x38]
    rax = v13371;

    // 0x142369ca4: sub rax, rcx
    rax = t317;

    // 0x142369ca7: mov rdx, rcx
    rdx = v15356;

    // 0x142369cae: mov rsi, rax
    rsi = v15383;

    // 0x142369cbb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14560;

    // 0x142369cbf: imul rax, rcx
    rax = t318;

    // 0x142369cc3: sub rcx, rdx
    rcx = t319;

    // 0x142369cc6: sub rax, rdx
    rax = t320;

    // 0x142369cc9: add rdx, rsi
    rdx = v15381;

    // 0x142369ccc: sub rcx, rsi
    rcx = v15397;

    // 0x142369ccf: sub rax, rsi
    rax = v15405;

    // 0x142369cd6: add rdx, rcx
    rdx = v15413;

    // 0x142369cd9: sub rax, rcx
    rax = v15429;

    // 0x142369ce0: add rax, rdx
    rax = v15441;

    // 0x142369ceb: mov al, byte ptr [rbp - 1]
    rax = t321;

    // 0x142369cee: and al, byte ptr [rbp - 2]
    rax = t322;

    // 0x142369cf1: and al, byte ptr [rbp - 3]
    rax = t323;

    // 0x142369cf4: movzx ecx, al
    rcx = t324;

    // 0x142369cf7: mov r9, qword ptr [rbp - 0x68]
    r9 = v11530;

    // 0x142369cfb: or ecx, r9d
    rcx = t325;

    // 0x142369d04: mov r15, qword ptr [rbp - 0xe0]
    r15 = v13760;

    // 0x142369d0b: mov rax, r15
    rax = v15517;

    // 0x142369d2d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v13773;

    // 0x142369d3c: add rdi, rdx
    rdi = v15534;

    // 0x142369d3f: add rdi, rsi
    rdi = v15527;

    // 0x142369d42: add rax, r15
    rax = v15517;

    // 0x142369d58: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11941;

    // 0x142369d5f: mov rax, qword ptr [rbp - 0xf8]
    rax = v13837;

    // 0x142369d66: sub rsi, rax
    rsi = v15602;

    // 0x142369d69: imul r8, rsi
    r8 = t326;

    // 0x142369d6d: add rax, r8
    rax = v15614;

    // 0x142369d70: mov rbx, rax
    rbx = v15618;

    // 0x142369d7d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12265;

    // 0x142369d81: imul rax, rdi
    rax = t327;

    // 0x142369d85: sub rdi, rbx
    rdi = t328;

    // 0x142369d88: mov r15, qword ptr [rbp - 0x18]
    r15 = v13962;

    // 0x142369d90: add r8, rdi
    r8 = v15614;

    // 0x142369d93: sub rsi, r8
    rsi = t329;

    // 0x142369d96: sub rax, rbx
    rax = t330;

    // 0x142369d99: sub rax, rdi
    rax = v15666;

    // 0x142369d9c: mov r10, qword ptr [rbp - 0x10]
    r10 = v14005;

    // 0x142369da4: sub rsi, rax
    rsi = v15658;

    // 0x142369dab: mov rdx, qword ptr [rbp - 0x110]
    rdx = v13708;

    // 0x142369db2: sub rdx, rbx
    rdx = t331;

    // 0x142369db5: sub rdx, rdi
    rdx = v15702;

    // 0x142369db8: sub rdx, rax
    rdx = v15710;

    // 0x142369dbb: sub rdx, rsi
    rdx = v15718;

    // 0x142369dc2: add rdi, rbx
    rdi = v15626;

    // 0x142369dc5: add rdi, rax
    rdi = v15738;

    // 0x142369dc8: add rdi, rsi
    rdi = v15746;

    // 0x142369dcb: add rdi, rdx
    rdi = v15754;

    // 0x142369dce: mov rbx, qword ptr [rbp - 0x118]
    rbx = v13786;

    // 0x142369dd5: mov rax, rbx
    rax = v15770;

    // 0x142369df7: mov r11, qword ptr [rbp - 0x120]
    r11 = v13799;

    // 0x142369e06: add r8, rdx
    r8 = v15787;

    // 0x142369e09: add r8, rsi
    r8 = v15780;

    // 0x142369e0c: add rax, rbx
    rax = v15770;

    // 0x142369e37: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13680;

    // 0x142369e3b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v14076;

    // 0x142369e53: sub r13, rdi
    r13 = t332;

    // 0x142369e5a: sub r13, rdx
    r13 = v15899;

    // 0x142369e67: add rax, r13
    rax = t333;

    // 0x142369e6a: add rdx, rcx
    rdx = v15879;

    // 0x142369e7a: mov r11, qword ptr [rbp - 0x88]
    r11 = v12632;

    // 0x142369e85: add rcx, rax
    rcx = v15939;

    // 0x142369e9a: add rax, qword ptr [rbp - 0x58]
    rax = t334;

    // 0x142369ea3: mov r9, qword ptr [rbp - 0x138]
    r9 = v12746;

    // 0x142369eaa: mov rdx, rsi
    rdx = v15875;

    // 0x142369ebd: add rcx, rax
    rcx = v16000;

    // 0x142369ed2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v13936;

    // 0x142369ed6: imul rax, rcx
    rax = t335;

    // 0x142369ee4: imul rdx, rcx
    rdx = t336;

    // 0x142369ef2: add rcx, rdx
    rcx = t337;

    // 0x142369ef9: sub rdx, rcx
    rdx = v16037;

    // 0x142369f06: add rsi, rdx
    rsi = t338;

    // 0x142369f0d: sub rdx, rsi
    rdx = v16055;

    // 0x142369f1a: add rdi, rdx
    rdi = t339;

    // 0x142369f21: sub rdx, rdi
    rdx = v16077;

    // 0x142369f2e: add r8, rdx
    r8 = t340;

    // 0x142369f36: sub rdx, r8
    rdx = v16099;

    // 0x142369f43: add rdx, r10
    rdx = t341;

    // 0x142369f46: add rdx, 0x94e6e
    rdx = t342;

    // 0x142369f51: add rax, r9
    rax = t343;

    // 0x142369f54: add rax, rcx
    rax = v16151;

    // 0x142369f57: add rax, rsi
    rax = v16159;

    // 0x142369f5a: add rax, rdi
    rax = v16167;

    // 0x142369f5d: add rax, r8
    rax = v16175;

    // 0x142369f60: add rax, rdx
    rax = v16183;

    // 0x142369f6d: add rcx, rax
    rcx = t344;

    // 0x142369f70: add rcx, qword ptr [rbp - 0x30]
    rcx = t345;

    // 0x142369f7b: pop rbp
    rbp = v11332;

    // 0x1403cec44: mov rsp, r12
    rsp = v12744;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14688;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14878;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v10192;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14956;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15129;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15162;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15308;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10610;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10655;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10713;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15327;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15461;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15762;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16249;

    // 0x14014ff7b: mov rax, rcx
    rax = v16243;

    // 0x14014ff88: mov r10, rsi
    r10 = v16377;

    // 0x14014ff8b: imul r10, r8
    r10 = t346;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16385;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t347;

    // 0x14014ff96: mov rcx, r10
    rcx = v16385;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t348;

    // 0x14014ff9d: shr rbx, cl
    rbx = t349;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16299;

    // 0x14014ffa3: xor rbx, r10
    rbx = t350;

    // 0x14014ffa6: imul rbx, r8
    rbx = t351;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t352;

    // 0x14014ffad: shl rax, 0x30
    rax = t353;

    // 0x14014ffb1: or rax, r9
    rax = t354;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t355;

    // 0x14014ffc9: neg rcx
    rcx = t356;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t357;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t358;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t359;

    // 0x14014fff8: imul rdx, rbx
    rdx = t360;

    // 0x140150003: sub r9, rdx
    r9 = t361;

    // 0x140150006: mov rdx, rax
    rdx = v16441;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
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
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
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
    *(uint8_t*)0x7fff001feecf = t383;
    *(uint8_t*)0x7fff001feece = t384;
    *(uint8_t*)0x7fff001feecd = t385;
    *(uint8_t*)0x7fff001feecc = t386;
    *(uint8_t*)0x7fff001feecb = t387;
    *(uint8_t*)0x7fff001feeca = t388;
    *(uint8_t*)0x7fff001feec9 = t389;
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
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t404;
    *(uint8_t*)0x7fff001fef3e = t405;
    *(uint8_t*)0x7fff001fef3d = t406;
    *(uint8_t*)0x7fff001fef3c = t407;
    *(uint8_t*)0x7fff001fef3b = t408;
    *(uint8_t*)0x7fff001fef3a = t409;
    *(uint8_t*)0x7fff001fef39 = t410;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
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
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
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
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t432;
    *(uint8_t*)0x7fff001fef9e = t433;
    *(uint8_t*)0x7fff001fef9d = t434;
    *(uint8_t*)0x7fff001fef9c = t435;
    *(uint8_t*)0x7fff001fef9b = t436;
    *(uint8_t*)0x7fff001fef9a = t437;
    *(uint8_t*)0x7fff001fef99 = t438;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
    *(uint64_t*)0x7fff001fefb0 = v2049;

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

    // 0x1403db116: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140016b47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140016b58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a63b0c: push rbp
    *(uint8_t*)0x7fff001fee37 = t418;
    *(uint8_t*)0x7fff001fee36 = t419;
    *(uint8_t*)0x7fff001fee35 = t420;
    *(uint8_t*)0x7fff001fee34 = t421;
    *(uint8_t*)0x7fff001fee33 = t422;
    *(uint8_t*)0x7fff001fee32 = t423;
    *(uint8_t*)0x7fff001fee31 = t424;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a63b24: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141a63b43: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1eae9b7b548924c5;

    // 0x141a63b49: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2836;

    // 0x141a63b59: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1eae9b7b548924c6;

    // 0x141a63b5f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2866;

    // 0x141a63b73: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf47aba07880cdca0;

    // 0x141a63b7c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2900;

    // 0x141a63b88: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2915;

    // 0x141a63b96: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x141a63c27: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v2972;

    // 0x141a63c70: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t446;
    *(uint8_t*)0x7fff001fed5e = t447;
    *(uint8_t*)0x7fff001fed5d = t448;
    *(uint8_t*)0x7fff001fed5c = t449;
    *(uint8_t*)0x7fff001fed5b = t450;
    *(uint8_t*)0x7fff001fed5a = t451;
    *(uint8_t*)0x7fff001fed59 = t452;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141a63cc2: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a63cdd: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3333;

    // 0x141a63ce9: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t453;
    *(uint8_t*)0x7fff001fecc6 = t454;
    *(uint8_t*)0x7fff001fecc5 = t455;
    *(uint8_t*)0x7fff001fecc4 = t456;
    *(uint8_t*)0x7fff001fecc3 = t457;
    *(uint8_t*)0x7fff001fecc2 = t458;
    *(uint8_t*)0x7fff001fecc1 = t459;
    *(uint64_t*)0x7fff001fecc0 = v3346;

    // 0x141a63cf5: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t460;
    *(uint8_t*)0x7fff001fed7e = t461;
    *(uint8_t*)0x7fff001fed7d = t462;
    *(uint8_t*)0x7fff001fed7c = t463;
    *(uint8_t*)0x7fff001fed7b = t464;
    *(uint8_t*)0x7fff001fed7a = t465;
    *(uint8_t*)0x7fff001fed79 = t466;
    *(uint64_t*)0x7fff001fed78 = v3359;

    // 0x141a63d01: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v3372;

    // 0x141a63d10: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v3385;

    // 0x141a63d1c: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3398;

    // 0x141a63d2b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t474;
    *(uint8_t*)0x7fff001fed56 = t475;
    *(uint8_t*)0x7fff001fed55 = t476;
    *(uint8_t*)0x7fff001fed54 = t477;
    *(uint8_t*)0x7fff001fed53 = t478;
    *(uint8_t*)0x7fff001fed52 = t479;
    *(uint8_t*)0x7fff001fed51 = t480;
    *(uint64_t*)0x7fff001fed50 = v3411;

    // 0x141a63d3a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t481;
    *(uint8_t*)0x7fff001fec8e = t482;
    *(uint8_t*)0x7fff001fec8d = t483;
    *(uint8_t*)0x7fff001fec8c = t484;
    *(uint8_t*)0x7fff001fec8b = t485;
    *(uint8_t*)0x7fff001fec8a = t486;
    *(uint8_t*)0x7fff001fec89 = t487;
    *(uint64_t*)0x7fff001fec88 = v3424;

    // 0x141a63d49: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t488;
    *(uint8_t*)0x7fff001fec7e = t489;
    *(uint8_t*)0x7fff001fec7d = t490;
    *(uint8_t*)0x7fff001fec7c = t491;
    *(uint8_t*)0x7fff001fec7b = t492;
    *(uint8_t*)0x7fff001fec7a = t493;
    *(uint8_t*)0x7fff001fec79 = t494;
    *(uint64_t*)0x7fff001fec78 = v3437;

    // 0x141a63d58: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t495;
    *(uint8_t*)0x7fff001fec76 = t496;
    *(uint8_t*)0x7fff001fec75 = t497;
    *(uint8_t*)0x7fff001fec74 = t498;
    *(uint8_t*)0x7fff001fec73 = t499;
    *(uint8_t*)0x7fff001fec72 = t500;
    *(uint8_t*)0x7fff001fec71 = t501;
    *(uint64_t*)0x7fff001fec70 = v3450;

    // 0x141a63d67: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t502;
    *(uint8_t*)0x7fff001fed46 = t503;
    *(uint8_t*)0x7fff001fed45 = t504;
    *(uint8_t*)0x7fff001fed44 = t505;
    *(uint8_t*)0x7fff001fed43 = t506;
    *(uint8_t*)0x7fff001fed42 = t507;
    *(uint8_t*)0x7fff001fed41 = t508;
    *(uint64_t*)0x7fff001fed40 = v3463;

    // 0x141a63d9d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3495;

    // 0x141a63e2a: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v3664;

    // 0x141a63e37: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x82;
    *(uint8_t*)0x7fff001fecce = 0xdd;
    *(uint8_t*)0x7fff001feccd = 0x21;
    *(uint8_t*)0x7fff001feccc = 0x6b;
    *(uint8_t*)0x7fff001feccb = 0x8c;
    *(uint8_t*)0x7fff001fecca = 0xac;
    *(uint8_t*)0x7fff001fecc9 = 0x45;
    *(uint64_t*)0x7fff001fecc8 = v3684;

    // 0x141a63e41: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t509;
    *(uint8_t*)0x7fff001fecbe = t510;
    *(uint8_t*)0x7fff001fecbd = t511;
    *(uint8_t*)0x7fff001fecbc = t512;
    *(uint8_t*)0x7fff001fecbb = t513;
    *(uint8_t*)0x7fff001fecba = t514;
    *(uint8_t*)0x7fff001fecb9 = t515;
    *(uint64_t*)0x7fff001fecb8 = v3703;

    // 0x141a63e55: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xc3;
    *(uint8_t*)0x7fff001fec86 = 0x2b;
    *(uint8_t*)0x7fff001fec85 = 0xc1;
    *(uint8_t*)0x7fff001fec84 = 0x7;
    *(uint8_t*)0x7fff001fec83 = 0x90;
    *(uint8_t*)0x7fff001fec82 = 0xe6;
    *(uint8_t*)0x7fff001fec81 = 0xef;
    *(uint64_t*)0x7fff001fec80 = v3724;

    // 0x141a63e5f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x3c;
    *(uint8_t*)0x7fff001fec9e = 0xd3;
    *(uint8_t*)0x7fff001fec9d = 0xbe;
    *(uint8_t*)0x7fff001fec9c = 0xf9;
    *(uint8_t*)0x7fff001fec9b = 0x6e;
    *(uint8_t*)0x7fff001fec9a = 0xf9;
    *(uint8_t*)0x7fff001fec99 = 0x20;
    *(uint64_t*)0x7fff001fec98 = v3742;

    // 0x141a63e73: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x57;
    *(uint8_t*)0x7fff001feca6 = 0x11;
    *(uint8_t*)0x7fff001feca5 = 0xf4;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0xcd;
    *(uint8_t*)0x7fff001feca2 = 0x4;
    *(uint8_t*)0x7fff001feca1 = 0x9;
    *(uint64_t*)0x7fff001feca0 = v3763;

    // 0x141a63e7d: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t516;
    *(uint8_t*)0x7fff001fec96 = t517;
    *(uint8_t*)0x7fff001fec95 = t518;
    *(uint8_t*)0x7fff001fec94 = t519;
    *(uint8_t*)0x7fff001fec93 = t520;
    *(uint8_t*)0x7fff001fec92 = t521;
    *(uint8_t*)0x7fff001fec91 = t522;
    *(uint64_t*)0x7fff001fec90 = v3782;

    // 0x141a63e99: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3824;

    // 0x141a63ea7: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3542;

    // 0x141a63ed3: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x27;
    *(uint8_t*)0x7fff001fecee = 0x84;
    *(uint8_t*)0x7fff001feced = 0xc5;
    *(uint8_t*)0x7fff001fecec = 0x3d;
    *(uint8_t*)0x7fff001feceb = 0xf7;
    *(uint8_t*)0x7fff001fecea = 0x35;
    *(uint8_t*)0x7fff001fece9 = 0x9d;
    *(uint64_t*)0x7fff001fece8 = v3597;

    // 0x141a63f26: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v3993;

    // 0x141a63f36: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4025;

    // 0x141a63f4a: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4048;

    // 0x141a63f5f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4081;

    // 0x141a63f6d: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x141a63f81: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4122;

    // 0x141a6409e: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xee;
    *(uint64_t*)0x7fff001feca8 = v2673;

    // 0x141a64183: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4696;

    // 0x141a6419d: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3480;

    // 0x141a641bf: test r14d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a641d7: cmp eax, r12d
    *(bytes<0>*)<sym> = 0xffff8001;

    // 0x141a641e4: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a641f6: cmp ax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a64230: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4999;

    // 0x141a64241: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x141a64249: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x141a64259: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a642d4: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5121;

    // 0x141a64359: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a64369: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v5403;

    // 0x141a643a5: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x28;
    *(uint8_t*)0x7fff001fecd6 = 0xba;
    *(uint8_t*)0x7fff001fecd5 = 0x1f;
    *(uint8_t*)0x7fff001fecd4 = 0x5b;
    *(uint8_t*)0x7fff001fecd3 = 0x9e;
    *(uint8_t*)0x7fff001fecd2 = 0x84;
    *(uint8_t*)0x7fff001fecd1 = 0x7e;
    *(uint64_t*)0x7fff001fecd0 = v5458;

    // 0x141a643df: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5537;

    // 0x141a64427: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xb7;
    *(uint8_t*)0x7fff001fece6 = 0x13;
    *(uint8_t*)0x7fff001fece5 = 0x36;
    *(uint8_t*)0x7fff001fece4 = 0xfd;
    *(uint8_t*)0x7fff001fece3 = 0x36;
    *(uint8_t*)0x7fff001fece2 = 0x3;
    *(uint8_t*)0x7fff001fece1 = 0xea;
    *(uint64_t*)0x7fff001fece0 = v5620;

    // 0x141a64495: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5747;

    // 0x141a644a3: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v5768;

    // 0x141a644dc: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5831;

    // 0x141a64512: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5806;

    // 0x141a64529: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5929;

    // 0x141a64571: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a64583: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fedb0 = v6031;

    // 0x141a6458b: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v6048;

    // 0x141a645cb: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v6137;

    // 0x141a64666: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6304;

    // 0x141a646a1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6080;

    // 0x141a646d9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6446;

    // 0x141a64791: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6660;

    // 0x141a64833: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6827;

    // 0x141a64930: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7105;

    // 0x141a64974: mov qword ptr [r10 + rcx], r14
    *(uint64_t*)0x7fff001fedb0 = v7184;

    // 0x141a6498c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6f179ad2c1f94fd3;

    // 0x141a649d9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7284;

    // 0x141a64a25: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7376;

    // 0x141a64a49: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5700a0caa5488126;

    // 0x141a64a91: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x41ec333c7e806b73;

    // 0x141a64aa7: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v7438;

    // 0x141a64ada: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd5fcdba1ba8e0f7;

    // 0x141a64ae5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7603;

    // 0x141a64b03: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7631;

    // 0x141a64b50: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7737;

    // 0x141a64b85: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v7806;

    // 0x141a64c70: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8070;

    // 0x141a64c8b: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v7618;

    // 0x141a64cc2: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001fed48 = v8149;

    // 0x141a64cdf: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe35f64b2e8bab3c2;

    // 0x141a64cf3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8207;

    // 0x141a64d26: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v8278;

    // 0x141a64d4a: cmp qword ptr [rbp - 0x138], 0
    *(bytes<0>*)<sym> = v3993;

    // 0x141a64dd3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8399;

    // 0x141a64dda: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8515;

    // 0x141a64f9f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9132;

    // 0x141a64fc1: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t523;
    *(uint8_t*)0x7fff001fed7e = t524;
    *(uint8_t*)0x7fff001fed7d = t525;
    *(uint8_t*)0x7fff001fed7c = t526;
    *(uint8_t*)0x7fff001fed7b = t527;
    *(uint8_t*)0x7fff001fed7a = t528;
    *(uint8_t*)0x7fff001fed79 = t529;
    *(uint64_t*)0x7fff001fed78 = v9186;

    // 0x141a65001: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9266;

    // 0x141a65008: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v9286;

    // 0x141a6505a: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t530;
    *(uint8_t*)0x7fff001fed5e = t531;
    *(uint8_t*)0x7fff001fed5d = t532;
    *(uint8_t*)0x7fff001fed5c = t533;
    *(uint8_t*)0x7fff001fed5b = t534;
    *(uint8_t*)0x7fff001fed5a = t535;
    *(uint8_t*)0x7fff001fed59 = t536;
    *(uint64_t*)0x7fff001fed58 = v9362;

    // 0x141a6506c: or eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141a6506e: lea r12d, [rcx + r13]
    *(bytes<0>*)<sym> = t537;

    // 0x141a6507d: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v9402;

    // 0x141a65092: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v9437;

    // 0x141a650a6: and ebx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x141a650c2: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t539;

    // 0x141a650c6: or ecx, edi
    *(bytes<0>*)<sym> = t539;

    // 0x141a650ca: cmp esi, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x141a650d1: cmp r11d, ebx
    *(bytes<0>*)<sym> = t540;

    // 0x141a650d8: add r8d, edx
    *(bytes<0>*)<sym> = t541;

    // 0x141a650de: and ebx, eax
    *(bytes<0>*)<sym> = t542;

    // 0x141a650e0: sub r8d, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x141a650e3: sub r8d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x141a650e6: and eax, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x141a65104: cmp r10d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x141a6510b: add edi, edx
    *(bytes<0>*)<sym> = t547;

    // 0x141a6510d: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t548;

    // 0x141a6511d: cmp eax, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x141a65122: add ecx, esi
    *(bytes<0>*)<sym> = t550;

    // 0x141a65124: neg ecx
    *(bytes<0>*)<sym> = t551;

    // 0x141a65126: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t552;

    // 0x141a6514e: movzx eax, r15b
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x141a65173: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9821;

    // 0x141a6517e: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v9841;

    // 0x141a65190: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t555;
    *(uint8_t*)0x7fff001fed56 = t556;
    *(uint8_t*)0x7fff001fed55 = t557;
    *(uint8_t*)0x7fff001fed54 = t558;
    *(uint8_t*)0x7fff001fed53 = t559;
    *(uint8_t*)0x7fff001fed52 = t560;
    *(uint8_t*)0x7fff001fed51 = t561;
    *(uint64_t*)0x7fff001fed50 = v9869;

    // 0x141a651a1: and r12d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x141a651c6: lea r8d, [rdx + r15]
    *(bytes<0>*)<sym> = t563;

    // 0x141a651ca: or edx, r15d
    *(bytes<0>*)<sym> = t563;

    // 0x141a651cf: cmp edi, r12d
    *(bytes<0>*)<sym> = t564;

    // 0x141a651d8: cmp r11d, r12d
    *(bytes<0>*)<sym> = t564;

    // 0x141a651de: add r8d, esi
    *(bytes<0>*)<sym> = t565;

    // 0x141a651e4: and edi, eax
    *(bytes<0>*)<sym> = t566;

    // 0x141a651e6: sub r8d, edx
    *(bytes<0>*)<sym> = t567;

    // 0x141a651e9: sub r8d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x141a651ec: and eax, r8d
    *(bytes<0>*)<sym> = t569;

    // 0x141a651fe: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t570;
    *(uint8_t*)0x7fff001fedbe = t571;
    *(uint8_t*)0x7fff001fedbd = t572;
    *(uint8_t*)0x7fff001fedbc = t573;
    *(uint8_t*)0x7fff001fedbb = t574;
    *(uint8_t*)0x7fff001fedba = t575;
    *(uint8_t*)0x7fff001fedb9 = t576;
    *(uint64_t*)0x7fff001fedb8 = v10052;

    // 0x141a65205: or r8d, r10d
    *(bytes<0>*)<sym> = t577;

    // 0x141a6520b: cmp r9d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x141a65212: add r15d, esi
    *(bytes<0>*)<sym> = t579;

    // 0x141a65218: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t580;

    // 0x141a65223: and r9d, esi
    *(bytes<0>*)<sym> = t581;

    // 0x141a65226: or r9d, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141a6522b: cmp eax, edi
    *(bytes<0>*)<sym> = t583;

    // 0x141a65238: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v10155;

    // 0x141a6523c: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t584;
    *(uint8_t*)0x7fff001fee4e = t585;
    *(uint8_t*)0x7fff001fee4d = t586;
    *(uint8_t*)0x7fff001fee4c = t587;
    *(uint8_t*)0x7fff001fee4b = t588;
    *(uint8_t*)0x7fff001fee4a = t589;
    *(uint8_t*)0x7fff001fee49 = t590;
    *(uint64_t*)0x7fff001fee48 = v8888;

    // 0x141a65248: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t591;
    *(uint8_t*)0x7fff001fee76 = t592;
    *(uint8_t*)0x7fff001fee75 = t593;
    *(uint8_t*)0x7fff001fee74 = t594;
    *(uint8_t*)0x7fff001fee73 = t595;
    *(uint8_t*)0x7fff001fee72 = t596;
    *(uint8_t*)0x7fff001fee71 = t597;
    *(uint64_t*)0x7fff001fee70 = v10179;

    // 0x141a65254: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v10192;

    // 0x141a65260: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t598;
    *(uint8_t*)0x7fff001fee96 = t599;
    *(uint8_t*)0x7fff001fee95 = t600;
    *(uint8_t*)0x7fff001fee94 = t601;
    *(uint8_t*)0x7fff001fee93 = t602;
    *(uint8_t*)0x7fff001fee92 = t603;
    *(uint8_t*)0x7fff001fee91 = t604;
    *(uint64_t*)0x7fff001fee90 = v10205;

    // 0x141a65269: add edx, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x141a6526b: neg edx
    *(bytes<0>*)<sym> = t606;

    // 0x141a6526f: test edx, 0xffffff
    *(bytes<0>*)<sym> = t607;

    // 0x141a65278: and eax, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x141a6527a: or eax, esi
    *(bytes<0>*)<sym> = t609;

    // 0x141a6527c: add eax, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x141a6527f: add r13d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t577;

    // 0x141a65283: add r13d, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x141a65286: sub r13d, eax
    *(bytes<0>*)<sym> = t612;

    // 0x141a652b8: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t613;
    *(uint8_t*)0x7fff001fef2e = t614;
    *(uint8_t*)0x7fff001fef2d = t615;
    *(uint8_t*)0x7fff001fef2c = t616;
    *(uint8_t*)0x7fff001fef2b = t617;
    *(uint8_t*)0x7fff001fef2a = t618;
    *(uint8_t*)0x7fff001fef29 = t619;
    *(uint64_t*)0x7fff001fef28 = v10362;

    // 0x141a6535c: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v10575;

    // 0x141a6537d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t620;
    *(uint8_t*)0x7fff001fef3e = t621;
    *(uint8_t*)0x7fff001fef3d = t622;
    *(uint8_t*)0x7fff001fef3c = t623;
    *(uint8_t*)0x7fff001fef3b = t624;
    *(uint8_t*)0x7fff001fef3a = t625;
    *(uint8_t*)0x7fff001fef39 = t626;
    *(uint64_t*)0x7fff001fef38 = v10610;

    // 0x141a653a4: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t627;
    *(uint8_t*)0x7fff001fef46 = t628;
    *(uint8_t*)0x7fff001fef45 = t629;
    *(uint8_t*)0x7fff001fef44 = t630;
    *(uint8_t*)0x7fff001fef43 = t631;
    *(uint8_t*)0x7fff001fef42 = t632;
    *(uint8_t*)0x7fff001fef41 = t633;
    *(uint64_t*)0x7fff001fef40 = v10655;

    // 0x141a653d1: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t634;
    *(uint8_t*)0x7fff001fef66 = t635;
    *(uint8_t*)0x7fff001fef65 = t636;
    *(uint8_t*)0x7fff001fef64 = t637;
    *(uint8_t*)0x7fff001fef63 = t638;
    *(uint8_t*)0x7fff001fef62 = t639;
    *(uint8_t*)0x7fff001fef61 = t640;
    *(uint64_t*)0x7fff001fef60 = v10713;

    // 0x141a65406: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t641;
    *(uint8_t*)0x7fff001fef96 = t642;
    *(uint8_t*)0x7fff001fef95 = t643;
    *(uint8_t*)0x7fff001fef94 = t644;
    *(uint8_t*)0x7fff001fef93 = t645;
    *(uint8_t*)0x7fff001fef92 = t646;
    *(uint8_t*)0x7fff001fef91 = t647;
    *(uint64_t*)0x7fff001fef90 = v10757;

    // 0x141a65431: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x400;

    // 0x141a65438: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x141a654c7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v11010;

    // 0x141a6551c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11095;

    // 0x142368f82: push rbp
    *(uint8_t*)0x7fff001fee37 = t655;
    *(uint8_t*)0x7fff001fee36 = t656;
    *(uint8_t*)0x7fff001fee35 = t657;
    *(uint8_t*)0x7fff001fee34 = t658;
    *(uint8_t*)0x7fff001fee33 = t659;
    *(uint8_t*)0x7fff001fee32 = t660;
    *(uint8_t*)0x7fff001fee31 = t661;
    *(uint64_t*)0x7fff001fee30 = v11332;

    // 0x142368fc1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfd81b0bd4948d435;

    // 0x142368fc7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11393;

    // 0x142368fd7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfd81b0bd4948d436;

    // 0x142368fe0: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11423;

    // 0x142368feb: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v11359;

    // 0x142368ff2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11451;

    // 0x142369013: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11502;

    // 0x142369026: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf63d68f6ea5e867e;

    // 0x14236902c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11540;

    // 0x14236903c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd01444a54013d106;

    // 0x142369042: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11570;

    // 0x1423690b7: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11703;

    // 0x1423690bf: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v11721;

    // 0x1423690d0: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11634;

    // 0x1423690f6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11683;

    // 0x14236910a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v11823;

    // 0x142369151: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x2f;
    *(uint8_t*)0x7fff001fed0e = 0xf8;
    *(uint8_t*)0x7fff001fed0d = 0xe7;
    *(uint8_t*)0x7fff001fed0c = 0x97;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0xd9;
    *(uint8_t*)0x7fff001fed09 = 0xca;
    *(uint64_t*)0x7fff001fed08 = v11910;

    // 0x14236915c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v10153;

    // 0x1423691d3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t662;
    *(uint8_t*)0x7fff001fed96 = t663;
    *(uint8_t*)0x7fff001fed95 = t664;
    *(uint8_t*)0x7fff001fed94 = t665;
    *(uint8_t*)0x7fff001fed93 = t666;
    *(uint8_t*)0x7fff001fed92 = t667;
    *(uint8_t*)0x7fff001fed91 = t668;
    *(uint64_t*)0x7fff001fed90 = v11941;

    // 0x142369206: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t669;
    *(uint8_t*)0x7fff001fed2e = t670;
    *(uint8_t*)0x7fff001fed2d = t671;
    *(uint8_t*)0x7fff001fed2c = t672;
    *(uint8_t*)0x7fff001fed2b = t673;
    *(uint8_t*)0x7fff001fed2a = t674;
    *(uint8_t*)0x7fff001fed29 = t675;
    *(uint64_t*)0x7fff001fed28 = v12041;

    // 0x142369220: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xa0;
    *(uint8_t*)0x7fff001fedce = 0x4c;
    *(uint8_t*)0x7fff001fedcd = 0x39;
    *(uint8_t*)0x7fff001fedcc = 0x5b;
    *(uint8_t*)0x7fff001fedcb = 0xe0;
    *(uint8_t*)0x7fff001fedca = 0xc8;
    *(uint8_t*)0x7fff001fedc9 = 0xa0;
    *(uint64_t*)0x7fff001fedc8 = v11530;

    // 0x142369271: cmp r13, rax
    *(bytes<0>*)<sym> = t676;

    // 0x1423692a8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12309;

    // 0x1423692fc: cmp r13, rax
    *(bytes<0>*)<sym> = t677;

    // 0x142369303: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t678;
    *(uint8_t*)0x7fff001fee2d = t678;

    // 0x142369314: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t679;
    *(uint8_t*)0x7fff001fedbe = t680;
    *(uint8_t*)0x7fff001fedbd = t681;
    *(uint8_t*)0x7fff001fedbc = t682;
    *(uint8_t*)0x7fff001fedbb = t683;
    *(uint8_t*)0x7fff001fedba = t684;
    *(uint8_t*)0x7fff001fedb9 = t685;
    *(uint64_t*)0x7fff001fedb8 = v12265;

    // 0x14236933a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t686;
    *(uint8_t*)0x7fff001fed4e = t687;
    *(uint8_t*)0x7fff001fed4d = t688;
    *(uint8_t*)0x7fff001fed4c = t689;
    *(uint8_t*)0x7fff001fed4b = t690;
    *(uint8_t*)0x7fff001fed4a = t691;
    *(uint8_t*)0x7fff001fed49 = t692;
    *(uint64_t*)0x7fff001fed48 = v12334;

    // 0x14236934b: cmp r13, rax
    *(bytes<0>*)<sym> = t693;

    // 0x142369352: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t694;
    *(uint8_t*)0x7fff001fee2e = t694;

    // 0x14236938c: cmp r13, rax
    *(bytes<0>*)<sym> = t695;

    // 0x142369392: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = t696;
    *(uint8_t*)0x7fff001fee2f = t696;

    // 0x1423693a6: movzx eax, sil
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x1423693ad: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12632;

    // 0x1423693b8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12650;

    // 0x1423693c2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12663;

    // 0x1423693ca: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12681;

    // 0x142369443: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12794;

    // 0x14236946b: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v12746;

    // 0x142369545: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13085;

    // 0x1423695aa: cmp r10, r14
    *(bytes<0>*)<sym> = v13213;

    // 0x1423695ad: adc ebx, edx
    *(bytes<0>*)<sym> = t699;

    // 0x1423695b2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423695be: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t700;
    *(uint8_t*)0x7fff001fed36 = t701;
    *(uint8_t*)0x7fff001fed35 = t702;
    *(uint8_t*)0x7fff001fed34 = t703;
    *(uint8_t*)0x7fff001fed33 = t704;
    *(uint8_t*)0x7fff001fed32 = t705;
    *(uint8_t*)0x7fff001fed31 = t706;
    *(uint64_t*)0x7fff001fed30 = v13274;

    // 0x142369619: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t707;
    *(uint8_t*)0x7fff001fedfe = t708;
    *(uint8_t*)0x7fff001fedfd = t709;
    *(uint8_t*)0x7fff001fedfc = t710;
    *(uint8_t*)0x7fff001fedfb = t711;
    *(uint8_t*)0x7fff001fedfa = t712;
    *(uint8_t*)0x7fff001fedf9 = t713;
    *(uint64_t*)0x7fff001fedf8 = v13371;

    // 0x1423696d6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t714;
    *(uint8_t*)0x7fff001fed66 = t715;
    *(uint8_t*)0x7fff001fed65 = t716;
    *(uint8_t*)0x7fff001fed64 = t717;
    *(uint8_t*)0x7fff001fed63 = t718;
    *(uint8_t*)0x7fff001fed62 = t719;
    *(uint8_t*)0x7fff001fed61 = t720;
    *(uint64_t*)0x7fff001fed60 = v13386;

    // 0x142369722: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0x98;
    *(uint8_t*)0x7fff001fedf5 = 0x12;
    *(uint8_t*)0x7fff001fedf4 = 0xe;
    *(uint8_t*)0x7fff001fedf3 = 0x8c;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xb9;
    *(uint64_t*)0x7fff001fedf0 = v13680;

    // 0x142369730: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t721;
    *(uint8_t*)0x7fff001fed7e = t722;
    *(uint8_t*)0x7fff001fed7d = t723;
    *(uint8_t*)0x7fff001fed7c = t724;
    *(uint8_t*)0x7fff001fed7b = t725;
    *(uint8_t*)0x7fff001fed7a = t726;
    *(uint8_t*)0x7fff001fed79 = t727;
    *(uint64_t*)0x7fff001fed78 = v13695;

    // 0x14236973c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v13708;

    // 0x14236974b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t728;
    *(uint8_t*)0x7fff001fed76 = t729;
    *(uint8_t*)0x7fff001fed75 = t730;
    *(uint8_t*)0x7fff001fed74 = t731;
    *(uint8_t*)0x7fff001fed73 = t732;
    *(uint8_t*)0x7fff001fed72 = t733;
    *(uint8_t*)0x7fff001fed71 = t734;
    *(uint64_t*)0x7fff001fed70 = v13721;

    // 0x14236975a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t735;
    *(uint8_t*)0x7fff001fed6e = t736;
    *(uint8_t*)0x7fff001fed6d = t737;
    *(uint8_t*)0x7fff001fed6c = t738;
    *(uint8_t*)0x7fff001fed6b = t739;
    *(uint8_t*)0x7fff001fed6a = t740;
    *(uint8_t*)0x7fff001fed69 = t741;
    *(uint64_t*)0x7fff001fed68 = v13734;

    // 0x142369769: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t742;
    *(uint8_t*)0x7fff001fed86 = t743;
    *(uint8_t*)0x7fff001fed85 = t744;
    *(uint8_t*)0x7fff001fed84 = t745;
    *(uint8_t*)0x7fff001fed83 = t746;
    *(uint8_t*)0x7fff001fed82 = t747;
    *(uint8_t*)0x7fff001fed81 = t748;
    *(uint64_t*)0x7fff001fed80 = v13747;

    // 0x142369778: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13760;

    // 0x142369787: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13773;

    // 0x142369796: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13786;

    // 0x1423697a5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13799;

    // 0x1423697be: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13816;

    // 0x1423697e5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13837;

    // 0x14236981b: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13434;

    // 0x142369833: cmp r11, rcx
    *(bytes<0>*)<sym> = t749;

    // 0x142369840: and r14d, eax
    *(bytes<0>*)<sym> = t750;

    // 0x14236985c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13962;

    // 0x142369885: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14005;

    // 0x1423698ba: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x4;
    *(uint8_t*)0x7fff001fedd6 = 0x4f;
    *(uint8_t*)0x7fff001fedd5 = 0xae;
    *(uint8_t*)0x7fff001fedd4 = 0x1d;
    *(uint8_t*)0x7fff001fedd3 = 0x49;
    *(uint8_t*)0x7fff001fedd2 = 0x24;
    *(uint8_t*)0x7fff001fedd1 = 0x48;
    *(uint64_t*)0x7fff001fedd0 = v14076;

    // 0x142369912: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t751;
    *(uint8_t*)0x7fff001fedde = t752;
    *(uint8_t*)0x7fff001feddd = t753;
    *(uint8_t*)0x7fff001feddc = t754;
    *(uint8_t*)0x7fff001feddb = t755;
    *(uint8_t*)0x7fff001fedda = t756;
    *(uint8_t*)0x7fff001fedd9 = t757;
    *(uint64_t*)0x7fff001fedd8 = v14185;

    // 0x1423699d1: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t758;
    *(uint8_t*)0x7fff001fee06 = t759;
    *(uint8_t*)0x7fff001fee05 = t760;
    *(uint8_t*)0x7fff001fee04 = t761;
    *(uint8_t*)0x7fff001fee03 = t762;
    *(uint8_t*)0x7fff001fee02 = t763;
    *(uint8_t*)0x7fff001fee01 = t764;
    *(uint64_t*)0x7fff001fee00 = v14407;

    // 0x1423699f9: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t765;
    *(uint8_t*)0x7fff001fee0e = t766;
    *(uint8_t*)0x7fff001fee0d = t767;
    *(uint8_t*)0x7fff001fee0c = t768;
    *(uint8_t*)0x7fff001fee0b = t769;
    *(uint8_t*)0x7fff001fee0a = t770;
    *(uint8_t*)0x7fff001fee09 = t771;
    *(uint64_t*)0x7fff001fee08 = v13936;

    // 0x142369a53: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t772;
    *(uint8_t*)0x7fff001fede6 = t773;
    *(uint8_t*)0x7fff001fede5 = t774;
    *(uint8_t*)0x7fff001fede4 = t775;
    *(uint8_t*)0x7fff001fede3 = t776;
    *(uint8_t*)0x7fff001fede2 = t777;
    *(uint8_t*)0x7fff001fede1 = t778;
    *(uint64_t*)0x7fff001fede0 = v14560;

    // 0x142369a9e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t779;
    *(uint8_t*)0x7fff001fee46 = t780;
    *(uint8_t*)0x7fff001fee45 = t781;
    *(uint8_t*)0x7fff001fee44 = t782;
    *(uint8_t*)0x7fff001fee43 = t783;
    *(uint8_t*)0x7fff001fee42 = t784;
    *(uint8_t*)0x7fff001fee41 = t785;
    *(uint64_t*)0x7fff001fee40 = v14696;

    // 0x142369aa2: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t786;
    *(uint8_t*)0x7fff001fee4e = t787;
    *(uint8_t*)0x7fff001fee4d = t788;
    *(uint8_t*)0x7fff001fee4c = t789;
    *(uint8_t*)0x7fff001fee4b = t790;
    *(uint8_t*)0x7fff001fee4a = t791;
    *(uint8_t*)0x7fff001fee49 = t792;
    *(uint64_t*)0x7fff001fee48 = v14688;

    // 0x142369b30: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t793;
    *(uint8_t*)0x7fff001fee76 = t794;
    *(uint8_t*)0x7fff001fee75 = t795;
    *(uint8_t*)0x7fff001fee74 = t796;
    *(uint8_t*)0x7fff001fee73 = t797;
    *(uint8_t*)0x7fff001fee72 = t798;
    *(uint8_t*)0x7fff001fee71 = t799;
    *(uint64_t*)0x7fff001fee70 = v14878;

    // 0x142369b82: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t800;
    *(uint8_t*)0x7fff001fee96 = t801;
    *(uint8_t*)0x7fff001fee95 = t802;
    *(uint8_t*)0x7fff001fee94 = t803;
    *(uint8_t*)0x7fff001fee93 = t804;
    *(uint8_t*)0x7fff001fee92 = t805;
    *(uint8_t*)0x7fff001fee91 = t806;
    *(uint64_t*)0x7fff001fee90 = v14956;

    // 0x142369bbe: or eax, r11d
    *(bytes<0>*)<sym> = t807;

    // 0x142369bc1: cmp r8, r10
    *(bytes<0>*)<sym> = v15009;

    // 0x142369bc4: adc ebx, r11d
    *(bytes<0>*)<sym> = t808;

    // 0x142369bca: cmp r8, rdx
    *(bytes<0>*)<sym> = v15009;

    // 0x142369bcd: sbb ebx, eax
    *(bytes<0>*)<sym> = t809;

    // 0x142369bf0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t810;
    *(uint8_t*)0x7fff001feece = t811;
    *(uint8_t*)0x7fff001feecd = t812;
    *(uint8_t*)0x7fff001feecc = t813;
    *(uint8_t*)0x7fff001feecb = t814;
    *(uint8_t*)0x7fff001feeca = t815;
    *(uint8_t*)0x7fff001feec9 = t816;
    *(uint64_t*)0x7fff001feec8 = v15129;

    // 0x142369c09: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t817;
    *(uint8_t*)0x7fff001fef2e = t818;
    *(uint8_t*)0x7fff001fef2d = t819;
    *(uint8_t*)0x7fff001fef2c = t820;
    *(uint8_t*)0x7fff001fef2b = t821;
    *(uint8_t*)0x7fff001fef2a = t822;
    *(uint8_t*)0x7fff001fef29 = t823;
    *(uint64_t*)0x7fff001fef28 = v15162;

    // 0x142369c6e: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v15308;

    // 0x142369c7d: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15327;

    // 0x142369ce3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t824;
    *(uint8_t*)0x7fff001fef96 = t825;
    *(uint8_t*)0x7fff001fef95 = t826;
    *(uint8_t*)0x7fff001fef94 = t827;
    *(uint8_t*)0x7fff001fef93 = t828;
    *(uint8_t*)0x7fff001fef92 = t829;
    *(uint8_t*)0x7fff001fef91 = t830;
    *(uint64_t*)0x7fff001fef90 = v15461;

    // 0x142369cf4: movzx ecx, al
    *(bytes<0>*)<sym> = t831;
    *(bytes<0>*)<sym> = t832;

    // 0x142369cfb: or ecx, r9d
    *(bytes<0>*)<sym> = t833;

    // 0x142369d48: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v15572;

    // 0x142369d50: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v15564;

    // 0x142369e12: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t834;
    *(uint8_t*)0x7fff001fefb6 = t835;
    *(uint8_t*)0x7fff001fefb5 = t836;
    *(uint8_t*)0x7fff001fefb4 = t837;
    *(uint8_t*)0x7fff001fefb3 = t838;
    *(uint8_t*)0x7fff001fefb2 = t839;
    *(uint8_t*)0x7fff001fefb1 = t840;
    *(uint64_t*)0x7fff001fefb0 = v15762;

    // 0x142369e1a: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v15825;

    // 0x142369e22: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v15817;

    // 0x142369e88: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15953;

    // 0x142369ec0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v16008;

    // 0x1403cec47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xec;
    *(uint64_t*)0x7fff001fee38 = 0x1403cec4c;

    // 0x1403cec54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xec;
    *(uint64_t*)0x7fff001feff8 = 0x1403cec58;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t841;
    *(uint8_t*)0x7fff001feff6 = t842;
    *(uint8_t*)0x7fff001feff5 = t843;
    *(uint8_t*)0x7fff001feff4 = t844;
    *(uint8_t*)0x7fff001feff3 = t845;
    *(uint8_t*)0x7fff001feff2 = t846;
    *(uint8_t*)0x7fff001feff1 = t847;
    *(uint64_t*)0x7fff001feff0 = v16255;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t848;
    *(uint8_t*)0x7fff001fefee = t849;
    *(uint8_t*)0x7fff001fefed = t850;
    *(uint8_t*)0x7fff001fefec = t851;
    *(uint8_t*)0x7fff001fefeb = t852;
    *(uint8_t*)0x7fff001fefea = t853;
    *(uint8_t*)0x7fff001fefe9 = t854;
    *(uint64_t*)0x7fff001fefe8 = v16263;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t855;
    *(uint8_t*)0x7fff001fefe6 = t856;
    *(uint8_t*)0x7fff001fefe5 = t857;
    *(uint8_t*)0x7fff001fefe4 = t858;
    *(uint8_t*)0x7fff001fefe3 = t859;
    *(uint8_t*)0x7fff001fefe2 = t860;
    *(uint8_t*)0x7fff001fefe1 = t861;
    *(uint64_t*)0x7fff001fefe0 = v16295;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t862;
    *(uint8_t*)0x7fff001fefde = t863;
    *(uint8_t*)0x7fff001fefdd = t864;
    *(uint8_t*)0x7fff001fefdc = t865;
    *(uint8_t*)0x7fff001fefdb = t866;
    *(uint8_t*)0x7fff001fefda = t867;
    *(uint8_t*)0x7fff001fefd9 = t868;
    *(uint64_t*)0x7fff001fefd8 = v16293;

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
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;
```
