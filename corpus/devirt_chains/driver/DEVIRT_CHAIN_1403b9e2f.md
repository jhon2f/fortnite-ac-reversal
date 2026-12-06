# Devirtualized pseudocode — chain driver_1403b9e2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b9e2f` |
| seed | `0x17e673478e78874d` |
| insns_emulated | `4000` |
| expected_insns | `3627` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140b8c41b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3559 |
| raw mem_writes | 3764 |
| stmts after lifting | 7323 |
| constant-only writes before fold | 4594 |
| constant-only writes after fold  | 4594 |
| byte-stores coalesced | 393 |
| stmts killed by DCE | 3823 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x281cd0e2
   rdx = 0x423d50b1cccc8601
   r12 = 0x7fff001fee40
   r13 = 0x7fff001ff000
   rsp = 0x7fff001fec80
   rip = 0x140b8c41e
```

## CSE common sub-expressions

```
    t1 = (v2945 ^ v3153)
    t2 = (v3184 * v3166)
    t3 = (v3186 + v2054)
    t4 = (v10636 ^ v3153)
    t5 = (v10651 - v10669)
    t6 = (v10684 + v10669)
    t7 = (v13052 * v13054)
    t8 = (v13060 + v13054)
    t9 = (v13344 * v3166)
   t10 = (v13458 + v13346)
   t11 = (v13490 - v13483)
   t12 = (v13500 + v13492)
   t13 = (v13516 + v13510)
   t14 = (v14390 * v14392)
   t15 = (v14400 + v14392)
   t16 = (v14481 * v14477)
   t17 = (v14487 - v14475)
   t18 = (v14477 * v14497)
   t19 = (v14533 + v14475)
   t20 = (v14537 * v14497)
   t21 = (v14547 + v14483)
   t22 = (v14603 + v14587)
   t23 = (v15919 * v15155)
   t24 = (v15925 >> 0x27)
   t25 = zext<?>(v15936)
   t26 = -(v15952)
   t27 = (v15954 & v15962)
   t28 = zext<?>(v15979)
   t29 = (v15988 - v15921)
   t30 = (v16011 & v15962)
   t31 = concat(0x0, (((~(v16029) & ~(v16033)) == 1) ? 0x1 : 0x0))
   t32 = (v15990 + 0x9)
   t33 = (v16037 & v15962)
   t34 = zext<?>(v16071)
   t35 = zext<?>(v16074)
   t36 = zext<?>(v16083)
   t37 = zext<?>(v16091)
   t38 = (v16099 >> 0x3f)
   t39 = concat(0x0, (0x1 ^ extract<7:0>(v16101)))
   t40 = concat(0x0, (0x1 ^ extract<7:0>(v16091)))
   t41 = (v16137 << 0x27)
   t42 = (v16139 | v16013)
   t43 = (v16155 ^ v16153)
   t44 = (v16157 * v16153)
   t45 = (v16168 >> 0x3c)
   t46 = (v16177 >> 0x20)
   t47 = (v16179 >> (zext<64>(extract<7:0>(v16170)) & 0x3f))
   t48 = concat(0x0, ((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))))
   t49 = concat(0x0, (((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091)))
   t50 = (v16186 ^ v16164)
   t51 = (v16207 * v16153)
   t52 = (v16220 ^ v16218)
   t53 = (v16222 * v16218)
   t54 = (v16233 >> 0x3c)
   t55 = (v16242 >> 0x20)
   t56 = (v16244 >> (zext<64>(extract<7:0>(v16235)) & 0x3f))
   t57 = (v16251 ^ v16229)
   t58 = (v16258 * v16218)
   t59 = (v16214 ^ v16265)
   t60 = (v16278 ^ v16276)
   t61 = (v16280 * v16276)
   t62 = (v16291 >> 0x3c)
   t63 = (v16300 >> 0x20)
   t64 = (v16302 >> (zext<64>(extract<7:0>(v16293)) & 0x3f))
   t65 = (v16316 ^ v16269)
   t66 = (v16309 ^ v16287)
   t67 = (v16325 * v16276)
   t68 = (v16332 ^ v16265)
   t69 = (v16146 ^ v16343)
   t70 = (v16345 * v16343)
   t71 = (v16356 >> 0x3c)
   t72 = (v16365 >> 0x20)
   t73 = (v16367 >> (zext<64>(extract<7:0>(v16358)) & 0x3f))
   t74 = (v16381 ^ v16336)
   t75 = (v16383 | v16318)
   t76 = (v16374 ^ v16352)
   t77 = (v16397 * v16343)
   t78 = (v16404 ^ v16265)
   t79 = (v16415 ^ v16408)
   t80 = (v16417 | v16390)
   t81 = concat(0x0, ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091))))
   t82 = concat(extract<63:8>(v16424), ((v16429 == 0) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v16424), (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091)))))
   t84 = concat(0x0, (0x1 ^ (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091))))))
   t85 = concat(0x0, ((0x1 ^ (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091))))) & (0x1 ^ extract<7:0>(v16101))))
   t86 = concat(0x0, (((0x1 ^ (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091))))) & (0x1 ^ extract<7:0>(v16101))) ^ (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091))))))
   t87 = zext<?>(v16477)
   t88 = concat(extract<63:8>(v16478), v16476)
   t89 = zext<?>(v16505)
   t90 = zext<?>(v16508)
   t91 = (v16509 * v15260)
   t92 = (v16516 + v15251)
   t93 = (v16522 - v16516)
   t94 = (v16915 - v15921)
   t95 = (v17169 & v16962)
   t96 = concat(0x0, (((~(v17187) & ~(v17191)) == 1) ? 0x1 : 0x0))
   t97 = (v17143 + 0x8)
   t98 = (v17195 & v16962)
   t99 = zext<?>(v17218)
  t100 = zext<?>(v17221)
  t101 = zext<?>(v17230)
  t102 = zext<?>(v17238)
  t103 = concat(extract<63:8>(v17246), (extract<7:0>(v17246) ^ 0x1))
  t104 = concat(0x0, (0x1 ^ extract<7:0>(v17238)))
  t105 = concat(0x0, ((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)))
  t106 = concat(0x0, (((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238)))
  t107 = (v17219 << 0x27)
  t108 = (v17278 | v17171)
  t109 = (v17294 ^ v17292)
  t110 = (v17296 * v17292)
  t111 = (v17307 >> 0x3c)
  t112 = (v17316 >> 0x20)
  t113 = (v17318 >> (zext<64>(extract<7:0>(v17309)) & 0x3f))
  t114 = (v17325 ^ v17303)
  t115 = (v17341 ^ v17339)
  t116 = (v17343 * v17339)
  t117 = (v17354 >> 0x3c)
  t118 = (v17363 >> 0x20)
  t119 = (v17365 >> (zext<64>(extract<7:0>(v17356)) & 0x3f))
  t120 = (v17332 * v17292)
  t121 = (v17372 ^ v17350)
  t122 = (v17383 * v17339)
  t123 = (v17390 ^ v17379)
  t124 = (v17403 ^ v17401)
  t125 = (v17405 * v17401)
  t126 = (v17416 >> 0x3c)
  t127 = (v17425 >> 0x20)
  t128 = (v17427 >> (zext<64>(extract<7:0>(v17418)) & 0x3f))
  t129 = (v17441 ^ v17394)
  t130 = (v17434 ^ v17412)
  t131 = (v17450 * v17401)
  t132 = (v17457 ^ v17379)
  t133 = (v17468 ^ v17461)
  t134 = (v17470 | v17443)
  t135 = (v17285 ^ v17484)
  t136 = (v17486 * v17484)
  t137 = (v17497 >> 0x3c)
  t138 = (v17506 >> 0x20)
  t139 = (v17508 >> (zext<64>(extract<7:0>(v17499)) & 0x3f))
  t140 = (v17515 ^ v17493)
  t141 = (v17522 * v17484)
  t142 = (v17529 ^ v17379)
  t143 = (v17540 ^ v17533)
  t144 = (v17542 | v17477)
  t145 = concat(0x0, ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238))))
  t146 = concat(extract<63:8>(v17493), ((v17554 == 0) ? 0x1 : 0x0))
  t147 = concat(extract<63:8>(v17493), (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238)))))
  t148 = concat(0x0, (0x1 ^ (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238))))))
  t149 = concat(0x0, ((0x1 ^ (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238))))) & (extract<7:0>(v17246) ^ 0x1)))
  t150 = concat(0x0, (((0x1 ^ (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238))))) & (extract<7:0>(v17246) ^ 0x1)) ^ (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238))))))
  t151 = zext<?>(v17641)
  t152 = (v17626 | v17642)
  t153 = (v17666 * v17644)
  t154 = (v17674 - v17668)
  t155 = (v17692 + v17668)
  t156 = (v17700 + v17710)
  t157 = (v17769 * v17644)
  t158 = (v17775 - v17771)
  t159 = (v17791 + v17771)
  t160 = (v17801 + v17809)
  t161 = (v17885 * v17644)
  t162 = (v17887 - v17895)
  t163 = (v17907 + v17895)
  t164 = (v17915 + v17923)
  t165 = (v17963 * v17644)
  t166 = (v17984 - v17971)
  t167 = (v18000 + v17992)
  t168 = (v18010 + v17971)
  t169 = (v18018 + v18026)
  t170 = (v18312 ^ v18308)
  t171 = (v18314 * v18308)
  t172 = (v18325 >> 0x3c)
  t173 = (v18334 >> 0x20)
  t174 = (v18336 >> (zext<64>(extract<7:0>(v18327)) & 0x3f))
  t175 = (v18343 ^ v18321)
  t176 = (v18359 ^ v18357)
  t177 = (v18361 * v18357)
  t178 = (v18372 >> 0x3c)
  t179 = (v18381 >> 0x20)
  t180 = (v18383 >> (zext<64>(extract<7:0>(v18374)) & 0x3f))
  t181 = (v18350 * v18308)
  t182 = (v18390 ^ v18368)
  t183 = (v18401 * v18357)
  t184 = (v18397 ^ v18408)
  t185 = (v18421 ^ v18419)
  t186 = (v18423 * v18419)
  t187 = (v18434 >> 0x3c)
  t188 = (v18443 >> 0x20)
  t189 = (v18445 >> (zext<64>(extract<7:0>(v18436)) & 0x3f))
  t190 = (v18459 ^ v18412)
  t191 = (v18452 ^ v18430)
  t192 = (v18468 * v18419)
  t193 = (v18475 ^ v18408)
  t194 = (v18486 ^ v18479)
  t195 = concat(0x0, (0x1 & v16488))
  t196 = zext<?>(v18523)
  t197 = zext<?>(v18526)
  t198 = zext<?>(v18565)
  t199 = (v18566 | v18545)
  t200 = (v18602 * v18300)
  t201 = (v18488 | v18461)
  t202 = concat(0x0, ((v18620 == 1) ? 0x1 : 0x0))
  t203 = (v18626 ^ v18624)
  t204 = (v18628 * v18624)
  t205 = (v18639 >> 0x3c)
  t206 = (v18648 >> 0x20)
  t207 = (v18650 >> (zext<64>(extract<7:0>(v18641)) & 0x3f))
  t208 = (v18657 ^ v18635)
  t209 = (v18664 * v18624)
  t210 = (v18671 ^ v18408)
  t211 = concat(0x0, ((v18690 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v18696)
  t213 = (v18719 ^ v18717)
  t214 = (v18721 * v18717)
  t215 = (v18732 >> 0x3c)
  t216 = (v18741 >> 0x20)
  t217 = (v18743 >> (zext<64>(extract<7:0>(v18734)) & 0x3f))
  t218 = (v18750 ^ v18728)
  t219 = (v18757 * v18717)
  t220 = (v18764 ^ v18408)
  t221 = (v18300 + v18768)
  t222 = (v18786 - v18604)
  t223 = (v18796 + v18788)
  t224 = (v18798 * v18704)
  t225 = (v18604 + v18806)
  t226 = (v18292 + v18810)
  t227 = (v18820 - v18810)
  t228 = (v18830 + v18822)
  t229 = (v18812 + v19129)
  t230 = (v19215 - v18604)
  t231 = (v19223 - v18806)
  t232 = (v19231 - v19129)
  t233 = (v19247 + v19239)
  t234 = (v19477 * v19485)
  t235 = (v19502 * v19485)
  t236 = (v19485 * v19554)
  t237 = (v19554 - v19564)
  t238 = (v19587 + v19579)
  t239 = (v19589 * v19597)
  t240 = (v19579 - v19599)
  t241 = (v19622 + v19614)
  t242 = (v19614 - v19634)
  t243 = (v19657 + v19649)
  t244 = (v19691 - v19689)
  t245 = (v19701 + v19689)
  t246 = (v19758 * v19754)
  t247 = (v19764 * v19756)
  t248 = (v19775 * v19756)
  t249 = (v19756 * v19781)
  t250 = (v19787 + v19760)
  t251 = (v19811 - v19801)
  t252 = (v19813 + v19807)
  t253 = (v19783 + v19801)
  t254 = (v19801 + v19839)
  t255 = (v19760 - v19849)
  t256 = (v19857 + v19845)
  t257 = (v19839 + v19829)
  t258 = (v19791 - v19887)
  t259 = (v19903 * v18566)
  t260 = -(v19887)
  t261 = (v19915 - v19911)
  t262 = (v19895 + v19911)
  t263 = (v19771 + v19923)
  t264 = (v19777 + v19923)
  t265 = (v19923 * v18545)
  t266 = (v19939 - v19955)
  t267 = (v19947 - v19955)
  t268 = (v19931 + v19955)
  t269 = (v19959 * v19597)
  t270 = (v19967 - v19983)
  t271 = (v19975 + v19983)
  t272 = (v19995 + v20014)
  t273 = (v19562 * v20109)
  t274 = (v20101 + v20127)
  t275 = -(v20127)
  t276 = (v20139 - v20127)
  t277 = (v20155 * v19597)
  t278 = (v20147 + v20171)
  t279 = (v20163 - v20171)
  t280 = (v20191 + v20175)
  t281 = (v20256 * v20252)
  t282 = (v20262 * v20254)
  t283 = (v20284 * v20254)
  t284 = (v20254 * v20301)
  t285 = (v20309 + v20258)
  t286 = (v20346 - v20336)
  t287 = (v20348 + v20342)
  t288 = (v20307 + v20336)
  t289 = (v20336 + v20372)
  t290 = (v20258 - v20395)
  t291 = (v20403 + v20366)
  t292 = (v20724 | v20726)
  t293 = (v20728 * v20716)
  t294 = (v20750 - v20735)
  t295 = (v20829 - v20821)
  t296 = (v20831 * v20726)
  t297 = (v20866 * v20726)
  t298 = -(v20821)
  t299 = (v20889 - v20839)
  t300 = (v20939 * v20941)
  t301 = (v20958 - v20874)
  t302 = (v20941 * v20966)
  t303 = concat(extract<63:8>(v21016), ~(v16476))
  t304 = (v21027 - v21035)
  t305 = concat(0x0, (0x1 & ~(v16476)))
  t306 = concat(extract<63:8>(v21069), ~(v17640))
  t307 = concat(0x0, ~(v17640))
  t308 = concat(0x0, (~(v17640) & (0x1 & ~(v16476))))
  t309 = zext<?>(v21090)
  t310 = zext<?>(v21093)
  t311 = zext<?>(v21103)
  t312 = (v21104 * v21111)
  t313 = (v21128 * v21111)
  t314 = (v21134 * v21113)
  t315 = (v21136 + v21130)
  t316 = (v21148 - v15425)
  t317 = (v21158 * v21101)
  t318 = (v21170 - v21035)
  t319 = (v21186 - v21166)
  t320 = (v19395 - v20796)
  t321 = (v21208 * v21101)
  t322 = (v21225 - v21210)
  t323 = (v21235 - v19487)
  t324 = (v20269 + v20897)
  t325 = (v21262 - v21264)
  t326 = (v21266 * v21101)
  t327 = (v20286 + v20897)
  t328 = (v21291 - v21264)
  t329 = (v21293 - v21278)
  t330 = (v21317 - v21315)
  t331 = (v21319 * v21327)
  t332 = (v21333 - v21315)
  t333 = (v21343 - v21329)
  t334 = (v21372 - v15181)
  t335 = (v21386 | v21327)
  t336 = (v21388 * v21150)
  t337 = (v21395 + v15425)
  t338 = (v21440 + v20735)
  t339 = (v21456 + v21166)
  t340 = (v21464 + v21204)
  t341 = (v21493 + v19437)
  t342 = (v21495 + v21210)
  t343 = (v21503 + v21247)
  t344 = (v20372 + v20376)
  t345 = (v21538 + v20839)
  t346 = (v21546 + v20943)
  t347 = (v21554 + v21274)
  t348 = (v21562 + v21311)
  t349 = (v21597 + v20874)
  t350 = (v21605 + v20974)
  t351 = (v21613 + v21329)
  t352 = (v21621 + v21353)
  t353 = (v21648 * v15155)
  t354 = (v21654 * v21113)
  t355 = (v21656 + v21650)
  t356 = (v21368 + v21660)
  t357 = (v21382 + v15181)
  t358 = (v21706 - v21708)
  t359 = (v21710 - v21718)
  t360 = (v21730 + v21728)
  t361 = (v21732 * v18697)
  t362 = (v21746 + v21718)
  t363 = (v21762 + v21754)
  t364 = (v21764 + v21740)
  t365 = (v21824 + v19564)
  t366 = (v21832 + v19599)
  t367 = (v21840 + v19634)
  t368 = (v21866 + v21864)
  t369 = (v21868 + v19261)
  t370 = (v22026 * v22024)
  t371 = (v22032 >> 0x20)
  t372 = (v22041 >> 0x3c)
  t373 = (v22034 >> (zext<64>(extract<7:0>(v22043)) & 0x3f))
  t374 = extract<63:56>(v2048)
  t375 = extract<55:48>(v2048)
  t376 = extract<47:40>(v2048)
  t377 = extract<39:32>(v2048)
  t378 = extract<31:24>(v2048)
  t379 = extract<23:16>(v2048)
  t380 = extract<15:8>(v2048)
  t381 = extract<63:56>(v2050)
  t382 = extract<55:48>(v2050)
  t383 = extract<47:40>(v2050)
  t384 = extract<39:32>(v2050)
  t385 = extract<31:24>(v2050)
  t386 = extract<23:16>(v2050)
  t387 = extract<15:8>(v2050)
  t388 = extract<63:56>(v2054)
  t389 = extract<55:48>(v2054)
  t390 = extract<47:40>(v2054)
  t391 = extract<39:32>(v2054)
  t392 = extract<31:24>(v2054)
  t393 = extract<23:16>(v2054)
  t394 = extract<15:8>(v2054)
  t395 = extract<63:56>(v2058)
  t396 = extract<55:48>(v2058)
  t397 = extract<47:40>(v2058)
  t398 = extract<39:32>(v2058)
  t399 = extract<31:24>(v2058)
  t400 = extract<23:16>(v2058)
  t401 = extract<15:8>(v2058)
  t402 = extract<63:56>(v2056)
  t403 = extract<55:48>(v2056)
  t404 = extract<47:40>(v2056)
  t405 = extract<39:32>(v2056)
  t406 = extract<31:24>(v2056)
  t407 = extract<23:16>(v2056)
  t408 = extract<15:8>(v2056)
  t409 = extract<63:56>(v2051)
  t410 = extract<55:48>(v2051)
  t411 = extract<47:40>(v2051)
  t412 = extract<39:32>(v2051)
  t413 = extract<31:24>(v2051)
  t414 = extract<23:16>(v2051)
  t415 = extract<15:8>(v2051)
  t416 = extract<63:56>(v2053)
  t417 = extract<55:48>(v2053)
  t418 = extract<47:40>(v2053)
  t419 = extract<39:32>(v2053)
  t420 = extract<31:24>(v2053)
  t421 = extract<23:16>(v2053)
  t422 = extract<15:8>(v2053)
  t423 = extract<63:56>(v2055)
  t424 = extract<55:48>(v2055)
  t425 = extract<47:40>(v2055)
  t426 = extract<39:32>(v2055)
  t427 = extract<31:24>(v2055)
  t428 = extract<23:16>(v2055)
  t429 = extract<15:8>(v2055)
  t430 = extract<63:56>(v2057)
  t431 = extract<55:48>(v2057)
  t432 = extract<47:40>(v2057)
  t433 = extract<39:32>(v2057)
  t434 = extract<31:24>(v2057)
  t435 = extract<23:16>(v2057)
  t436 = extract<15:8>(v2057)
  t437 = extract<63:56>(v2403)
  t438 = extract<55:48>(v2403)
  t439 = extract<47:40>(v2403)
  t440 = extract<39:32>(v2403)
  t441 = extract<31:24>(v2403)
  t442 = extract<23:16>(v2403)
  t443 = extract<15:8>(v2403)
  t444 = extract<63:56>(v2059)
  t445 = extract<55:48>(v2059)
  t446 = extract<47:40>(v2059)
  t447 = extract<39:32>(v2059)
  t448 = extract<31:24>(v2059)
  t449 = extract<23:16>(v2059)
  t450 = extract<15:8>(v2059)
  t451 = extract<63:56>(v2049)
  t452 = extract<55:48>(v2049)
  t453 = extract<47:40>(v2049)
  t454 = extract<39:32>(v2049)
  t455 = extract<31:24>(v2049)
  t456 = extract<23:16>(v2049)
  t457 = extract<15:8>(v2049)
  t458 = extract<63:56>(v3153)
  t459 = extract<55:48>(v3153)
  t460 = extract<47:40>(v3153)
  t461 = extract<39:32>(v3153)
  t462 = extract<31:24>(v3153)
  t463 = extract<23:16>(v3153)
  t464 = extract<15:8>(v3153)
  t465 = extract<63:56>(v3166)
  t466 = extract<55:48>(v3166)
  t467 = extract<47:40>(v3166)
  t468 = extract<39:32>(v3166)
  t469 = extract<31:24>(v3166)
  t470 = extract<23:16>(v3166)
  t471 = extract<15:8>(v3166)
  t472 = extract<63:56>(v3190)
  t473 = extract<55:48>(v3190)
  t474 = extract<47:40>(v3190)
  t475 = extract<39:32>(v3190)
  t476 = extract<31:24>(v3190)
  t477 = extract<23:16>(v3190)
  t478 = extract<15:8>(v3190)
  t479 = extract<63:56>(v3331)
  t480 = extract<55:48>(v3331)
  t481 = extract<47:40>(v3331)
  t482 = extract<39:32>(v3331)
  t483 = extract<31:24>(v3331)
  t484 = extract<23:16>(v3331)
  t485 = extract<15:8>(v3331)
  t486 = extract<63:56>(v3357)
  t487 = extract<55:48>(v3357)
  t488 = extract<47:40>(v3357)
  t489 = extract<39:32>(v3357)
  t490 = extract<31:24>(v3357)
  t491 = extract<23:16>(v3357)
  t492 = extract<15:8>(v3357)
  t493 = extract<63:56>(v3396)
  t494 = extract<55:48>(v3396)
  t495 = extract<47:40>(v3396)
  t496 = extract<39:32>(v3396)
  t497 = extract<31:24>(v3396)
  t498 = extract<23:16>(v3396)
  t499 = extract<15:8>(v3396)
  t500 = extract<63:56>(v3422)
  t501 = extract<55:48>(v3422)
  t502 = extract<47:40>(v3422)
  t503 = extract<39:32>(v3422)
  t504 = extract<31:24>(v3422)
  t505 = extract<23:16>(v3422)
  t506 = extract<15:8>(v3422)
  t507 = extract<63:56>(v10688)
  t508 = extract<55:48>(v10688)
  t509 = extract<47:40>(v10688)
  t510 = extract<39:32>(v10688)
  t511 = extract<31:24>(v10688)
  t512 = extract<23:16>(v10688)
  t513 = extract<15:8>(v10688)
  t514 = extract<63:56>(v11791)
  t515 = extract<55:48>(v11791)
  t516 = extract<47:40>(v11791)
  t517 = extract<39:32>(v11791)
  t518 = extract<31:24>(v11791)
  t519 = extract<23:16>(v11791)
  t520 = extract<15:8>(v11791)
  t521 = extract<63:56>(v13064)
  t522 = extract<55:48>(v13064)
  t523 = extract<47:40>(v13064)
  t524 = extract<39:32>(v13064)
  t525 = extract<31:24>(v13064)
  t526 = extract<23:16>(v13064)
  t527 = extract<15:8>(v13064)
  t528 = extract<63:56>(v13462)
  t529 = extract<55:48>(v13462)
  t530 = extract<47:40>(v13462)
  t531 = extract<39:32>(v13462)
  t532 = extract<31:24>(v13462)
  t533 = extract<23:16>(v13462)
  t534 = extract<15:8>(v13462)
  t535 = extract<63:56>(v13524)
  t536 = extract<55:48>(v13524)
  t537 = extract<47:40>(v13524)
  t538 = extract<39:32>(v13524)
  t539 = extract<31:24>(v13524)
  t540 = extract<23:16>(v13524)
  t541 = extract<15:8>(v13524)
  t542 = extract<63:56>(v14186)
  t543 = extract<55:48>(v14186)
  t544 = extract<47:40>(v14186)
  t545 = extract<39:32>(v14186)
  t546 = extract<31:24>(v14186)
  t547 = extract<23:16>(v14186)
  t548 = extract<15:8>(v14186)
  t549 = extract<63:56>(v14404)
  t550 = extract<55:48>(v14404)
  t551 = extract<47:40>(v14404)
  t552 = extract<39:32>(v14404)
  t553 = extract<31:24>(v14404)
  t554 = extract<23:16>(v14404)
  t555 = extract<15:8>(v14404)
  t556 = extract<63:56>(v14607)
  t557 = extract<55:48>(v14607)
  t558 = extract<47:40>(v14607)
  t559 = extract<39:32>(v14607)
  t560 = extract<31:24>(v14607)
  t561 = extract<23:16>(v14607)
  t562 = extract<15:8>(v14607)
  t563 = extract<63:56>(v14859)
  t564 = extract<55:48>(v14859)
  t565 = extract<47:40>(v14859)
  t566 = extract<39:32>(v14859)
  t567 = extract<31:24>(v14859)
  t568 = extract<23:16>(v14859)
  t569 = extract<15:8>(v14859)
  t570 = extract<63:56>(v14899)
  t571 = extract<55:48>(v14899)
  t572 = extract<47:40>(v14899)
  t573 = extract<39:32>(v14899)
  t574 = extract<31:24>(v14899)
  t575 = extract<23:16>(v14899)
  t576 = extract<15:8>(v14899)
  t577 = extract<63:56>(v14912)
  t578 = extract<55:48>(v14912)
  t579 = extract<47:40>(v14912)
  t580 = extract<39:32>(v14912)
  t581 = extract<31:24>(v14912)
  t582 = extract<23:16>(v14912)
  t583 = extract<15:8>(v14912)
  t584 = extract<63:56>(v15044)
  t585 = extract<55:48>(v15044)
  t586 = extract<47:40>(v15044)
  t587 = extract<39:32>(v15044)
  t588 = extract<31:24>(v15044)
  t589 = extract<23:16>(v15044)
  t590 = extract<15:8>(v15044)
  t591 = extract<63:56>(v15090)
  t592 = extract<55:48>(v15090)
  t593 = extract<47:40>(v15090)
  t594 = extract<39:32>(v15090)
  t595 = extract<31:24>(v15090)
  t596 = extract<23:16>(v15090)
  t597 = extract<15:8>(v15090)
  t598 = extract<63:56>(v15129)
  t599 = extract<55:48>(v15129)
  t600 = extract<47:40>(v15129)
  t601 = extract<39:32>(v15129)
  t602 = extract<31:24>(v15129)
  t603 = extract<23:16>(v15129)
  t604 = extract<15:8>(v15129)
  t605 = extract<63:56>(v15155)
  t606 = extract<55:48>(v15155)
  t607 = extract<47:40>(v15155)
  t608 = extract<39:32>(v15155)
  t609 = extract<31:24>(v15155)
  t610 = extract<23:16>(v15155)
  t611 = extract<15:8>(v15155)
  t612 = extract<63:56>(v15168)
  t613 = extract<55:48>(v15168)
  t614 = extract<47:40>(v15168)
  t615 = extract<39:32>(v15168)
  t616 = extract<31:24>(v15168)
  t617 = extract<23:16>(v15168)
  t618 = extract<15:8>(v15168)
  t619 = extract<63:56>(v15181)
  t620 = extract<55:48>(v15181)
  t621 = extract<47:40>(v15181)
  t622 = extract<39:32>(v15181)
  t623 = extract<31:24>(v15181)
  t624 = extract<23:16>(v15181)
  t625 = extract<15:8>(v15181)
  t626 = (0x1721439 - extract<31:0>(v15927))
  t627 = (v15964 - 0x1)
  t628 = ((v15936 + 0xffffffff) + zext<?>(v15973))
  t629 = extract<63:56>(v15921)
  t630 = extract<55:48>(v15921)
  t631 = extract<47:40>(v15921)
  t632 = extract<39:32>(v15921)
  t633 = extract<31:24>(v15921)
  t634 = extract<23:16>(v15921)
  t635 = extract<15:8>(v15921)
  t636 = (v15964 - v16013)
  t637 = (v16045 - v16013)
  t638 = extract<63:56>(v16013)
  t639 = extract<55:48>(v16013)
  t640 = extract<47:40>(v16013)
  t641 = extract<39:32>(v16013)
  t642 = extract<31:24>(v16013)
  t643 = extract<23:16>(v16013)
  t644 = extract<15:8>(v16013)
  t645 = extract<31:0>((v15980 + v16035))
  t646 = ((v15979 + extract<31:0>(v16035)) + zext<?>(v16054))
  t647 = (v16074 >> 0x18)
  t648 = (v16083 & 0x1)
  t649 = extract<63:56>(v16101)
  t650 = extract<55:48>(v16101)
  t651 = extract<47:40>(v16101)
  t652 = extract<39:32>(v16101)
  t653 = extract<31:24>(v16101)
  t654 = extract<23:16>(v16101)
  t655 = extract<15:8>(v16101)
  t656 = (((0x1 ^ (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091))))) & (0x1 ^ extract<7:0>(v16101))) ^ (((v16429 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v16091)) & (0x1 ^ extract<7:0>(v16101))) ^ extract<7:0>(v16091)))))
  t657 = zext<?>(v16476)
  t658 = extract<63:56>(v16478)
  t659 = extract<55:48>(v16478)
  t660 = extract<47:40>(v16478)
  t661 = extract<39:32>(v16478)
  t662 = extract<31:24>(v16477)
  t663 = extract<23:16>(v16477)
  t664 = extract<15:8>(v16477)
  t665 = (v16505 & 0x1)
  t666 = (v16013 - v17171)
  t667 = (v17203 - v17171)
  t668 = extract<31:0>((v16072 + v17193))
  t669 = ((v16071 + extract<31:0>(v17193)) + zext<?>(v17212))
  t670 = (v17221 >> 0x18)
  t671 = (v17230 & 0x1)
  t672 = (((0x1 ^ (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238))))) & (extract<7:0>(v17246) ^ 0x1)) ^ (((v17554 == 0) ? 0x1 : 0x0) & ~((((0x1 ^ extract<7:0>(v17238)) & (extract<7:0>(v17246) ^ 0x1)) ^ extract<7:0>(v17238)))))
  t673 = zext<?>(v17640)
  t674 = extract<63:56>(v17642)
  t675 = extract<55:48>(v17642)
  t676 = extract<47:40>(v17642)
  t677 = extract<39:32>(v17642)
  t678 = extract<31:24>(v17641)
  t679 = extract<23:16>(v17641)
  t680 = extract<15:8>(v17641)
  t681 = (0x1 & v16488)
  t682 = zext<?>(v18522)
  t683 = (v18523 & 0x1)
  t684 = extract<63:56>(v18527)
  t685 = extract<55:48>(v18527)
  t686 = extract<47:40>(v18527)
  t687 = extract<39:32>(v18527)
  t688 = extract<31:24>(v18526)
  t689 = extract<23:16>(v18526)
  t690 = extract<15:8>(v18526)
  t691 = extract<63:56>(v18545)
  t692 = extract<55:48>(v18545)
  t693 = extract<47:40>(v18545)
  t694 = extract<39:32>(v18545)
  t695 = (0x1 & v17641)
  t696 = extract<63:56>(v18566)
  t697 = extract<55:48>(v18566)
  t698 = extract<47:40>(v18566)
  t699 = extract<39:32>(v18566)
  t700 = extract<31:24>(v18565)
  t701 = extract<23:16>(v18565)
  t702 = extract<15:8>(v18565)
  t703 = extract<63:56>(v18584)
  t704 = extract<55:48>(v18584)
  t705 = extract<47:40>(v18584)
  t706 = extract<39:32>(v18584)
  t707 = extract<31:24>(v18584)
  t708 = extract<23:16>(v18584)
  t709 = extract<15:8>(v18584)
  t710 = (v18675 - v18682)
  t711 = (extract<31:0>(v18694) & extract<31:0>(v18622))
  t712 = extract<63:56>(v18697)
  t713 = extract<55:48>(v18697)
  t714 = extract<47:40>(v18697)
  t715 = extract<39:32>(v18697)
  t716 = extract<31:24>(v18696)
  t717 = extract<23:16>(v18696)
  t718 = extract<15:8>(v18696)
  t719 = extract<63:56>(v18768)
  t720 = extract<55:48>(v18768)
  t721 = extract<47:40>(v18768)
  t722 = extract<39:32>(v18768)
  t723 = extract<31:24>(v18768)
  t724 = extract<23:16>(v18768)
  t725 = extract<15:8>(v18768)
  t726 = extract<63:56>(v19261)
  t727 = extract<55:48>(v19261)
  t728 = extract<47:40>(v19261)
  t729 = extract<39:32>(v19261)
  t730 = extract<31:24>(v19261)
  t731 = extract<23:16>(v19261)
  t732 = extract<15:8>(v19261)
  t733 = extract<63:56>(v19487)
  t734 = extract<55:48>(v19487)
  t735 = extract<47:40>(v19487)
  t736 = extract<39:32>(v19487)
  t737 = extract<31:24>(v19487)
  t738 = extract<23:16>(v19487)
  t739 = extract<15:8>(v19487)
  t740 = extract<63:56>(v19510)
  t741 = extract<55:48>(v19510)
  t742 = extract<47:40>(v19510)
  t743 = extract<39:32>(v19510)
  t744 = extract<31:24>(v19510)
  t745 = extract<23:16>(v19510)
  t746 = extract<15:8>(v19510)
  t747 = extract<63:56>(v19564)
  t748 = extract<55:48>(v19564)
  t749 = extract<47:40>(v19564)
  t750 = extract<39:32>(v19564)
  t751 = extract<31:24>(v19564)
  t752 = extract<23:16>(v19564)
  t753 = extract<15:8>(v19564)
  t754 = extract<63:56>(v19599)
  t755 = extract<55:48>(v19599)
  t756 = extract<47:40>(v19599)
  t757 = extract<39:32>(v19599)
  t758 = extract<31:24>(v19599)
  t759 = extract<23:16>(v19599)
  t760 = extract<15:8>(v19599)
  t761 = extract<63:56>(v19634)
  t762 = extract<55:48>(v19634)
  t763 = extract<47:40>(v19634)
  t764 = extract<39:32>(v19634)
  t765 = extract<31:24>(v19634)
  t766 = extract<23:16>(v19634)
  t767 = extract<15:8>(v19634)
  t768 = extract<63:56>(v19269)
  t769 = extract<55:48>(v19269)
  t770 = extract<47:40>(v19269)
  t771 = extract<39:32>(v19269)
  t772 = extract<31:24>(v19269)
  t773 = extract<23:16>(v19269)
  t774 = extract<15:8>(v19269)
  t775 = extract<63:56>(v19705)
  t776 = extract<55:48>(v19705)
  t777 = extract<47:40>(v19705)
  t778 = extract<39:32>(v19705)
  t779 = extract<31:24>(v19705)
  t780 = extract<23:16>(v19705)
  t781 = extract<15:8>(v19705)
  t782 = extract<63:56>(v20018)
  t783 = extract<55:48>(v20018)
  t784 = extract<47:40>(v20018)
  t785 = extract<39:32>(v20018)
  t786 = extract<31:24>(v20018)
  t787 = extract<23:16>(v20018)
  t788 = extract<15:8>(v20018)
  t789 = extract<63:56>(v20195)
  t790 = extract<55:48>(v20195)
  t791 = extract<47:40>(v20195)
  t792 = extract<39:32>(v20195)
  t793 = extract<31:24>(v20195)
  t794 = extract<23:16>(v20195)
  t795 = extract<15:8>(v20195)
  t796 = extract<63:56>(v20269)
  t797 = extract<55:48>(v20269)
  t798 = extract<47:40>(v20269)
  t799 = extract<39:32>(v20269)
  t800 = extract<31:24>(v20269)
  t801 = extract<23:16>(v20269)
  t802 = extract<15:8>(v20269)
  t803 = extract<63:56>(v20286)
  t804 = extract<55:48>(v20286)
  t805 = extract<47:40>(v20286)
  t806 = extract<39:32>(v20286)
  t807 = extract<31:24>(v20286)
  t808 = extract<23:16>(v20286)
  t809 = extract<15:8>(v20286)
  t810 = extract<63:56>(v20313)
  t811 = extract<55:48>(v20313)
  t812 = extract<47:40>(v20313)
  t813 = extract<39:32>(v20313)
  t814 = extract<31:24>(v20313)
  t815 = extract<23:16>(v20313)
  t816 = extract<15:8>(v20313)
  t817 = extract<63:56>(v20376)
  t818 = extract<55:48>(v20376)
  t819 = extract<47:40>(v20376)
  t820 = extract<39:32>(v20376)
  t821 = extract<31:24>(v20376)
  t822 = extract<23:16>(v20376)
  t823 = extract<15:8>(v20376)
  t824 = extract<63:56>(v20735)
  t825 = extract<55:48>(v20735)
  t826 = extract<47:40>(v20735)
  t827 = extract<39:32>(v20735)
  t828 = extract<31:24>(v20735)
  t829 = extract<23:16>(v20735)
  t830 = extract<15:8>(v20735)
  t831 = extract<63:56>((v19395 - v20796))
  t832 = extract<55:48>((v19395 - v20796))
  t833 = extract<47:40>((v19395 - v20796))
  t834 = extract<39:32>((v19395 - v20796))
  t835 = extract<31:24>((v19395 - v20796))
  t836 = extract<23:16>((v19395 - v20796))
  t837 = extract<15:8>((v19395 - v20796))
  t838 = extract<63:56>(v20839)
  t839 = extract<55:48>(v20839)
  t840 = extract<47:40>(v20839)
  t841 = extract<39:32>(v20839)
  t842 = extract<31:24>(v20839)
  t843 = extract<23:16>(v20839)
  t844 = extract<15:8>(v20839)
  t845 = extract<63:56>(v20874)
  t846 = extract<55:48>(v20874)
  t847 = extract<47:40>(v20874)
  t848 = extract<39:32>(v20874)
  t849 = extract<31:24>(v20874)
  t850 = extract<23:16>(v20874)
  t851 = extract<15:8>(v20874)
  t852 = extract<63:56>((v20269 + v20897))
  t853 = extract<55:48>((v20269 + v20897))
  t854 = extract<47:40>((v20269 + v20897))
  t855 = extract<39:32>((v20269 + v20897))
  t856 = extract<31:24>((v20269 + v20897))
  t857 = extract<23:16>((v20269 + v20897))
  t858 = extract<15:8>((v20269 + v20897))
  t859 = extract<63:56>((v20286 + v20897))
  t860 = extract<55:48>((v20286 + v20897))
  t861 = extract<47:40>((v20286 + v20897))
  t862 = extract<39:32>((v20286 + v20897))
  t863 = extract<31:24>((v20286 + v20897))
  t864 = extract<23:16>((v20286 + v20897))
  t865 = extract<15:8>((v20286 + v20897))
  t866 = extract<63:56>(v20943)
  t867 = extract<55:48>(v20943)
  t868 = extract<47:40>(v20943)
  t869 = extract<39:32>(v20943)
  t870 = extract<31:24>(v20943)
  t871 = extract<23:16>(v20943)
  t872 = extract<15:8>(v20943)
  t873 = extract<63:56>(v20974)
  t874 = extract<55:48>(v20974)
  t875 = extract<47:40>(v20974)
  t876 = extract<39:32>(v20974)
  t877 = extract<31:24>(v20974)
  t878 = extract<23:16>(v20974)
  t879 = extract<15:8>(v20974)
  t880 = extract<63:56>(v20966)
  t881 = extract<55:48>(v20966)
  t882 = extract<47:40>(v20966)
  t883 = extract<39:32>(v20966)
  t884 = extract<31:24>(v20966)
  t885 = extract<23:16>(v20966)
  t886 = extract<15:8>(v20966)
  t887 = (~(v17640) & (0x1 & ~(v16476)))
  t888 = zext<?>(v21089)
  t889 = (v21090 & 0x1)
  t890 = (v21093 | v18696)
  t891 = extract<63:56>(v21113)
  t892 = extract<55:48>(v21113)
  t893 = extract<47:40>(v21113)
  t894 = extract<39:32>(v21113)
  t895 = extract<31:24>(v21113)
  t896 = extract<23:16>(v21113)
  t897 = extract<15:8>(v21113)
  t898 = extract<63:56>(v21210)
  t899 = extract<55:48>(v21210)
  t900 = extract<47:40>(v21210)
  t901 = extract<39:32>(v21210)
  t902 = extract<31:24>(v21210)
  t903 = extract<23:16>(v21210)
  t904 = extract<15:8>(v21210)
  t905 = extract<63:56>(v21247)
  t906 = extract<55:48>(v21247)
  t907 = extract<47:40>(v21247)
  t908 = extract<39:32>(v21247)
  t909 = extract<31:24>(v21247)
  t910 = extract<23:16>(v21247)
  t911 = extract<15:8>(v21247)
  t912 = extract<63:56>(v21274)
  t913 = extract<55:48>(v21274)
  t914 = extract<47:40>(v21274)
  t915 = extract<39:32>(v21274)
  t916 = extract<31:24>(v21274)
  t917 = extract<23:16>(v21274)
  t918 = extract<15:8>(v21274)
  t919 = extract<63:56>(v21353)
  t920 = extract<55:48>(v21353)
  t921 = extract<47:40>(v21353)
  t922 = extract<39:32>(v21353)
  t923 = extract<31:24>(v21353)
  t924 = extract<23:16>(v21353)
  t925 = extract<15:8>(v21353)
  t926 = extract<63:56>(v21399)
  t927 = extract<55:48>(v21399)
  t928 = extract<47:40>(v21399)
  t929 = extract<39:32>(v21399)
  t930 = extract<31:24>(v21399)
  t931 = extract<23:16>(v21399)
  t932 = extract<15:8>(v21399)
  t933 = extract<63:56>(v21472)
  t934 = extract<55:48>(v21472)
  t935 = extract<47:40>(v21472)
  t936 = extract<39:32>(v21472)
  t937 = extract<31:24>(v21472)
  t938 = extract<23:16>(v21472)
  t939 = extract<15:8>(v21472)
  t940 = extract<63:56>(v21511)
  t941 = extract<55:48>(v21511)
  t942 = extract<47:40>(v21511)
  t943 = extract<39:32>(v21511)
  t944 = extract<31:24>(v21511)
  t945 = extract<23:16>(v21511)
  t946 = extract<15:8>(v21511)
  t947 = extract<63:56>(v21570)
  t948 = extract<55:48>(v21570)
  t949 = extract<47:40>(v21570)
  t950 = extract<39:32>(v21570)
  t951 = extract<31:24>(v21570)
  t952 = extract<23:16>(v21570)
  t953 = extract<15:8>(v21570)
  t954 = extract<63:56>(v21629)
  t955 = extract<55:48>(v21629)
  t956 = extract<47:40>(v21629)
  t957 = extract<39:32>(v21629)
  t958 = extract<31:24>(v21629)
  t959 = extract<23:16>(v21629)
  t960 = extract<15:8>(v21629)
  t961 = extract<63:56>(v21668)
  t962 = extract<55:48>(v21668)
  t963 = extract<47:40>(v21668)
  t964 = extract<39:32>(v21668)
  t965 = extract<31:24>(v21668)
  t966 = extract<23:16>(v21668)
  t967 = extract<15:8>(v21668)
  t968 = extract<63:56>(v21687)
  t969 = extract<55:48>(v21687)
  t970 = extract<47:40>(v21687)
  t971 = extract<39:32>(v21687)
  t972 = extract<31:24>(v21687)
  t973 = extract<23:16>(v21687)
  t974 = extract<15:8>(v21687)
  t975 = extract<63:56>(v21772)
  t976 = extract<55:48>(v21772)
  t977 = extract<47:40>(v21772)
  t978 = extract<39:32>(v21772)
  t979 = extract<31:24>(v21772)
  t980 = extract<23:16>(v21772)
  t981 = extract<15:8>(v21772)
  t982 = extract<63:56>(v21930)
  t983 = extract<55:48>(v21930)
  t984 = extract<47:40>(v21930)
  t985 = extract<39:32>(v21930)
  t986 = extract<31:24>(v21930)
  t987 = extract<23:16>(v21930)
  t988 = extract<15:8>(v21930)
  t989 = extract<63:56>(v21962)
  t990 = extract<55:48>(v21962)
  t991 = extract<47:40>(v21962)
  t992 = extract<39:32>(v21962)
  t993 = extract<31:24>(v21962)
  t994 = extract<23:16>(v21962)
  t995 = extract<15:8>(v21962)
  t996 = extract<63:56>(v22050)
  t997 = extract<55:48>(v22050)
  t998 = extract<47:40>(v22050)
  t999 = extract<39:32>(v22050)
  t1000 = extract<31:24>(v22050)
  t1001 = extract<23:16>(v22050)
  t1002 = extract<15:8>(v22050)
  t1003 = extract<63:56>(v21920)
  t1004 = extract<55:48>(v21920)
  t1005 = extract<47:40>(v21920)
  t1006 = extract<39:32>(v21920)
  t1007 = extract<31:24>(v21920)
  t1008 = extract<23:16>(v21920)
  t1009 = extract<15:8>(v21920)
  t1010 = extract<63:56>(v21922)
  t1011 = extract<55:48>(v21922)
  t1012 = extract<47:40>(v21922)
  t1013 = extract<39:32>(v21922)
  t1014 = extract<31:24>(v21922)
  t1015 = extract<23:16>(v21922)
  t1016 = extract<15:8>(v21922)
  t1017 = extract<63:56>(v22103)
  t1018 = extract<55:48>(v22103)
  t1019 = extract<47:40>(v22103)
  t1020 = extract<39:32>(v22103)
  t1021 = extract<31:24>(v22103)
  t1022 = extract<23:16>(v22103)
  t1023 = extract<15:8>(v22103)
  t1024 = extract<63:56>(v21960)
  t1025 = extract<55:48>(v21960)
  t1026 = extract<47:40>(v21960)
  t1027 = extract<39:32>(v21960)
  t1028 = extract<31:24>(v21960)
  t1029 = extract<23:16>(v21960)
  t1030 = extract<15:8>(v21960)
  t1031 = extract<63:56>(v22020)
  t1032 = extract<55:48>(v22020)
  t1033 = extract<47:40>(v22020)
  t1034 = extract<39:32>(v22020)
  t1035 = extract<31:24>(v22020)
  t1036 = extract<23:16>(v22020)
  t1037 = extract<15:8>(v22020)
  t1038 = extract<63:56>(v21944)
  t1039 = extract<55:48>(v21944)
  t1040 = extract<47:40>(v21944)
  t1041 = extract<39:32>(v21944)
  t1042 = extract<31:24>(v21944)
  t1043 = extract<23:16>(v21944)
  t1044 = extract<15:8>(v21944)
  t1045 = extract<63:56>(v21946)
  t1046 = extract<55:48>(v21946)
  t1047 = extract<47:40>(v21946)
  t1048 = extract<39:32>(v21946)
  t1049 = extract<31:24>(v21946)
  t1050 = extract<23:16>(v21946)
  t1051 = extract<15:8>(v21946)
  t1052 = extract<63:56>(v21948)
  t1053 = extract<55:48>(v21948)
  t1054 = extract<47:40>(v21948)
  t1055 = extract<39:32>(v21948)
  t1056 = extract<31:24>(v21948)
  t1057 = extract<23:16>(v21948)
  t1058 = extract<15:8>(v21948)
  t1059 = extract<63:56>(v21952)
  t1060 = extract<55:48>(v21952)
  t1061 = extract<47:40>(v21952)
  t1062 = extract<39:32>(v21952)
  t1063 = extract<31:24>(v21952)
  t1064 = extract<23:16>(v21952)
  t1065 = extract<15:8>(v21952)
  t1066 = extract<63:56>(v21954)
  t1067 = extract<55:48>(v21954)
  t1068 = extract<47:40>(v21954)
  t1069 = extract<39:32>(v21954)
  t1070 = extract<31:24>(v21954)
  t1071 = extract<23:16>(v21954)
  t1072 = extract<15:8>(v21954)
  t1073 = extract<63:56>(v22451)
  t1074 = extract<55:48>(v22451)
  t1075 = extract<47:40>(v22451)
  t1076 = extract<39:32>(v22451)
  t1077 = extract<31:24>(v22451)
  t1078 = extract<23:16>(v22451)
  t1079 = extract<15:8>(v22451)
  t1080 = extract<63:56>(v22100)
  t1081 = extract<55:48>(v22100)
  t1082 = extract<47:40>(v22100)
  t1083 = extract<39:32>(v22100)
  t1084 = extract<31:24>(v22100)
  t1085 = extract<23:16>(v22100)
  t1086 = extract<15:8>(v22100)
  t1087 = extract<63:56>(v23077)
  t1088 = extract<55:48>(v23077)
  t1089 = extract<47:40>(v23077)
  t1090 = extract<39:32>(v23077)
  t1091 = extract<31:24>(v23077)
  t1092 = extract<23:16>(v23077)
  t1093 = extract<15:8>(v23077)
  t1094 = extract<63:56>(v23090)
  t1095 = extract<55:48>(v23090)
  t1096 = extract<47:40>(v23090)
  t1097 = extract<39:32>(v23090)
  t1098 = extract<31:24>(v23090)
  t1099 = extract<23:16>(v23090)
  t1100 = extract<15:8>(v23090)
  t1101 = extract<63:56>(v23103)
  t1102 = extract<55:48>(v23103)
  t1103 = extract<47:40>(v23103)
  t1104 = extract<39:32>(v23103)
  t1105 = extract<31:24>(v23103)
  t1106 = extract<23:16>(v23103)
  t1107 = extract<15:8>(v23103)
  t1108 = extract<63:56>(v23116)
  t1109 = extract<55:48>(v23116)
  t1110 = extract<47:40>(v23116)
  t1111 = extract<39:32>(v23116)
  t1112 = extract<31:24>(v23116)
  t1113 = extract<23:16>(v23116)
  t1114 = extract<15:8>(v23116)
  t1115 = extract<63:56>(v23142)
  t1116 = extract<55:48>(v23142)
  t1117 = extract<47:40>(v23142)
  t1118 = extract<39:32>(v23142)
  t1119 = extract<31:24>(v23142)
  t1120 = extract<23:16>(v23142)
  t1121 = extract<15:8>(v23142)
  t1122 = extract<63:56>(v23168)
  t1123 = extract<55:48>(v23168)
  t1124 = extract<47:40>(v23168)
  t1125 = extract<39:32>(v23168)
  t1126 = extract<31:24>(v23168)
  t1127 = extract<23:16>(v23168)
  t1128 = extract<15:8>(v23168)
  t1129 = extract<63:56>(v23181)
  t1130 = extract<55:48>(v23181)
  t1131 = extract<47:40>(v23181)
  t1132 = extract<39:32>(v23181)
  t1133 = extract<31:24>(v23181)
  t1134 = extract<23:16>(v23181)
  t1135 = extract<15:8>(v23181)
  t1136 = extract<63:56>(v23194)
  t1137 = extract<55:48>(v23194)
  t1138 = extract<47:40>(v23194)
  t1139 = extract<39:32>(v23194)
  t1140 = extract<31:24>(v23194)
  t1141 = extract<23:16>(v23194)
  t1142 = extract<15:8>(v23194)
  t1143 = extract<63:56>(v23207)
  t1144 = extract<55:48>(v23207)
  t1145 = extract<47:40>(v23207)
  t1146 = extract<39:32>(v23207)
  t1147 = extract<31:24>(v23207)
  t1148 = extract<23:16>(v23207)
  t1149 = extract<15:8>(v23207)
  t1150 = extract<63:56>(v23220)
  t1151 = extract<55:48>(v23220)
  t1152 = extract<47:40>(v23220)
  t1153 = extract<39:32>(v23220)
  t1154 = extract<31:24>(v23220)
  t1155 = extract<23:16>(v23220)
  t1156 = extract<15:8>(v23220)
  t1157 = extract<63:56>(v23233)
  t1158 = extract<55:48>(v23233)
  t1159 = extract<47:40>(v23233)
  t1160 = extract<39:32>(v23233)
  t1161 = extract<31:24>(v23233)
  t1162 = extract<23:16>(v23233)
  t1163 = extract<15:8>(v23233)
  t1164 = extract<63:56>(v23246)
  t1165 = extract<55:48>(v23246)
  t1166 = extract<47:40>(v23246)
  t1167 = extract<39:32>(v23246)
  t1168 = extract<31:24>(v23246)
  t1169 = extract<23:16>(v23246)
  t1170 = extract<15:8>(v23246)
  t1171 = extract<63:56>(v23440)
  t1172 = extract<55:48>(v23440)
  t1173 = extract<47:40>(v23440)
  t1174 = extract<39:32>(v23440)
  t1175 = extract<31:24>(v23440)
  t1176 = extract<23:16>(v23440)
  t1177 = extract<15:8>(v23440)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141bae130: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424c641c: mov rbp, rsp
    rbp = v2770;

    // 0x1424c6426: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1424c642e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1424c646b: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1424c6485: mov rcx, r11
    rcx = v2875;

    // 0x1424c6498: imul rdx, rdi
    rdx = v2895;

    // 0x1424c64cd: mov rdi, rcx
    rdi = v2953;

    // 0x1424c64d0: mov r14, rcx
    r14 = v2953;

    // 0x1424c64d3: xor rdi, rdx
    rdi = v2955;

    // 0x1424c64da: mov rcx, rdi
    rcx = v2968;

    // 0x1424c64e1: mov r15, rdi
    r15 = v2968;

    // 0x1424c64f5: mov r9, r14
    r9 = v2959;

    // 0x1424c64f8: xor r9, r8
    r9 = v2997;

    // 0x1424c64ff: mov rcx, r9
    rcx = v3008;

    // 0x1424c6506: mov r10, r9
    r10 = v3008;

    // 0x1424c6538: mov rdi, r14
    rdi = v2959;

    // 0x1424c653b: xor rdi, rdx
    rdi = v3075;

    // 0x1424c6542: mov rcx, rdi
    rcx = v3086;

    // 0x1424c6549: mov r9, rdi
    r9 = v3086;

    // 0x1424c656e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1424c657d: xor rbx, rdx
    rbx = t1;

    // 0x1424c6591: imul rdx, rbx
    rdx = t2;

    // 0x1424c6595: add rdx, qword ptr [r12 + 0x50]
    rdx = t3;

    // 0x1424c65b9: mov r13, qword ptr [rbp - 0x20]
    r13 = v2792;

    // 0x1424c65cf: or rcx, r8
    rcx = v3068;

    // 0x1424c65df: mov r9, r14
    r9 = v2959;

    // 0x1424c65e2: xor r9, r8
    r9 = v3267;

    // 0x1424c65e9: mov rcx, r9
    rcx = v3278;

    // 0x1424c65f0: mov r10, r9
    r10 = v3278;

    // 0x1424c6601: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1424c660c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1424c6624: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1424c6633: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1424c6651: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1424c666f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1424c6688: mov r12, qword ptr [rbp - 0x170]
    r12 = v2849;

    // 0x1424c66c4: imul rcx, rsi
    rcx = v3504;

    // 0x1424c66d1: imul rdi, qword ptr [rbp - 0x10]
    rdi = v3518;

    // 0x1424c66e3: mov r15, qword ptr [rbp - 0x30]
    r15 = v2794;

    // 0x1424c6704: mov r8, r14
    r8 = v2959;

    // 0x1424c6707: xor r8, rax
    r8 = v3583;

    // 0x1424c670e: mov rcx, r8
    rcx = v3594;

    // 0x1424c6715: mov r9, r8
    r9 = v3594;

    // 0x1424c6722: mov r11, r9
    r11 = v3623;

    // 0x1424c672f: mov r10, r14
    r10 = v2959;

    // 0x1424c6732: xor r10, r9
    r10 = v3632;

    // 0x1424c6739: mov rcx, r10
    rcx = v3643;

    // 0x1424c6740: mov r8, r10
    r8 = v3643;

    // 0x1424c6758: mov rbx, r11
    rbx = v3672;

    // 0x1424c6765: mov r11, r14
    r11 = v2959;

    // 0x1424c676f: mov r9, r14
    r9 = v2959;

    // 0x1424c6772: xor r9, rax
    r9 = v3696;

    // 0x1424c6779: mov rcx, r9
    rcx = v3720;

    // 0x1424c6780: mov r10, r9
    r10 = v3720;

    // 0x1424c67a1: mov r14, rbx
    r14 = v3694;

    // 0x1424c67c5: or r8, rcx
    r8 = v3751;

    // 0x1424c67d5: mov r9, r11
    r9 = v3698;

    // 0x1424c67d8: xor r9, r8
    r9 = v3835;

    // 0x1424c67df: mov rcx, r9
    rcx = v3846;

    // 0x1424c67e6: mov r10, r9
    r10 = v3846;

    // 0x1424c6826: mov rdx, rcx
    rdx = v3922;

    // 0x1424c6839: imul rdi, rdx
    rdi = v3575;

    // 0x1424c683d: mov r14, rdx
    r14 = v3929;

    // 0x1424c6850: mov rax, r15
    rax = v3556;

    // 0x1424c6853: mov r13, qword ptr [rbp - 0x40]
    r13 = v3233;

    // 0x1424c6857: mov rdi, r13
    rdi = v3974;

    // 0x1424c686a: mov r15, qword ptr [rbp - 0x10]
    r15 = v2836;

    // 0x1424c686e: imul rcx, r15
    rcx = v3955;

    // 0x1424c6880: mov r8, rcx
    r8 = v4002;

    // 0x1424c6883: mov rbx, rcx
    rbx = v4002;

    // 0x1424c6886: xor r8, rdi
    r8 = v4004;

    // 0x1424c688d: mov rcx, r8
    rcx = v4017;

    // 0x1424c6894: mov r9, r8
    r9 = v4017;

    // 0x1424c68ab: mov r11, rbx
    r11 = v4008;

    // 0x1424c68ae: xor r11, r10
    r11 = v4053;

    // 0x1424c68b5: mov rcx, r11
    rcx = v4064;

    // 0x1424c68bc: mov r8, r11
    r8 = v4064;

    // 0x1424c68f1: mov r10, rbx
    r10 = v4008;

    // 0x1424c68f4: xor r10, r9
    r10 = v4134;

    // 0x1424c68fb: mov rcx, r10
    rcx = v4145;

    // 0x1424c6902: mov r11, r10
    r11 = v4145;

    // 0x1424c6934: mov r11, rbx
    r11 = v4008;

    // 0x1424c6937: mov r12, rbx
    r12 = v4008;

    // 0x1424c6941: xor r11, r10
    r11 = v4211;

    // 0x1424c6948: mov rcx, r11
    rcx = v4235;

    // 0x1424c694f: mov rbx, r11
    rbx = v4235;

    // 0x1424c6977: or r8, r9
    r8 = v4299;

    // 0x1424c6987: imul rdi, rsi
    rdi = v3988;

    // 0x1424c69ac: mov rdi, r13
    rdi = v3974;

    // 0x1424c69bf: imul rcx, r15
    rcx = v4355;

    // 0x1424c69ce: mov rdi, r12
    rdi = v4215;

    // 0x1424c69d5: or rdi, rcx
    rdi = v4398;

    // 0x1424c69e2: mov r10, rdi
    r10 = v4420;

    // 0x1424c69e5: xor r10, r9
    r10 = v4427;

    // 0x1424c69ec: mov rcx, r10
    rcx = v4438;

    // 0x1424c69f3: mov r8, r10
    r8 = v4438;

    // 0x1424c6a0a: mov r11, rdi
    r11 = v4420;

    // 0x1424c6a0d: xor r11, r10
    r11 = v4474;

    // 0x1424c6a14: mov rcx, r11
    rcx = v4485;

    // 0x1424c6a1b: mov rbx, r11
    rbx = v4485;

    // 0x1424c6a51: mov r10, rdi
    r10 = v4420;

    // 0x1424c6a54: xor r10, r9
    r10 = v4555;

    // 0x1424c6a5b: mov rcx, r10
    rcx = v4566;

    // 0x1424c6a62: mov r11, r10
    r11 = v4566;

    // 0x1424c6a94: xor rdi, r10
    rdi = v4632;

    // 0x1424c6a9b: mov rcx, rdi
    rcx = v4641;

    // 0x1424c6aa2: mov r11, rdi
    r11 = v4641;

    // 0x1424c6ac9: or rdi, r9
    rdi = v4705;

    // 0x1424c6ae3: imul rsi, r12
    rsi = v4384;

    // 0x1424c6afb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2794;

    // 0x1424c6b02: mov rdx, r13
    rdx = v3974;

    // 0x1424c6b15: imul r14, qword ptr [rbp - 0x50]
    r14 = v4792;

    // 0x1424c6b4a: imul rsi, r12
    rsi = v4831;

    // 0x1424c6b51: imul rax, r15
    rax = v4761;

    // 0x1424c6b87: mov rdx, rdi
    rdx = v4910;

    // 0x1424c6b98: mov rcx, rdi
    rcx = v4910;

    // 0x1424c6bad: or r8, rax
    r8 = v4936;

    // 0x1424c6bbd: mov rdx, rdi
    rdx = v4910;

    // 0x1424c6bce: mov rdi, r9
    rdi = v4912;

    // 0x1424c6bd8: mov rsi, rcx
    rsi = v4945;

    // 0x1424c6bf7: mov rcx, rdx
    rcx = v5002;

    // 0x1424c6bfa: mov rbx, rdx
    rbx = v5002;

    // 0x1424c6c2e: sub rax, r11
    rax = v5177;

    // 0x1424c6c5c: mov r12, r11
    r12 = v4875;

    // 0x1424c6c89: mov rsi, r12
    rsi = v5275;

    // 0x1424c6c8c: xor rsi, rdx
    rsi = v5337;

    // 0x1424c6c93: mov rcx, rsi
    rcx = v5348;

    // 0x1424c6c9a: mov r13, rsi
    r13 = v5348;

    // 0x1424c6cbb: mov rsi, r12
    rsi = v5275;

    // 0x1424c6cbe: mov rdx, r12
    rdx = v5275;

    // 0x1424c6cc1: xor rsi, rdi
    rsi = v5402;

    // 0x1424c6cc8: mov rcx, rsi
    rcx = v5415;

    // 0x1424c6ccf: mov rax, rsi
    rax = v5415;

    // 0x1424c6cf1: xor r12, rdi
    r12 = v5462;

    // 0x1424c6cf8: mov rcx, r12
    rcx = v5482;

    // 0x1424c6cff: mov rsi, r12
    rsi = v5482;

    // 0x1424c6d3a: xor rdx, rdi
    rdx = v5554;

    // 0x1424c6d41: mov rcx, rdx
    rcx = v5563;

    // 0x1424c6d48: mov r12, rdx
    r12 = v5563;

    // 0x1424c6dc2: mov rdx, rcx
    rdx = v5750;

    // 0x1424c6dc5: mov r9, rcx
    r9 = v5750;

    // 0x1424c6dc8: xor rdx, rax
    rdx = v5752;

    // 0x1424c6dcf: mov rcx, rdx
    rcx = v5765;

    // 0x1424c6dd6: mov rsi, rdx
    rsi = v5765;

    // 0x1424c6de3: mov r11, rsi
    r11 = v5794;

    // 0x1424c6df0: mov rsi, r9
    rsi = v5756;

    // 0x1424c6df3: mov r10, r9
    r10 = v5756;

    // 0x1424c6df6: xor rsi, rdx
    rsi = v5803;

    // 0x1424c6dfd: mov rcx, rsi
    rcx = v5816;

    // 0x1424c6e04: mov r9, rsi
    r9 = v5816;

    // 0x1424c6e3b: mov rsi, r10
    rsi = v5807;

    // 0x1424c6e45: xor rsi, rdx
    rsi = v5892;

    // 0x1424c6e4c: mov rcx, rsi
    rcx = v5914;

    // 0x1424c6e53: mov r9, rsi
    r9 = v5914;

    // 0x1424c6e8d: mov r9, r10
    r9 = v5807;

    // 0x1424c6e90: xor r9, rsi
    r9 = v5997;

    // 0x1424c6e97: mov rcx, r9
    rcx = v6008;

    // 0x1424c6e9e: mov r10, r9
    r10 = v6008;

    // 0x1424c6ee9: mov rax, rsi
    rax = v6092;

    // 0x1424c6ef3: or rax, rcx
    rax = v6134;

    // 0x1424c6ef6: imul r15, rax
    r15 = v4986;

    // 0x1424c6f0b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3233;

    // 0x1424c6f1f: imul rsi, rax
    rsi = v6181;

    // 0x1424c6f36: mov rdi, rax
    rdi = v6211;

    // 0x1424c6f3e: mov rax, qword ptr [rbp - 0xa8]
    rax = v3905;

    // 0x1424c6f55: mov r11, rax
    r11 = v6223;

    // 0x1424c6f58: mov r8, rax
    r8 = v6223;

    // 0x1424c6f6c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2836;

    // 0x1424c6f70: imul r15, rcx
    r15 = v6152;

    // 0x1424c6f84: mov r14, qword ptr [rbp - 0xc0]
    r14 = v5002;

    // 0x1424c6f9a: mov r12, r8
    r12 = v6254;

    // 0x1424c6fd8: mov r10, r14
    r10 = v6309;

    // 0x1424c6fee: mov r9, r12
    r9 = v6324;

    // 0x1424c7041: or r8, rbx
    r8 = v6643;

    // 0x1424c7044: mov rsi, r14
    rsi = v6309;

    // 0x1424c70a8: or rax, r9
    rax = v6825;

    // 0x1424c70b3: mov r8, rsi
    r8 = v6841;

    // 0x1424c70b6: sub r8, rax
    r8 = v6843;

    // 0x1424c70be: add r8, rax
    r8 = v6832;

    // 0x1424c70c1: mov rax, r14
    rax = v6309;

    // 0x1424c70d5: sub rax, r14
    rax = v6886;

    // 0x1424c70fa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4916;

    // 0x1424c711d: mov r9, qword ptr [rbp - 0x58]
    r9 = v4945;

    // 0x1424c7144: mov r14, rdx
    r14 = v6920;

    // 0x1424c715c: mov rdi, rsi
    rdi = v6841;

    // 0x1424c715f: xor rdi, rdx
    rdi = v7072;

    // 0x1424c7166: mov rcx, rdi
    rcx = v7083;

    // 0x1424c716d: mov rax, rdi
    rax = v7083;

    // 0x1424c7184: mov rbx, rsi
    rbx = v6841;

    // 0x1424c7187: xor rbx, r11
    rbx = v7119;

    // 0x1424c718e: mov rcx, rbx
    rcx = v7130;

    // 0x1424c7195: mov rdi, rbx
    rdi = v7130;

    // 0x1424c71b7: mov r11, rsi
    r11 = v6841;

    // 0x1424c71ba: xor r11, rdx
    r11 = v7181;

    // 0x1424c71c1: mov rcx, r11
    rcx = v7192;

    // 0x1424c71c8: mov rbx, r11
    rbx = v7192;

    // 0x1424c71f6: or rdx, rcx
    rdx = v7223;

    // 0x1424c7203: mov r11, rsi
    r11 = v6841;

    // 0x1424c7206: xor r11, rdi
    r11 = v7264;

    // 0x1424c720d: mov rcx, r11
    rcx = v7275;

    // 0x1424c7214: mov rbx, r11
    rbx = v7275;

    // 0x1424c721b: shr rbx, cl
    rbx = v7290;

    // 0x1424c724c: or rax, rdx
    rax = v7257;

    // 0x1424c7263: mov r11, rsi
    r11 = v6841;

    // 0x1424c7266: sub r11, qword ptr [rbp - 0x78]
    r11 = v7412;

    // 0x1424c726f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5201;

    // 0x1424c728b: or r11, rcx
    r11 = v7475;

    // 0x1424c72a7: mov r14, r11
    r14 = v7489;

    // 0x1424c72aa: xor r14, rdi
    r14 = v7521;

    // 0x1424c72b1: mov rcx, r14
    rcx = v7532;

    // 0x1424c72b8: mov r12, r14
    r12 = v7532;

    // 0x1424c72d8: mov r14, r11
    r14 = v7489;

    // 0x1424c72db: xor r14, rax
    r14 = v7586;

    // 0x1424c72e2: mov rcx, r14
    rcx = v7597;

    // 0x1424c72e9: mov rdi, r14
    rdi = v7597;

    // 0x1424c7307: mov r15, r11
    r15 = v7489;

    // 0x1424c730a: xor r15, r14
    r15 = v7644;

    // 0x1424c7311: mov rcx, r15
    rcx = v7655;

    // 0x1424c7318: mov rax, r15
    rax = v7655;

    // 0x1424c7343: xor r11, rdi
    r11 = v7711;

    // 0x1424c734a: mov rcx, r11
    rcx = v7720;

    // 0x1424c7351: mov r14, r11
    r14 = v7720;

    // 0x1424c73e2: mov rsi, rcx
    rsi = v7947;

    // 0x1424c73e5: mov r14, rcx
    r14 = v7947;

    // 0x1424c73e8: xor rsi, rax
    rsi = v7949;

    // 0x1424c73ef: mov rcx, rsi
    rcx = v7962;

    // 0x1424c73f6: mov rdx, rsi
    rdx = v7962;

    // 0x1424c740d: mov rdi, r14
    rdi = v7953;

    // 0x1424c7410: xor rdi, rsi
    rdi = v7998;

    // 0x1424c7417: mov rcx, rdi
    rcx = v8009;

    // 0x1424c741e: mov r11, rdi
    r11 = v8009;

    // 0x1424c745c: mov rsi, r14
    rsi = v7953;

    // 0x1424c745f: xor rsi, rdx
    rsi = v8085;

    // 0x1424c7466: mov rcx, rsi
    rcx = v8107;

    // 0x1424c746d: mov rdi, rsi
    rdi = v8107;

    // 0x1424c7481: mov r15, r11
    r15 = v8049;

    // 0x1424c74ab: mov rdi, r14
    rdi = v7953;

    // 0x1424c74ae: xor rdi, rsi
    rdi = v8196;

    // 0x1424c74b5: mov rcx, rdi
    rcx = v8207;

    // 0x1424c74bc: mov r11, rdi
    r11 = v8207;

    // 0x1424c74c6: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4891;

    // 0x1424c74cd: mov r9, qword ptr [rbp - 0x128]
    r9 = v6292;

    // 0x1424c7517: mov rax, rsi
    rax = v8302;

    // 0x1424c7521: or rax, rcx
    rax = v8344;

    // 0x1424c7524: imul rax, qword ptr [rbp - 0xe8]
    rax = v6888;

    // 0x1424c7533: mov r9, qword ptr [rbp - 0x28]
    r9 = v7053;

    // 0x1424c753b: add r9, qword ptr [rbp - 0xe0]
    r9 = v7025;

    // 0x1424c7542: mov r14, r9
    r14 = v8379;

    // 0x1424c7545: imul rax, qword ptr [rbp - 0x10]
    rax = v8362;

    // 0x1424c7559: mov rax, qword ptr [rbp - 0x60]
    rax = v4398;

    // 0x1424c7573: mov rdx, rdi
    rdx = v8428;

    // 0x1424c7576: xor rdx, rax
    rdx = v8430;

    // 0x1424c757d: mov rcx, rdx
    rcx = v8441;

    // 0x1424c7584: mov r9, rdx
    r9 = v8441;

    // 0x1424c758b: shr r9, cl
    r9 = v8456;

    // 0x1424c7598: mov r8, rdi
    r8 = v8428;

    // 0x1424c759b: xor r8, rsi
    r8 = v8470;

    // 0x1424c75a2: mov rcx, r8
    rcx = v8481;

    // 0x1424c75a9: mov r11, r8
    r11 = v8481;

    // 0x1424c75c5: mov rdx, r14
    rdx = v8387;

    // 0x1424c75f0: mov rsi, rdi
    rsi = v8428;

    // 0x1424c75f3: xor rsi, rax
    rsi = v8596;

    // 0x1424c75fa: mov rcx, rsi
    rcx = v8607;

    // 0x1424c7601: mov r11, rsi
    r11 = v8607;

    // 0x1424c7633: xor rdi, rax
    rdi = v8673;

    // 0x1424c763a: mov rcx, rdi
    rcx = v8682;

    // 0x1424c7641: mov rsi, rdi
    rsi = v8682;

    // 0x1424c7677: mov rsi, rax
    rsi = v8757;

    // 0x1424c7696: mov rax, qword ptr [rbp - 0xb0]
    rax = v4008;

    // 0x1424c76a1: or rdi, rcx
    rdi = v8786;

    // 0x1424c76b3: or rdi, r12
    rdi = v8822;

    // 0x1424c76b6: mov rax, qword ptr [rbp - 0x48]
    rax = v7920;

    // 0x1424c76c5: or rdi, rax
    rdi = v8856;

    // 0x1424c76d2: mov rax, rdi
    rax = v8874;

    // 0x1424c76d5: xor rax, r11
    rax = v8881;

    // 0x1424c76dc: mov rcx, rax
    rcx = v8892;

    // 0x1424c76e3: mov r9, rax
    r9 = v8892;

    // 0x1424c76fa: mov r12, rdi
    r12 = v8874;

    // 0x1424c76fd: xor r12, rsi
    r12 = v8928;

    // 0x1424c7704: mov rcx, r12
    rcx = v8939;

    // 0x1424c770b: mov rax, r12
    rax = v8939;

    // 0x1424c7741: mov r9, rdi
    r9 = v8874;

    // 0x1424c7744: xor r9, rsi
    r9 = v9009;

    // 0x1424c774b: mov rcx, r9
    rcx = v9020;

    // 0x1424c7752: mov r12, r9
    r12 = v9020;

    // 0x1424c7784: xor rdi, rsi
    rdi = v9086;

    // 0x1424c778b: mov rcx, rdi
    rcx = v9095;

    // 0x1424c7792: mov r12, rdi
    r12 = v9095;

    // 0x1424c77b8: or r15, r14
    r15 = v8746;

    // 0x1424c77c5: or r9, r11
    r9 = v9084;

    // 0x1424c77cb: or r9, r15
    r9 = v9189;

    // 0x1424c77d9: imul rdi, r9
    rdi = v9214;

    // 0x1424c77ea: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2794;

    // 0x1424c77f5: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3233;

    // 0x1424c77f9: mov rax, rdx
    rax = v9250;

    // 0x1424c780c: mov r8, rsi
    r8 = v9264;

    // 0x1424c783e: or rdx, rcx
    rdx = v9316;

    // 0x1424c7841: mov rax, rsi
    rax = v9323;

    // 0x1424c7844: sub rax, rdx
    rax = v9332;

    // 0x1424c7847: imul rdi, qword ptr [rbp - 0x10]
    rdi = v9220;

    // 0x1424c784c: imul r8, qword ptr [rbp - 0x50]
    r8 = v9272;

    // 0x1424c7877: or rax, rdx
    rax = v9394;

    // 0x1424c7884: mov r10, rax
    r10 = v9410;

    // 0x1424c7887: xor r10, rsi
    r10 = v9417;

    // 0x1424c788e: mov rcx, r10
    rcx = v9428;

    // 0x1424c7895: mov rdx, r10
    rdx = v9428;

    // 0x1424c78b8: xor rax, rsi
    rax = v9472;

    // 0x1424c78bf: mov rcx, rax
    rcx = v9481;

    // 0x1424c78c6: mov r10, rax
    r10 = v9481;

    // 0x1424c78cd: shr r10, cl
    r10 = v9496;

    // 0x1424c78f1: mov r11, r8
    r11 = v9459;

    // 0x1424c78f4: xor r11, rsi
    r11 = v9537;

    // 0x1424c78fb: mov rcx, r11
    rcx = v9548;

    // 0x1424c7902: mov r10, r11
    r10 = v9548;

    // 0x1424c7909: shr r10, cl
    r10 = v9563;

    // 0x1424c792a: mov rsi, r8
    rsi = v9459;

    // 0x1424c792d: xor rsi, rax
    rsi = v9598;

    // 0x1424c7934: mov rcx, rsi
    rcx = v9609;

    // 0x1424c793b: mov rbx, rsi
    rbx = v9609;

    // 0x1424c7959: mov rdi, r8
    rdi = v9459;

    // 0x1424c795c: xor rdi, rsi
    rdi = v9656;

    // 0x1424c7963: mov rcx, rdi
    rcx = v9667;

    // 0x1424c796a: mov rax, rdi
    rax = v9667;

    // 0x1424c7995: xor r8, rsi
    r8 = v9723;

    // 0x1424c799c: mov rcx, r8
    rcx = v9732;

    // 0x1424c79a3: mov rdi, r8
    rdi = v9732;

    // 0x1424c79c4: mov rax, rdx
    rax = v9579;

    // 0x1424c79cb: mov r8, rax
    r8 = v9790;

    // 0x1424c79ce: mov rbx, rdx
    rbx = v9579;

    // 0x1424c79d4: mov rax, qword ptr [rbp - 0x150]
    rax = v6907;

    // 0x1424c79db: add rax, rdx
    rax = v9579;

    // 0x1424c79e1: mov r14, rax
    r14 = v9818;

    // 0x1424c7a0d: mov rax, rcx
    rax = v9875;

    // 0x1424c7a10: mov r11, rcx
    r11 = v9875;

    // 0x1424c7a1e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6841;

    // 0x1424c7a25: add rcx, rdx
    rcx = v9579;

    // 0x1424c7a28: sub rcx, rax
    rcx = v9903;

    // 0x1424c7a2b: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5002;

    // 0x1424c7a32: add rax, rsi
    rax = v9919;

    // 0x1424c7a3b: add rdx, rsi
    rdx = v9579;

    // 0x1424c7a5f: mov r11, qword ptr [rbp - 0x58]
    r11 = v4945;

    // 0x1424c7a8c: mov r14, qword ptr [rbp - 0x118]
    r14 = v5106;

    // 0x1424c7ad0: mov r8, r13
    r8 = v10155;

    // 0x1424c7ada: mov rcx, r8
    rcx = v10203;

    // 0x1424c7ae1: mov rax, r8
    rax = v10203;

    // 0x1424c7aff: mov r8, r13
    r8 = v10155;

    // 0x1424c7b09: mov rcx, r8
    rcx = v10261;

    // 0x1424c7b10: mov r10, r8
    r10 = v10261;

    // 0x1424c7b3b: mov rsi, r13
    rsi = v10155;

    // 0x1424c7b45: mov rcx, rsi
    rcx = v10328;

    // 0x1424c7b4c: mov r8, rsi
    r8 = v10328;

    // 0x1424c7b7e: mov rcx, r13
    rcx = v10393;

    // 0x1424c7b85: mov r8, r13
    r8 = v10393;

    // 0x1424c7bd7: or rax, qword ptr [rbp - 0xd8]
    rax = v9196;

    // 0x1424c7bde: imul rax, qword ptr [rbp - 0x40]
    rax = v9293;

    // 0x1424c7be3: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9232;

    // 0x1424c7bea: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v9346;

    // 0x1424c7c04: mov rax, rsi
    rax = v10542;

    // 0x1424c7c0e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2836;

    // 0x1424c7c16: add rax, rcx
    rax = v10590;

    // 0x1424c7c27: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2794;

    // 0x1424c7c49: xor rcx, qword ptr [rbp - 0x178]
    rcx = t4;

    // 0x1424c7c50: sub r9, rcx
    r9 = t5;

    // 0x1424c7c53: imul r9, rsi
    r9 = v10676;

    // 0x1424c7c57: add r9, rcx
    r9 = t6;

    // 0x1424c7c68: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2959;

    // 0x1424c7c6f: xor rdx, rax
    rdx = v10707;

    // 0x1424c7c76: mov rcx, rdx
    rcx = v10718;

    // 0x1424c7c7d: mov rsi, rdx
    rsi = v10718;

    // 0x1424c7c92: mov r11, rsi
    r11 = v10758;

    // 0x1424c7ca3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3905;

    // 0x1424c7caa: mov rsi, r10
    rsi = v10780;

    // 0x1424c7cad: xor rsi, rdx
    rsi = v10778;

    // 0x1424c7cb4: mov rcx, rsi
    rcx = v10791;

    // 0x1424c7cbb: mov rax, rsi
    rax = v10791;

    // 0x1424c7cd2: mov r8, r10
    r8 = v10780;

    // 0x1424c7cd5: xor r8, rdi
    r8 = v10827;

    // 0x1424c7cdc: mov rcx, r8
    rcx = v10838;

    // 0x1424c7ce3: mov rsi, r8
    rsi = v10838;

    // 0x1424c7d05: mov rdi, r10
    rdi = v10780;

    // 0x1424c7d08: xor rdi, rdx
    rdi = v10889;

    // 0x1424c7d0f: mov rcx, rdi
    rcx = v10900;

    // 0x1424c7d16: mov r8, rdi
    r8 = v10900;

    // 0x1424c7d63: mov rdi, r10
    rdi = v10780;

    // 0x1424c7d66: xor rdi, rsi
    rdi = v10991;

    // 0x1424c7d6d: mov rcx, rdi
    rcx = v11002;

    // 0x1424c7d70: mov r10, rdi
    r10 = v11002;

    // 0x1424c7d9f: or rax, qword ptr [rbp - 0x50]
    rax = v3475;

    // 0x1424c7da3: mov r13, rax
    r13 = v11070;

    // 0x1424c7db7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6841;

    // 0x1424c7dbe: mov rsi, r14
    rsi = v11092;

    // 0x1424c7dc1: xor rsi, rdx
    rsi = v11090;

    // 0x1424c7dc8: mov rcx, rsi
    rcx = v11103;

    // 0x1424c7dcf: mov rax, rsi
    rax = v11103;

    // 0x1424c7dd6: shr rax, cl
    rax = v11118;

    // 0x1424c7de3: mov r10, r14
    r10 = v11092;

    // 0x1424c7de6: xor r10, rdi
    r10 = v11132;

    // 0x1424c7ded: mov rcx, r10
    rcx = v11143;

    // 0x1424c7df4: mov r11, r10
    r11 = v11143;

    // 0x1424c7e26: mov rdi, r14
    rdi = v11092;

    // 0x1424c7e29: xor rdi, rdx
    rdi = v11210;

    // 0x1424c7e30: mov rcx, rdi
    rcx = v11221;

    // 0x1424c7e37: mov r10, rdi
    r10 = v11221;

    // 0x1424c7e62: mov r11, r14
    r11 = v11092;

    // 0x1424c7e65: xor r11, r10
    r11 = v11277;

    // 0x1424c7e6c: mov rcx, r11
    rcx = v11288;

    // 0x1424c7e73: mov rdx, r11
    rdx = v11288;

    // 0x1424c7e87: mov r12, qword ptr [rbp - 0x60]
    r12 = v8410;

    // 0x1424c7e8b: add r12, qword ptr [rbp - 0xb0]
    r12 = v4008;

    // 0x1424c7e9c: mov r10, r12
    r10 = v11337;

    // 0x1424c7e9f: xor r10, rax
    r10 = v11345;

    // 0x1424c7ea6: mov rcx, r10
    rcx = v11356;

    // 0x1424c7ead: mov r15, r10
    r15 = v11356;

    // 0x1424c7ed5: mov rdx, r12
    rdx = v11337;

    // 0x1424c7ed8: xor rdx, rax
    rdx = v11405;

    // 0x1424c7edf: mov rcx, rdx
    rcx = v11416;

    // 0x1424c7ee6: mov r10, rdx
    r10 = v11416;

    // 0x1424c7ef7: imul r9, r13
    r9 = v10967;

    // 0x1424c7f11: imul r8, rax
    r8 = v11482;

    // 0x1424c7f38: mov r10, r12
    r10 = v11337;

    // 0x1424c7f3b: xor r10, rax
    r10 = v11530;

    // 0x1424c7f42: mov rcx, r10
    rcx = v11541;

    // 0x1424c7f49: mov r14, r10
    r14 = v11541;

    // 0x1424c7f80: mov r14, r12
    r14 = v11337;

    // 0x1424c7f83: xor r14, r10
    r14 = v11617;

    // 0x1424c7f8a: mov rcx, r14
    rcx = v11628;

    // 0x1424c7f91: mov r13, r14
    r13 = v11628;

    // 0x1424c7f98: shr r13, cl
    r13 = v11643;

    // 0x1424c7fe2: mov r11, r12
    r11 = v11337;

    // 0x1424c7fe5: xor r11, rdi
    r11 = v11747;

    // 0x1424c7fec: mov rcx, r11
    rcx = v11758;

    // 0x1424c7ff3: mov rbx, r11
    rbx = v11758;

    // 0x1424c8007: mov r10, qword ptr [rbp - 0x38]
    r10 = v10604;

    // 0x1424c800b: mov r14, qword ptr [rbp - 0x20]
    r14 = v10688;

    // 0x1424c8020: mov r12, rbx
    r12 = v11822;

    // 0x1424c8041: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5807;

    // 0x1424c8048: xor rdi, rsi
    rdi = v11870;

    // 0x1424c804f: mov rcx, rdi
    rcx = v11881;

    // 0x1424c8056: mov r8, rdi
    r8 = v11881;

    // 0x1424c806e: mov r14, qword ptr [rbp - 0x10]
    r14 = v2836;

    // 0x1424c8077: mov rax, qword ptr [rbp - 0x30]
    rax = v2794;

    // 0x1424c8093: mov r15, qword ptr [rbp - 0x90]
    r15 = v6079;

    // 0x1424c80b4: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7953;

    // 0x1424c80bb: xor rdi, rsi
    rdi = v12014;

    // 0x1424c80c2: mov rcx, rdi
    rcx = v12025;

    // 0x1424c80c9: mov r10, rdi
    r10 = v12025;

    // 0x1424c80ea: mov rax, qword ptr [rbp - 0xe8]
    rax = v8757;

    // 0x1424c80f1: add rax, qword ptr [rbp - 0xf8]
    rax = v8395;

    // 0x1424c80f8: add rax, qword ptr [rbp - 0xf0]
    rax = v8786;

    // 0x1424c80ff: add rax, qword ptr [rbp - 0xe0]
    rax = v8822;

    // 0x1424c8106: add rax, qword ptr [rbp - 0x48]
    rax = v8856;

    // 0x1424c811e: mov rdi, rax
    rdi = v12107;

    // 0x1424c8121: xor rdi, rsi
    rdi = v12132;

    // 0x1424c8128: mov rcx, rdi
    rcx = v12143;

    // 0x1424c812f: mov r9, rdi
    r9 = v12143;

    // 0x1424c8139: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8183;

    // 0x1424c8141: mov rdx, rcx
    rdx = v12181;

    // 0x1424c8159: mov rdi, rax
    rdi = v12107;

    // 0x1424c815c: xor rdi, rsi
    rdi = v12212;

    // 0x1424c8163: mov rcx, rdi
    rcx = v12223;

    // 0x1424c816a: mov r8, rdi
    r8 = v12223;

    // 0x1424c817b: mov rcx, r8
    rcx = v12259;

    // 0x1424c8185: mov rdi, r12
    rdi = v11829;

    // 0x1424c8188: mov r14, qword ptr [rbp - 0x190]
    r14 = v11842;

    // 0x1424c81a3: sub rdi, r12
    rdi = v12287;

    // 0x1424c81bb: sub rdi, r8
    rdi = v12309;

    // 0x1424c81d2: mov rdx, rcx
    rdx = v12263;

    // 0x1424c81e8: sub rdi, rbx
    rdi = v12395;

    // 0x1424c8202: mov rdi, rax
    rdi = v12107;

    // 0x1424c8205: xor rdi, rdx
    rdi = v12421;

    // 0x1424c820c: mov rcx, rdi
    rcx = v12432;

    // 0x1424c8213: mov r11, rdi
    r11 = v12432;

    // 0x1424c824a: mov r11, rax
    r11 = v12107;

    // 0x1424c824d: xor r11, r10
    r11 = v12507;

    // 0x1424c8254: mov rcx, r11
    rcx = v12518;

    // 0x1424c825b: mov r13, r11
    r13 = v12518;

    // 0x1424c8291: xor rax, r10
    rax = v12588;

    // 0x1424c8298: mov rcx, rax
    rcx = v12597;

    // 0x1424c829f: mov r13, rax
    r13 = v12597;

    // 0x1424c82de: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2959;

    // 0x1424c82e5: xor r9, rax
    r9 = v12674;

    // 0x1424c82ec: mov rcx, r9
    rcx = v12685;

    // 0x1424c82f3: mov rdx, r9
    rdx = v12685;

    // 0x1424c82f6: mov r10, r9
    r10 = v12685;

    // 0x1424c8300: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3953;

    // 0x1424c8321: mov rax, rdx
    rax = v12736;

    // 0x1424c8327: sub rax, r12
    rax = v12760;

    // 0x1424c832a: sub rax, r8
    rax = v12768;

    // 0x1424c832d: sub rax, rbx
    rax = v12776;

    // 0x1424c8330: sub rax, rsi
    rax = v12784;

    // 0x1424c8347: add r14, r12
    r14 = v12810;

    // 0x1424c834a: add r14, r8
    r14 = v12818;

    // 0x1424c834d: add r14, rbx
    r14 = v12826;

    // 0x1424c8350: add r14, rsi
    r14 = v12834;

    // 0x1424c8364: add rax, rcx
    rax = v12852;

    // 0x1424c8367: mov rsi, rax
    rsi = v12864;

    // 0x1424c8371: mov r8, qword ptr [rbp - 0xd8]
    r8 = v11597;

    // 0x1424c8386: mov r12, rax
    r12 = v12896;

    // 0x1424c8390: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12265;

    // 0x1424c8394: mov rbx, qword ptr [rbp - 0x40]
    rbx = v11462;

    // 0x1424c8398: or rdx, rbx
    rdx = v12918;

    // 0x1424c83a2: mov r10, qword ptr [rbp - 0x68]
    r10 = v12181;

    // 0x1424c83a6: or r10, qword ptr [rbp - 0x90]
    r10 = v11996;

    // 0x1424c83ad: mov rax, r10
    rax = v12940;

    // 0x1424c83b0: or rax, rdx
    rax = v12920;

    // 0x1424c83dc: mov rdx, qword ptr [rbp - 0x198]
    rdx = v10511;

    // 0x1424c83f2: mov r11, r9
    r11 = v12718;

    // 0x1424c83ff: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3331;

    // 0x1424c8406: imul rcx, rdx
    rcx = t7;

    // 0x1424c840a: imul rcx, rdi
    rcx = v13056;

    // 0x1424c840e: add rcx, rdx
    rcx = t8;

    // 0x1424c8411: mov r14, qword ptr [rbp - 0x168]
    r14 = v2673;

    // 0x1424c842d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8387;

    // 0x1424c8439: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10651;

    // 0x1424c845d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5002;

    // 0x1424c8464: sub rcx, rdx
    rcx = v13117;

    // 0x1424c846f: add rcx, rdx
    rcx = v13151;

    // 0x1424c8492: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v3344;

    // 0x1424c8499: imul rax, r9
    rax = v13187;

    // 0x1424c84ab: mov r8, rcx
    r8 = v13195;

    // 0x1424c84b1: add rsi, r8
    rsi = v13201;

    // 0x1424c84b4: add rdi, r8
    rdi = v13201;

    // 0x1424c84c2: mov r15, r13
    r15 = v12667;

    // 0x1424c84d0: add rax, rsi
    rax = v13229;

    // 0x1424c84d3: sub rdi, rsi
    rdi = v13217;

    // 0x1424c84d6: sub rcx, rsi
    rcx = v13195;

    // 0x1424c84e0: add rax, rdi
    rax = v13258;

    // 0x1424c84e3: sub rcx, rdi
    rcx = v13282;

    // 0x1424c84f1: add rcx, rax
    rcx = v13294;

    // 0x1424c8502: imul rdi, qword ptr [rbp - 0x148]
    rdi = t9;

    // 0x1424c8518: mov r8, rbx
    r8 = v12918;

    // 0x1424c851b: mov rcx, rbx
    rcx = v12918;

    // 0x1424c8521: or rcx, r10
    rcx = v13364;

    // 0x1424c8524: mov r13, r10
    r13 = v12940;

    // 0x1424c8527: mov rsi, rcx
    rsi = v13371;

    // 0x1424c852e: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v11070;

    // 0x1424c8535: imul rax, rcx
    rax = v13352;

    // 0x1424c8543: imul rdx, rcx
    rdx = v13399;

    // 0x1424c8555: imul rdx, rcx
    rdx = v13416;

    // 0x1424c8560: mov rbx, qword ptr [rbp - 0x60]
    rbx = v12265;

    // 0x1424c8564: or rcx, rbx
    rcx = v13393;

    // 0x1424c856a: or rcx, r15
    rcx = v13442;

    // 0x1424c856d: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v3190;

    // 0x1424c8574: imul rdx, rcx
    rdx = v13456;

    // 0x1424c8578: add rdx, rdi
    rdx = t10;

    // 0x1424c858d: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3357;

    // 0x1424c8594: sub rdi, rdx
    rdi = t11;

    // 0x1424c85a1: add rsi, rdi
    rsi = t12;

    // 0x1424c85a4: imul rsi, rcx
    rsi = v13502;

    // 0x1424c85b5: add rcx, rsi
    rcx = t13;

    // 0x1424c85d0: add rcx, qword ptr [rbp - 0x88]
    rcx = v5807;

    // 0x1424c85d7: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v5049;

    // 0x1424c85e2: or rdi, rcx
    rdi = v13552;

    // 0x1424c85e5: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6988;

    // 0x1424c85f0: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v6958;

    // 0x1424c860b: imul r14, r8
    r14 = v13606;

    // 0x1424c8620: mov r9, qword ptr [rbp - 0x50]
    r9 = v11822;

    // 0x1424c863c: sub r9, rsi
    r9 = v13638;

    // 0x1424c8642: mov r10, qword ptr [rbp - 0x90]
    r10 = v11996;

    // 0x1424c8654: sub r9, rdx
    r9 = v13671;

    // 0x1424c866f: mov r12, qword ptr [rbp - 0x170]
    r12 = v2849;

    // 0x1424c8688: mov rdx, r11
    rdx = v13746;

    // 0x1424c868b: sub rdx, r12
    rdx = v13750;

    // 0x1424c869c: add rdi, rdx
    rdi = v13752;

    // 0x1424c86a3: or r13, rbx
    r13 = v13433;

    // 0x1424c86a6: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13371;

    // 0x1424c86aa: or rsi, rbx
    rsi = v13785;

    // 0x1424c86ad: mov rbx, qword ptr [rbp - 0x100]
    rbx = v12667;

    // 0x1424c86b4: or r13, rbx
    r13 = v13794;

    // 0x1424c86bb: mov rax, qword ptr [rbp - 0x68]
    rax = v12181;

    // 0x1424c86c3: sub r9, r15
    r9 = v13730;

    // 0x1424c86db: or rsi, rbx
    rsi = v13787;

    // 0x1424c86e2: or rbx, rax
    rbx = v13814;

    // 0x1424c86e5: mov rax, qword ptr [rbp - 0x158]
    rax = v13585;

    // 0x1424c86f0: sub rdx, rdi
    rdx = v13752;

    // 0x1424c86f3: add rax, rdx
    rax = v13880;

    // 0x1424c86fa: add rdi, rax
    rdi = v13900;

    // 0x1424c86fd: sub rdx, rax
    rdx = v13884;

    // 0x1424c8700: mov r10, qword ptr [rbp - 0x98]
    r10 = v10050;

    // 0x1424c8728: add rcx, rdx
    rcx = v13939;

    // 0x1424c872b: add rax, rdx
    rax = v13945;

    // 0x1424c8732: mov rdx, r12
    rdx = v13738;

    // 0x1424c8735: add r8, r12
    r8 = v13738;

    // 0x1424c873c: add r8, rdi
    r8 = v13904;

    // 0x1424c873f: sub rdx, rdi
    rdx = v13979;

    // 0x1424c8742: add rdx, r11
    rdx = v13746;

    // 0x1424c8749: add r8, rcx
    r8 = v14007;

    // 0x1424c874c: sub rax, rcx
    rax = v13957;

    // 0x1424c874f: sub rdx, rcx
    rdx = v13999;

    // 0x1424c8752: mov r9, qword ptr [rbp - 0x108]
    r9 = v12896;

    // 0x1424c875d: add r8, rax
    r8 = v14037;

    // 0x1424c8760: sub rdx, rax
    rdx = v14027;

    // 0x1424c8763: mov r12, qword ptr [rbp - 0xc8]
    r12 = v13050;

    // 0x1424c876e: add rdx, r8
    rdx = v14041;

    // 0x1424c8771: mov r11, qword ptr [rbp - 0x168]
    r11 = v2673;

    // 0x1424c877f: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6092;

    // 0x1424c878e: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v6119;

    // 0x1424c8797: mov rax, qword ptr [rbp - 0x130]
    rax = v8302;

    // 0x1424c87a0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8329;

    // 0x1424c87c2: mov rax, qword ptr [rbp - 0x178]
    rax = v3153;

    // 0x1424c87c9: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5002;

    // 0x1424c87d0: sub rax, rdx
    rax = v14163;

    // 0x1424c87d6: imul rcx, rax
    rcx = v14167;

    // 0x1424c87da: add rcx, rdx
    rcx = v14182;

    // 0x1424c87e4: mov rdx, qword ptr [rbp - 0x1f0]
    rdx = v3383;

    // 0x1424c87eb: mov r8, qword ptr [rbp - 0x138]
    r8 = v12920;

    // 0x1424c8804: mov rcx, rax
    rcx = v14215;

    // 0x1424c8807: sub rcx, rdx
    rcx = v14219;

    // 0x1424c880a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v13102;

    // 0x1424c880e: add rsi, rcx
    rsi = v14229;

    // 0x1424c8819: sub rcx, rsi
    rcx = v14221;

    // 0x1424c881c: mov r10, qword ptr [rbp - 0x140]
    r10 = v13119;

    // 0x1424c8823: add r10, rcx
    r10 = v14251;

    // 0x1424c882a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v13136;

    // 0x1424c882e: add rbx, rcx
    rbx = v14265;

    // 0x1424c8831: mov rcx, r8
    rcx = v14209;

    // 0x1424c8842: add rcx, rdx
    rcx = v14205;

    // 0x1424c8849: add rcx, rsi
    rcx = v14239;

    // 0x1424c884c: sub rax, rsi
    rax = v14215;

    // 0x1424c884f: add rax, rdx
    rax = v14291;

    // 0x1424c8852: add rcx, r10
    rcx = v14261;

    // 0x1424c8855: mov rdx, rbx
    rdx = v14267;

    // 0x1424c8858: sub rdx, r10
    rdx = v14327;

    // 0x1424c885b: sub rax, r10
    rax = v14311;

    // 0x1424c8862: mov rbx, r9
    rbx = v14035;

    // 0x1424c8865: add rcx, rdx
    rcx = v14345;

    // 0x1424c8868: sub rax, rdx
    rax = v14337;

    // 0x1424c886f: add rax, rcx
    rax = v14351;

    // 0x1424c8883: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3396;

    // 0x1424c888a: imul rax, rcx
    rax = t14;

    // 0x1424c888e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v13032;

    // 0x1424c8892: imul rax, rdx
    rax = v14394;

    // 0x1424c8896: add rax, rcx
    rax = t15;

    // 0x1424c88aa: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3409;

    // 0x1424c88b9: add rax, rcx
    rax = v14425;

    // 0x1424c88c3: mov rax, qword ptr [rbp - 0x1c8]
    rax = v5279;

    // 0x1424c88ce: add rax, qword ptr [rbp - 0x1d0]
    rax = v5249;

    // 0x1424c88d5: mov r10, rax
    r10 = v14463;

    // 0x1424c88d8: mov rax, qword ptr [rbp - 0x40]
    rax = v11462;

    // 0x1424c88dc: mov r9, qword ptr [rbp - 0x208]
    r9 = v3422;

    // 0x1424c88e3: imul rax, r9
    rax = v14475;

    // 0x1424c88f1: imul rcx, rax
    rcx = t16;

    // 0x1424c88f5: mov rdx, rcx
    rdx = v14483;

    // 0x1424c88f8: sub rdx, r9
    rdx = t17;

    // 0x1424c890d: add r8, rdx
    r8 = v14489;

    // 0x1424c8910: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13796;

    // 0x1424c8926: add r8, rdx
    r8 = v14489;

    // 0x1424c8929: imul rax, rsi
    rax = t18;

    // 0x1424c892d: mov rdx, r9
    rdx = v14475;

    // 0x1424c8930: add rax, r9
    rax = t19;

    // 0x1424c8933: imul rdx, rsi
    rdx = t20;

    // 0x1424c8937: add rdx, rcx
    rdx = t21;

    // 0x1424c893a: add rax, rdi
    rax = v14539;

    // 0x1424c893d: sub r8, rdi
    r8 = v14525;

    // 0x1424c8940: sub rdx, rdi
    rdx = v14551;

    // 0x1424c8947: add rax, r8
    rax = v14559;

    // 0x1424c894a: sub rdx, r8
    rdx = v14575;

    // 0x1424c894d: imul rdx, r12
    rdx = v14595;

    // 0x1424c8951: add rdx, rax
    rdx = t22;

    // 0x1424c895b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v13820;

    // 0x1424c895f: sub rdx, r13
    rdx = v14626;

    // 0x1424c8973: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12736;

    // 0x1424c897a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13656;

    // 0x1424c897e: sub rcx, rsi
    rcx = v14652;

    // 0x1424c8981: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13689;

    // 0x1424c8988: sub rcx, rdi
    rcx = v14662;

    // 0x1424c898b: sub rcx, r15
    rcx = v14672;

    // 0x1424c898e: sub rcx, r13
    rcx = v14680;

    // 0x1424c8991: sub rcx, rax
    rcx = v14688;

    // 0x1424c8994: mov rdx, rcx
    rdx = v14696;

    // 0x1424c89af: add r14, rsi
    r14 = v14720;

    // 0x1424c89b2: add r14, rdi
    r14 = v14728;

    // 0x1424c89b5: add r14, r15
    r14 = v14736;

    // 0x1424c89b8: add r14, r13
    r14 = v14744;

    // 0x1424c89bb: add r14, rax
    r14 = v14752;

    // 0x1424c89cb: add rax, rcx
    rax = v14770;

    // 0x1424c89d5: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13401;

    // 0x1424c89f1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13853;

    // 0x1424c89f5: imul rcx, rax
    rcx = v14809;

    // 0x1424c8a10: mov r12, r11
    r12 = v14071;

    // 0x1424c8a1a: pop rbp
    rbp = v2057;

    // 0x1426a8584: mov rbp, rsp
    rbp = v14864;

    // 0x1426a858e: mov rax, qword ptr [r12]
    rax = v12872;

    // 0x1426a8599: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426a85a5: mov rax, qword ptr [r12 + 0x30]
    rax = v13064;

    // 0x1426a85b1: mov rdi, qword ptr [r12 + 0x48]
    rdi = v13325;

    // 0x1426a85ba: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1426a85c2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v14778;

    // 0x1426a85ed: mov rsi, rdx
    rsi = v14979;

    // 0x1426a8616: mov rcx, qword ptr [r12 + 0x50]
    rcx = v13462;

    // 0x1426a8622: imul rdx, rsi
    rdx = v15036;

    // 0x1426a862c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1426a863b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1426a864a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v14063;

    // 0x1426a8659: mov rcx, qword ptr [r12 + 0x108]
    rcx = v14371;

    // 0x1426a8665: mov rcx, qword ptr [r12 + 0x120]
    rcx = v14404;

    // 0x1426a8671: mov rcx, qword ptr [r12 + 0x128]
    rcx = v14435;

    // 0x1426a8680: mov rcx, qword ptr [r12 + 0x150]
    rcx = v14607;

    // 0x1426a868f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1426a869e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1426a86b7: mov rsi, qword ptr [rcx + rax]
    rsi = v6119;

    // 0x1426a86c9: mov r14, rcx
    r14 = v15200;

    // 0x1426a86d4: mov r9, rcx
    r9 = v15200;

    // 0x1426a8734: mov r10, r9
    r10 = v15215;

    // 0x1426a8759: mov rax, rsi
    rax = v15196;

    // 0x1426a875c: mov r11, rsi
    r11 = v15196;

    // 0x1426a8767: mov rdx, r9
    rdx = v15215;

    // 0x1426a8773: mov rcx, rax
    rcx = v15425;

    // 0x1426a87b0: mov r12, rax
    r12 = v15425;

    // 0x1426a87c9: mov r9, r11
    r9 = v15559;

    // 0x1426a87d3: mov rcx, r9
    rcx = v15627;

    // 0x1426a87da: mov rdi, r9
    rdi = v15627;

    // 0x1426a87fa: mov r9, r11
    r9 = v15559;

    // 0x1426a8804: mov rcx, r9
    rcx = v15692;

    // 0x1426a880b: mov rsi, r9
    rsi = v15692;

    // 0x1426a8829: mov r13, r11
    r13 = v15559;

    // 0x1426a8833: mov rcx, r13
    rcx = v15750;

    // 0x1426a883a: mov rdx, r13
    rdx = v15750;

    // 0x1426a886c: mov rcx, r11
    rcx = v15815;

    // 0x1426a8873: mov r9, r11
    r9 = v15815;

    // 0x1426a887a: shr r9, cl
    r9 = v15830;

    // 0x1426a88be: imul rsi, qword ptr [rbp - 0xf0]
    rsi = t23;

    // 0x1426a88c6: mov rdx, rsi
    rdx = v15921;

    // 0x1426a88c9: shr rdx, 0x27
    rdx = t24;

    // 0x1426a88d0: sub eax, edx
    rax = t25;

    // 0x1426a88d5: mov rcx, rsi
    rcx = v15921;

    // 0x1426a88d8: neg rcx
    rcx = t26;

    // 0x1426a88e5: and rcx, r10
    rcx = t27;

    // 0x1426a88ec: adc eax, -1
    rax = t28;

    // 0x1426a88ef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v15215;

    // 0x1426a88f3: sub rdx, rsi
    rdx = t29;

    // 0x1426a88f6: mov r9, rsi
    r9 = v15921;

    // 0x1426a88fd: mov rdi, rdx
    rdi = v15990;

    // 0x1426a8900: and rdi, r10
    rdi = t30;

    // 0x1426a8908: seta sil
    rsi = t31;

    // 0x1426a890c: add rdx, 9
    rdx = t32;

    // 0x1426a8910: and rdx, r10
    rdx = t33;

    // 0x1426a891d: lea r14d, [rax + rsi]
    r14 = t34;

    // 0x1426a8921: adc eax, esi
    rax = t35;

    // 0x1426a8923: shr eax, 0x18
    rax = t36;

    // 0x1426a8926: and eax, 1
    rax = t37;

    // 0x1426a8929: mov rcx, r9
    rcx = v15998;

    // 0x1426a892c: shr rcx, 0x3f
    rcx = t38;

    // 0x1426a8937: xor r11b, cl
    r11 = t39;

    // 0x1426a893d: xor bl, al
    rbx = t40;

    // 0x1426a893f: mov r9, r14
    r9 = v16072;

    // 0x1426a8942: shl r9, 0x27
    r9 = t41;

    // 0x1426a8946: or r9, rdi
    r9 = t42;

    // 0x1426a8953: mov r10, r9
    r10 = v16146;

    // 0x1426a8956: xor r10, rsi
    r10 = t43;

    // 0x1426a8959: imul r10, rsi
    r10 = t44;

    // 0x1426a895d: mov rcx, r10
    rcx = v16164;

    // 0x1426a8960: shr rcx, 0x3c
    rcx = t45;

    // 0x1426a8964: mov rdx, r10
    rdx = v16164;

    // 0x1426a8967: shr rdx, 0x20
    rdx = t46;

    // 0x1426a896b: shr rdx, cl
    rdx = t47;

    // 0x1426a896e: and bl, r11b
    rbx = t48;

    // 0x1426a8971: xor bl, al
    rbx = t49;

    // 0x1426a8973: xor rdx, r10
    rdx = t50;

    // 0x1426a8976: imul rdx, rsi
    rdx = t51;

    // 0x1426a8984: mov r10, r9
    r10 = v16146;

    // 0x1426a8987: xor r10, rax
    r10 = t52;

    // 0x1426a898a: imul r10, rax
    r10 = t53;

    // 0x1426a898e: mov rcx, r10
    rcx = v16229;

    // 0x1426a8991: shr rcx, 0x3c
    rcx = t54;

    // 0x1426a8995: mov rsi, r10
    rsi = v16229;

    // 0x1426a8998: shr rsi, 0x20
    rsi = t55;

    // 0x1426a899c: shr rsi, cl
    rsi = t56;

    // 0x1426a899f: xor rsi, r10
    rsi = t57;

    // 0x1426a89a2: imul rsi, rax
    rsi = t58;

    // 0x1426a89a6: xor rdx, rsi
    rdx = t59;

    // 0x1426a89b3: mov r13, r9
    r13 = v16146;

    // 0x1426a89b6: xor r13, r10
    r13 = t60;

    // 0x1426a89b9: imul r13, r10
    r13 = t61;

    // 0x1426a89bd: mov rcx, r13
    rcx = v16287;

    // 0x1426a89c0: shr rcx, 0x3c
    rcx = t62;

    // 0x1426a89c4: mov rax, r13
    rax = v16287;

    // 0x1426a89c7: shr rax, 0x20
    rax = t63;

    // 0x1426a89cb: shr rax, cl
    rax = t64;

    // 0x1426a89d8: xor rdi, rdx
    rdi = t65;

    // 0x1426a89db: xor rax, r13
    rax = t66;

    // 0x1426a89de: imul rax, r10
    rax = t67;

    // 0x1426a89e2: xor rax, rsi
    rax = t68;

    // 0x1426a89ef: xor r9, rdx
    r9 = t69;

    // 0x1426a89f2: imul r9, rdx
    r9 = t70;

    // 0x1426a89f6: mov rcx, r9
    rcx = v16352;

    // 0x1426a89f9: shr rcx, 0x3c
    rcx = t71;

    // 0x1426a89fd: mov r10, r9
    r10 = v16352;

    // 0x1426a8a00: shr r10, 0x20
    r10 = t72;

    // 0x1426a8a04: shr r10, cl
    r10 = t73;

    // 0x1426a8a11: xor rcx, rax
    rcx = t74;

    // 0x1426a8a14: or rcx, rdi
    rcx = t75;

    // 0x1426a8a17: xor r10, r9
    r10 = t76;

    // 0x1426a8a1a: imul r10, rdx
    r10 = t77;

    // 0x1426a8a1e: xor r10, rsi
    r10 = t78;

    // 0x1426a8a2b: xor rax, r10
    rax = t79;

    // 0x1426a8a2e: or rax, rcx
    rax = t80;

    // 0x1426a8a31: not bl
    rbx = t81;

    // 0x1426a8a33: setne al
    rax = t82;

    // 0x1426a8a36: and al, bl
    rax = t83;

    // 0x1426a8a38: xor r8b, al
    r8 = t84;

    // 0x1426a8a3b: and r8b, r11b
    r8 = t85;

    // 0x1426a8a3e: xor r8b, al
    r8 = t86;

    // 0x1426a8a4c: movzx eax, r8b
    rax = t87;

    // 0x1426a8a57: or al, byte ptr [rbp - 1]
    rax = t88;

    // 0x1426a8a5a: or al, cl
    rax = t88;

    // 0x1426a8a5c: movzx eax, al
    rax = t89;

    // 0x1426a8a5f: and eax, 1
    rax = t90;

    // 0x1426a8a62: imul rax, qword ptr [rbp - 0x10]
    rax = t91;

    // 0x1426a8a71: lea rcx, [rax + r15]
    rcx = t92;

    // 0x1426a8a75: sub rdx, rax
    rdx = t93;

    // 0x1426a8a78: imul rdx, qword ptr [rbp - 0x48]
    rdx = v16532;

    // 0x1426a8a8b: mov rsi, r9
    rsi = v16544;

    // 0x1426a8a95: mov rcx, rsi
    rcx = v16557;

    // 0x1426a8a9c: mov rax, rsi
    rax = v16557;

    // 0x1426a8aa3: shr rax, cl
    rax = v16572;

    // 0x1426a8ab3: mov rdi, r9
    rdi = v16544;

    // 0x1426a8abd: mov rcx, rdi
    rcx = v16604;

    // 0x1426a8ac4: mov r8, rdi
    r8 = v16604;

    // 0x1426a8acb: shr r8, cl
    r8 = v16619;

    // 0x1426a8ae6: mov rsi, r9
    rsi = v16544;

    // 0x1426a8af0: mov rcx, rsi
    rcx = v16666;

    // 0x1426a8af7: mov rdi, rsi
    rdi = v16666;

    // 0x1426a8b18: mov r11, r8
    r11 = v16644;

    // 0x1426a8b45: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16753;

    // 0x1426a8b71: mov rdi, r9
    rdi = v16544;

    // 0x1426a8b7b: mov rcx, rdi
    rcx = v16824;

    // 0x1426a8b82: mov r8, rdi
    r8 = v16824;

    // 0x1426a8bb1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15215;

    // 0x1426a8bc0: mov rsi, rcx
    rsi = v16915;

    // 0x1426a8be5: mov r9, r8
    r9 = v16919;

    // 0x1426a8bf3: mov r8, qword ptr [rbp - 0x28]
    r8 = v15206;

    // 0x1426a8c50: sub rcx, qword ptr [rbp - 0x18]
    rcx = t94;

    // 0x1426a8c5f: mov rdi, rcx
    rdi = v17143;

    // 0x1426a8c62: and rdi, r9
    rdi = t95;

    // 0x1426a8c6e: seta dl
    rdx = t96;

    // 0x1426a8c71: add rcx, 8
    rcx = t97;

    // 0x1426a8c75: and rcx, r9
    rcx = t98;

    // 0x1426a8c7b: lea esi, [r14 + rdx]
    rsi = t99;

    // 0x1426a8c7f: adc r14d, edx
    r14 = t100;

    // 0x1426a8c82: shr r14d, 0x18
    r14 = t101;

    // 0x1426a8c86: and r14d, 1
    r14 = t102;

    // 0x1426a8c8a: mov r15, qword ptr [rbp - 0x78]
    r15 = v16101;

    // 0x1426a8c8e: xor r15b, r12b
    r15 = t103;

    // 0x1426a8c94: xor dl, r14b
    rdx = t104;

    // 0x1426a8c97: and dl, r15b
    rdx = t105;

    // 0x1426a8c9a: xor dl, r14b
    rdx = t106;

    // 0x1426a8c9d: shl rsi, 0x27
    rsi = t107;

    // 0x1426a8ca1: or rsi, rdi
    rsi = t108;

    // 0x1426a8cae: mov r9, rsi
    r9 = v17285;

    // 0x1426a8cb1: xor r9, r8
    r9 = t109;

    // 0x1426a8cb4: imul r9, r8
    r9 = t110;

    // 0x1426a8cb8: mov rcx, r9
    rcx = v17303;

    // 0x1426a8cbb: shr rcx, 0x3c
    rcx = t111;

    // 0x1426a8cbf: mov rdi, r9
    rdi = v17303;

    // 0x1426a8cc2: shr rdi, 0x20
    rdi = t112;

    // 0x1426a8cc6: shr rdi, cl
    rdi = t113;

    // 0x1426a8cc9: xor rdi, r9
    rdi = t114;

    // 0x1426a8cd6: mov r13, rsi
    r13 = v17285;

    // 0x1426a8cd9: xor r13, r14
    r13 = t115;

    // 0x1426a8cdc: imul r13, r14
    r13 = t116;

    // 0x1426a8ce0: mov rcx, r13
    rcx = v17350;

    // 0x1426a8ce3: shr rcx, 0x3c
    rcx = t117;

    // 0x1426a8ce7: mov r9, r13
    r9 = v17350;

    // 0x1426a8cea: shr r9, 0x20
    r9 = t118;

    // 0x1426a8cee: shr r9, cl
    r9 = t119;

    // 0x1426a8cf1: imul rdi, r8
    rdi = t120;

    // 0x1426a8cf5: xor r9, r13
    r9 = t121;

    // 0x1426a8cf8: imul r9, r14
    r9 = t122;

    // 0x1426a8cfc: xor r9, rdi
    r9 = t123;

    // 0x1426a8d09: mov r14, rsi
    r14 = v17285;

    // 0x1426a8d0c: xor r14, r8
    r14 = t124;

    // 0x1426a8d0f: imul r14, r8
    r14 = t125;

    // 0x1426a8d13: mov rcx, r14
    rcx = v17412;

    // 0x1426a8d16: shr rcx, 0x3c
    rcx = t126;

    // 0x1426a8d1a: mov r13, r14
    r13 = v17412;

    // 0x1426a8d1d: shr r13, 0x20
    r13 = t127;

    // 0x1426a8d21: shr r13, cl
    r13 = t128;

    // 0x1426a8d2e: xor rcx, r9
    rcx = t129;

    // 0x1426a8d31: xor r13, r14
    r13 = t130;

    // 0x1426a8d34: imul r13, r8
    r13 = t131;

    // 0x1426a8d38: xor r13, rdi
    r13 = t132;

    // 0x1426a8d45: xor r8, r13
    r8 = t133;

    // 0x1426a8d48: or r8, rcx
    r8 = t134;

    // 0x1426a8d55: xor rsi, r9
    rsi = t135;

    // 0x1426a8d58: imul rsi, r9
    rsi = t136;

    // 0x1426a8d5c: mov rcx, rsi
    rcx = v17493;

    // 0x1426a8d5f: shr rcx, 0x3c
    rcx = t137;

    // 0x1426a8d63: mov r14, rsi
    r14 = v17493;

    // 0x1426a8d66: shr r14, 0x20
    r14 = t138;

    // 0x1426a8d6a: shr r14, cl
    r14 = t139;

    // 0x1426a8d6d: xor r14, rsi
    r14 = t140;

    // 0x1426a8d70: imul r14, r9
    r14 = t141;

    // 0x1426a8d74: xor r14, rdi
    r14 = t142;

    // 0x1426a8d81: xor rcx, r14
    rcx = t143;

    // 0x1426a8d84: or rcx, r8
    rcx = t144;

    // 0x1426a8d87: not dl
    rdx = t145;

    // 0x1426a8d89: setne sil
    rsi = t146;

    // 0x1426a8d8d: and sil, dl
    rsi = t147;

    // 0x1426a8d90: xor r12b, sil
    r12 = t148;

    // 0x1426a8d93: and r12b, r15b
    r12 = t149;

    // 0x1426a8da8: mov r13, qword ptr [rbp - 0x40]
    r13 = v16884;

    // 0x1426a8dac: mov rcx, r13
    rcx = v17608;

    // 0x1426a8daf: or rcx, qword ptr [rbp - 0xe8]
    rcx = v16478;

    // 0x1426a8db6: or rcx, qword ptr [rbp - 0xd8]
    rcx = v17612;

    // 0x1426a8dbd: or rcx, rdx
    rcx = v17619;

    // 0x1426a8dc0: xor r12b, sil
    r12 = t150;

    // 0x1426a8dc3: movzx edx, r12b
    rdx = t151;

    // 0x1426a8dc7: or rcx, rdx
    rcx = t152;

    // 0x1426a8dca: mov r12, rdx
    r12 = v17642;

    // 0x1426a8dd4: mov r15, qword ptr [rbp - 0x10]
    r15 = v16768;

    // 0x1426a8ddc: imul rdx, rcx
    rdx = t153;

    // 0x1426a8de0: mov r14, qword ptr [rbp - 0x60]
    r14 = v15007;

    // 0x1426a8de7: sub r10, rdx
    r10 = t154;

    // 0x1426a8dea: mov r9, qword ptr [rbp - 0x50]
    r9 = v14938;

    // 0x1426a8df1: add rbx, rdx
    rbx = t155;

    // 0x1426a8df4: mov r11, qword ptr [rbp - 0x48]
    r11 = v14979;

    // 0x1426a8df8: imul r10, r11
    r10 = v17682;

    // 0x1426a8dfc: add rbx, r10
    rbx = t156;

    // 0x1426a8dff: mov rax, qword ptr [rbp - 0x30]
    rax = v14940;

    // 0x1426a8e3c: imul r8, rcx
    r8 = t157;

    // 0x1426a8e43: sub rdx, r8
    rdx = t158;

    // 0x1426a8e49: mov rbx, r9
    rbx = v17690;

    // 0x1426a8e4c: add rdi, r8
    rdi = t159;

    // 0x1426a8e4f: imul rdx, r11
    rdx = v17783;

    // 0x1426a8e53: add rdi, rdx
    rdi = t160;

    // 0x1426a8e7e: mov r10, r9
    r10 = v17832;

    // 0x1426a8ea9: imul r9, rcx
    r9 = t161;

    // 0x1426a8ead: sub r8, r9
    r8 = t162;

    // 0x1426a8eb3: add rdi, r9
    rdi = t163;

    // 0x1426a8eb6: imul r8, r11
    r8 = v17899;

    // 0x1426a8eba: add rdi, r8
    rdi = t164;

    // 0x1426a8ee8: imul rdi, rcx
    rdi = t165;

    // 0x1426a8efc: sub rcx, rdi
    rcx = t166;

    // 0x1426a8f09: add r8, rcx
    r8 = t167;

    // 0x1426a8f0f: add rsi, rdi
    rsi = t168;

    // 0x1426a8f12: imul r8, r11
    r8 = v18002;

    // 0x1426a8f16: add rsi, r8
    rsi = t169;

    // 0x1426a8f3d: imul rdx, r11
    rdx = v18065;

    // 0x1426a8f5c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v16544;

    // 0x1426a8f6a: mov rcx, rdi
    rcx = v18109;

    // 0x1426a8f71: mov rdx, rdi
    rdx = v18109;

    // 0x1426a8f86: mov r11, rdx
    r11 = v18149;

    // 0x1426a8fb2: mov rax, rdx
    rax = v18191;

    // 0x1426a8fb5: imul rax, r10
    rax = v18198;

    // 0x1426a8fdd: imul rsi, rdx
    rsi = v18247;

    // 0x1426a8ff9: add rax, rcx
    rax = v18206;

    // 0x1426a8ffc: sub rsi, rcx
    rsi = v18255;

    // 0x1426a9009: mov r15, qword ptr [rbp - 0xe0]
    r15 = v15181;

    // 0x1426a9010: mov r8, r15
    r8 = v18310;

    // 0x1426a9013: xor r8, r11
    r8 = t170;

    // 0x1426a9016: imul r8, r11
    r8 = t171;

    // 0x1426a901a: mov rcx, r8
    rcx = v18321;

    // 0x1426a901d: shr rcx, 0x3c
    rcx = t172;

    // 0x1426a9021: mov r9, r8
    r9 = v18321;

    // 0x1426a9024: shr r9, 0x20
    r9 = t173;

    // 0x1426a9028: shr r9, cl
    r9 = t174;

    // 0x1426a902b: xor r9, r8
    r9 = t175;

    // 0x1426a9038: mov r14, r15
    r14 = v18310;

    // 0x1426a903b: xor r14, rbx
    r14 = t176;

    // 0x1426a903e: imul r14, rbx
    r14 = t177;

    // 0x1426a9042: mov rcx, r14
    rcx = v18368;

    // 0x1426a9045: shr rcx, 0x3c
    rcx = t178;

    // 0x1426a9049: mov r8, r14
    r8 = v18368;

    // 0x1426a904c: shr r8, 0x20
    r8 = t179;

    // 0x1426a9050: shr r8, cl
    r8 = t180;

    // 0x1426a9053: imul r9, r11
    r9 = t181;

    // 0x1426a9057: xor r8, r14
    r8 = t182;

    // 0x1426a905a: imul r8, rbx
    r8 = t183;

    // 0x1426a905e: xor r9, r8
    r9 = t184;

    // 0x1426a906b: mov rbx, r15
    rbx = v18310;

    // 0x1426a906e: xor rbx, r11
    rbx = t185;

    // 0x1426a9071: imul rbx, r11
    rbx = t186;

    // 0x1426a9075: mov rcx, rbx
    rcx = v18430;

    // 0x1426a9078: shr rcx, 0x3c
    rcx = t187;

    // 0x1426a907c: mov r14, rbx
    r14 = v18430;

    // 0x1426a907f: shr r14, 0x20
    r14 = t188;

    // 0x1426a9083: shr r14, cl
    r14 = t189;

    // 0x1426a9090: xor rcx, r9
    rcx = t190;

    // 0x1426a9093: xor r14, rbx
    r14 = t191;

    // 0x1426a9096: imul r14, r11
    r14 = t192;

    // 0x1426a909a: xor r14, r8
    r14 = t193;

    // 0x1426a90a7: xor r9, r14
    r9 = t194;

    // 0x1426a90b5: and dil, byte ptr [rbp - 0xe8]
    rdi = t195;

    // 0x1426a90bc: movzx edi, dil
    rdi = t196;

    // 0x1426a90c0: and edi, 1
    rdi = t197;

    // 0x1426a90c7: or rdi, qword ptr [rbp - 0xd8]
    rdi = v18527;

    // 0x1426a90d5: and r11d, r12d
    r11 = t198;

    // 0x1426a90df: or r11, rdi
    r11 = t199;

    // 0x1426a90e6: mov rdi, r11
    rdi = v18584;

    // 0x1426a90e9: imul rdi, rsi
    rdi = t200;

    // 0x1426a90ef: or r9, rcx
    r9 = t201;

    // 0x1426a90f2: sete bl
    rbx = t202;

    // 0x1426a90ff: mov r11, r15
    r11 = v18310;

    // 0x1426a9102: xor r11, r9
    r11 = t203;

    // 0x1426a9105: imul r11, r9
    r11 = t204;

    // 0x1426a9109: mov rcx, r11
    rcx = v18635;

    // 0x1426a910c: shr rcx, 0x3c
    rcx = t205;

    // 0x1426a9110: mov r14, r11
    r14 = v18635;

    // 0x1426a9113: shr r14, 0x20
    r14 = t206;

    // 0x1426a9117: shr r14, cl
    r14 = t207;

    // 0x1426a911a: xor r14, r11
    r14 = t208;

    // 0x1426a911d: imul r14, r9
    r14 = t209;

    // 0x1426a9121: xor r14, r8
    r14 = t210;

    // 0x1426a9136: sete cl
    rcx = t211;

    // 0x1426a9139: and ecx, ebx
    rcx = t212;

    // 0x1426a913b: mov rdx, rcx
    rdx = v18697;

    // 0x1426a914c: mov r11, r15
    r11 = v18310;

    // 0x1426a914f: xor r11, r9
    r11 = t213;

    // 0x1426a9152: imul r11, r9
    r11 = t214;

    // 0x1426a9156: mov rcx, r11
    rcx = v18728;

    // 0x1426a9159: shr rcx, 0x3c
    rcx = t215;

    // 0x1426a915d: mov rbx, r11
    rbx = v18728;

    // 0x1426a9160: shr rbx, 0x20
    rbx = t216;

    // 0x1426a9164: shr rbx, cl
    rbx = t217;

    // 0x1426a9167: xor rbx, r11
    rbx = t218;

    // 0x1426a916a: imul rbx, r9
    rbx = t219;

    // 0x1426a916e: xor rbx, r8
    rbx = t220;

    // 0x1426a9178: lea rcx, [rsi + rbx]
    rcx = t221;

    // 0x1426a917c: sub rcx, rdi
    rcx = t222;

    // 0x1426a9189: add r8, rcx
    r8 = t223;

    // 0x1426a918c: imul r8, rdx
    r8 = t224;

    // 0x1426a9190: lea rcx, [rdi + r8]
    rcx = t225;

    // 0x1426a9194: add rax, rcx
    rax = t226;

    // 0x1426a9197: mov r11, rsi
    r11 = v18300;

    // 0x1426a919a: sub r11, rcx
    r11 = t227;

    // 0x1426a91a7: add r9, r11
    r9 = t228;

    // 0x1426a91c3: mov r15, r11
    r15 = v18842;

    // 0x1426a91cd: mov rcx, r15
    rcx = v18857;

    // 0x1426a91d4: mov rbx, r15
    rbx = v18857;

    // 0x1426a91eb: mov r13, r11
    r13 = v18842;

    // 0x1426a91f5: mov rcx, r13
    rcx = v18904;

    // 0x1426a91fc: mov r15, r13
    r15 = v18904;

    // 0x1426a921e: mov r12, r11
    r12 = v18842;

    // 0x1426a9228: mov rcx, r12
    rcx = v18966;

    // 0x1426a922f: mov r13, r12
    r13 = v18966;

    // 0x1426a926a: mov r12, r11
    r12 = v18842;

    // 0x1426a9274: mov rcx, r12
    rcx = v19049;

    // 0x1426a927b: mov r13, r12
    r13 = v19049;

    // 0x1426a929c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14940;

    // 0x1426a92a0: mov r15, qword ptr [rbp - 0x48]
    r15 = v14979;

    // 0x1426a92b1: imul r9, rdx
    r9 = v18832;

    // 0x1426a92b5: add rax, r9
    rax = t229;

    // 0x1426a92d9: mov rcx, r11
    rcx = v19168;

    // 0x1426a92e0: mov r15, r11
    r15 = v19168;

    // 0x1426a92f7: sub r15, rdi
    r15 = t230;

    // 0x1426a92fa: sub r15, r8
    r15 = t231;

    // 0x1426a92fd: sub r15, r9
    r15 = t232;

    // 0x1426a930a: add rcx, r15
    rcx = t233;

    // 0x1426a9311: add rcx, rax
    rcx = v19133;

    // 0x1426a9314: mov rsi, rcx
    rsi = v19261;

    // 0x1426a9328: mov rax, qword ptr [rbp - 0x70]
    rax = v15116;

    // 0x1426a9330: add rcx, qword ptr [rbp - 0xa0]
    rcx = v17832;

    // 0x1426a9345: mov r8, rdx
    r8 = v19300;

    // 0x1426a9364: mov r11, rdx
    r11 = v19314;

    // 0x1426a9378: mov rdi, qword ptr [rbp - 0x18]
    rdi = v18191;

    // 0x1426a937c: imul rax, rdi
    rax = v19322;

    // 0x1426a9380: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v18149;

    // 0x1426a9397: mov r13, qword ptr [rbp - 0x40]
    r13 = v18214;

    // 0x1426a939f: add rbx, rax
    rbx = v19332;

    // 0x1426a93b1: imul rcx, rdi
    rcx = v19290;

    // 0x1426a93c7: add rcx, r9
    rcx = v19391;

    // 0x1426a93ca: add r8, rcx
    r8 = v19429;

    // 0x1426a93db: mov rdx, rcx
    rdx = v19429;

    // 0x1426a93e1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18584;

    // 0x1426a93e5: imul rdx, rcx
    rdx = t234;

    // 0x1426a93f0: imul rbx, rcx
    rbx = t235;

    // 0x1426a93fb: imul r10, rdi
    r10 = v19383;

    // 0x1426a9417: sub r10, rax
    r10 = v19525;

    // 0x1426a941a: mov r14, rcx
    r14 = v19485;

    // 0x1426a941d: imul rcx, r10
    rcx = t236;

    // 0x1426a9425: sub r10, rcx
    r10 = t237;

    // 0x1426a9432: add rcx, r10
    rcx = t238;

    // 0x1426a9435: mov r15, qword ptr [rbp - 0x60]
    r15 = v18697;

    // 0x1426a9439: imul rcx, r15
    rcx = t239;

    // 0x1426a9444: sub r10, rcx
    r10 = t240;

    // 0x1426a9451: add rdx, r10
    rdx = t241;

    // 0x1426a9454: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v19116;

    // 0x1426a945b: imul rdx, rcx
    rdx = v19624;

    // 0x1426a9466: sub r10, rdx
    r10 = t242;

    // 0x1426a9473: add rdx, r10
    rdx = t243;

    // 0x1426a9481: or r12, rcx
    r12 = v19632;

    // 0x1426a9484: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v14899;

    // 0x1426a948b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v15168;

    // 0x1426a9492: sub rdx, rcx
    rdx = t244;

    // 0x1426a9495: imul rdx, r12
    rdx = v19693;

    // 0x1426a9499: add rdx, rcx
    rdx = t245;

    // 0x1426a949c: mov r13, qword ptr [rbp - 0x110]
    r13 = v14849;

    // 0x1426a94ab: mov rbx, qword ptr [rbp - 0x170]
    rbx = v16985;

    // 0x1426a94c7: mov r8, qword ptr [rbp - 0xc8]
    r8 = v14912;

    // 0x1426a94ce: mov rdi, r8
    rdi = v19756;

    // 0x1426a94d1: imul rdi, rcx
    rdi = t246;

    // 0x1426a94d8: imul rcx, r8
    rcx = t247;

    // 0x1426a94e6: imul rdx, r8
    rdx = t248;

    // 0x1426a94f4: imul r8, r9
    r8 = t249;

    // 0x1426a94fc: add r9, rdi
    r9 = t250;

    // 0x1426a94ff: mov r10, r9
    r10 = v19791;

    // 0x1426a9502: imul r10, qword ptr [rbp - 0x38]
    r10 = v19799;

    // 0x1426a9515: mov rsi, rdi
    rsi = v19760;

    // 0x1426a9518: sub rsi, r10
    rsi = t251;

    // 0x1426a951b: add rsi, r11
    rsi = t252;

    // 0x1426a951e: add r8, r10
    r8 = t253;

    // 0x1426a9521: mov rax, qword ptr [rbp - 0x18]
    rax = v18191;

    // 0x1426a9525: imul rsi, rax
    rsi = v19821;

    // 0x1426a9537: add r10, rsi
    r10 = t254;

    // 0x1426a953a: sub rdi, r10
    rdi = t255;

    // 0x1426a953d: add rdi, r11
    rdi = t256;

    // 0x1426a9540: add rsi, r8
    rsi = t257;

    // 0x1426a9543: mov r11, qword ptr [rbp - 0x40]
    r11 = v18214;

    // 0x1426a954b: add r10, rdi
    r10 = v19849;

    // 0x1426a954e: add rsi, rdi
    rsi = v19873;

    // 0x1426a9551: sub r9, r10
    r9 = t258;

    // 0x1426a9554: imul r9, qword ptr [rbp - 0x90]
    r9 = t259;

    // 0x1426a955c: neg r10
    r10 = t260;

    // 0x1426a955f: sub r10, r9
    r10 = t261;

    // 0x1426a9562: add rsi, r9
    rsi = t262;

    // 0x1426a9565: add rcx, r10
    rcx = t263;

    // 0x1426a9568: add rdx, r10
    rdx = t264;

    // 0x1426a956b: imul r10, qword ptr [rbp - 0x10]
    r10 = t265;

    // 0x1426a9570: sub rcx, r10
    rcx = t266;

    // 0x1426a9573: sub rdx, r10
    rdx = t267;

    // 0x1426a9576: add rsi, r10
    rsi = t268;

    // 0x1426a9579: imul rcx, r15
    rcx = t269;

    // 0x1426a957d: sub rdx, rcx
    rdx = t270;

    // 0x1426a9580: add rsi, rcx
    rsi = t271;

    // 0x1426a958a: imul rdx, r12
    rdx = v19987;

    // 0x1426a958e: add rsi, rdx
    rsi = t272;

    // 0x1426a959f: mov r9, qword ptr [rbp - 0x58]
    r9 = v14925;

    // 0x1426a95a7: imul rax, r9
    rax = v20039;

    // 0x1426a95f0: add rax, rcx
    rax = v20061;

    // 0x1426a95f3: sub rsi, rcx
    rsi = v20051;

    // 0x1426a9608: imul r14, rsi
    r14 = t273;

    // 0x1426a9612: add rax, r14
    rax = t274;

    // 0x1426a9615: sub rdi, r14
    rdi = t275;

    // 0x1426a9618: sub rcx, r14
    rcx = t276;

    // 0x1426a961b: imul rdi, r15
    rdi = t277;

    // 0x1426a961f: add rax, rdi
    rax = t278;

    // 0x1426a9622: sub rcx, rdi
    rcx = t279;

    // 0x1426a9625: imul rcx, r12
    rcx = v20183;

    // 0x1426a9629: add rcx, rax
    rcx = t280;

    // 0x1426a9630: mov rax, qword ptr [rbp - 0xf8]
    rax = v15309;

    // 0x1426a9642: mov r10, rax
    r10 = v20223;

    // 0x1426a9645: mov rax, qword ptr [rbp - 0x28]
    rax = v17054;

    // 0x1426a9651: mov rdx, rax
    rdx = v20242;

    // 0x1426a965e: mov rax, qword ptr [rbp - 0x68]
    rax = v15129;

    // 0x1426a9662: mov r8, rax
    r8 = v20254;

    // 0x1426a9665: imul r8, rcx
    r8 = t281;

    // 0x1426a966c: imul rcx, rax
    rcx = t282;

    // 0x1426a967e: imul rcx, rax
    rcx = t283;

    // 0x1426a9693: imul rax, rcx
    rax = t284;

    // 0x1426a9697: mov r9, rax
    r9 = v20303;

    // 0x1426a969e: add rcx, r8
    rcx = t285;

    // 0x1426a96a5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v18497;

    // 0x1426a96a9: mov rax, rdi
    rax = v20332;

    // 0x1426a96ac: imul rax, rcx
    rax = v20313;

    // 0x1426a96be: mov r15, r8
    r15 = v20258;

    // 0x1426a96c1: sub r15, rax
    r15 = t286;

    // 0x1426a96c4: add r15, rcx
    r15 = t287;

    // 0x1426a96d5: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18191;

    // 0x1426a96d9: imul r15, rsi
    r15 = v20356;

    // 0x1426a96dd: add r9, rax
    r9 = t288;

    // 0x1426a96e7: add rax, r15
    rax = t289;

    // 0x1426a96ea: sub r8, rax
    r8 = t290;

    // 0x1426a96ed: add r8, rcx
    r8 = t291;

    // 0x1426a96f0: mov r12, r8
    r12 = v20411;

    // 0x1426a96fd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15142;

    // 0x1426a9704: mov r13, rcx
    r13 = v20423;

    // 0x1426a9739: mov r11, rcx
    r11 = v20472;

    // 0x1426a973c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v16544;

    // 0x1426a9743: imul r9, rdx
    r9 = v20470;

    // 0x1426a9747: add r9, r13
    r9 = v20480;

    // 0x1426a974e: imul rdi, r9
    rdi = v20484;

    // 0x1426a975c: imul rcx, rdx
    rcx = v20507;

    // 0x1426a9760: mov r14, r13
    r14 = v20427;

    // 0x1426a9773: imul rcx, rdx
    rcx = v20531;

    // 0x1426a9777: imul r14, rsi
    r14 = v20523;

    // 0x1426a977b: add r11, rdi
    r11 = v20503;

    // 0x1426a9792: mov rcx, qword ptr [rbp - 0x80]
    rcx = v18234;

    // 0x1426a9796: imul rcx, rsi
    rcx = v20595;

    // 0x1426a979e: mov rdi, rsi
    rdi = v20370;

    // 0x1426a97a1: mov rcx, r10
    rcx = v20231;

    // 0x1426a97ab: imul rdi, r10
    rdi = v20231;

    // 0x1426a97bd: mov r10, qword ptr [rbp - 0x188]
    r10 = v15103;

    // 0x1426a97e7: add rbx, r9
    rbx = v20662;

    // 0x1426a97ea: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18214;

    // 0x1426a97f2: mov r11, r12
    r11 = v20680;

    // 0x1426a980b: sub rdx, rcx
    rdx = v20658;

    // 0x1426a980e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v18527;

    // 0x1426a9812: mov r12, qword ptr [rbp - 0x90]
    r12 = v18566;

    // 0x1426a9819: or rsi, r12
    rsi = t292;

    // 0x1426a981c: imul rsi, rdx
    rsi = t293;

    // 0x1426a9824: sub rbx, rcx
    rbx = v20670;

    // 0x1426a9827: sub rbx, rsi
    rbx = t294;

    // 0x1426a9846: add rdi, r9
    rdi = v20662;

    // 0x1426a9849: add rdx, r9
    rdx = v20662;

    // 0x1426a984c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v19414;

    // 0x1426a9853: add rsi, qword ptr [rbp - 0x48]
    rsi = v19487;

    // 0x1426a985b: add rax, r11
    rax = v20395;

    // 0x1426a985e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v20313;

    // 0x1426a9862: sub rsi, rax
    rsi = t295;

    // 0x1426a9865: imul rsi, r12
    rsi = t296;

    // 0x1426a986d: mov r9, qword ptr [rbp - 0x38]
    r9 = v20560;

    // 0x1426a9871: add r9, r13
    r9 = v20854;

    // 0x1426a9874: mov r11, qword ptr [rbp - 0x58]
    r11 = v20484;

    // 0x1426a987b: imul r11, r12
    r11 = t297;

    // 0x1426a9883: neg rax
    rax = t298;

    // 0x1426a9886: sub rax, rsi
    rax = t299;

    // 0x1426a9894: mov rsi, rax
    rsi = v20897;

    // 0x1426a9897: mov rax, qword ptr [rbp - 0x10]
    rax = v18545;

    // 0x1426a989b: imul rsi, rax
    rsi = t300;

    // 0x1426a98a6: sub r9, r11
    r9 = t301;

    // 0x1426a98a9: imul rax, r9
    rax = t302;

    // 0x1426a98b1: mov r8, qword ptr [rbp - 0xb8]
    r8 = v20438;

    // 0x1426a98b8: add r8, r9
    r8 = v20966;

    // 0x1426a98bf: mov r9, qword ptr [rbp - 0xe8]
    r9 = v16478;

    // 0x1426a98c6: not r9b
    r9 = t303;

    // 0x1426a98c9: or r9b, byte ptr [rbp - 1]
    r9 = t303;

    // 0x1426a98cd: sub rdi, rcx
    rdi = v20778;

    // 0x1426a98d0: mov r12, qword ptr [rbp - 0x50]
    r12 = v20735;

    // 0x1426a98d4: sub rdi, r12
    rdi = t304;

    // 0x1426a98d7: mov rax, qword ptr [rbp - 0xd8]
    rax = v16463;

    // 0x1426a98e4: and r9b, al
    r9 = t303;

    // 0x1426a98ee: and r10b, r9b
    r10 = t305;

    // 0x1426a98f1: mov r9, qword ptr [rbp - 0x160]
    r9 = v17642;

    // 0x1426a98f8: not r9b
    r9 = t306;

    // 0x1426a98fb: mov rax, qword ptr [rbp - 0x178]
    rax = v17588;

    // 0x1426a9902: or al, r9b
    rax = t307;

    // 0x1426a9905: and al, r10b
    rax = t308;

    // 0x1426a9908: movzx r10d, al
    r10 = t309;

    // 0x1426a990c: and r10d, 1
    r10 = t310;

    // 0x1426a9910: mov rsi, qword ptr [rbp - 0x60]
    rsi = v18697;

    // 0x1426a9914: or r10d, esi
    r10 = t311;

    // 0x1426a9917: mov r9, qword ptr [rbp - 0xf0]
    r9 = v15155;

    // 0x1426a991e: imul r10, r9
    r10 = t312;

    // 0x1426a9930: imul rax, r9
    rax = t313;

    // 0x1426a993e: imul r11, r10
    r11 = t314;

    // 0x1426a9942: add r11, rax
    r11 = t315;

    // 0x1426a9945: mov r13, qword ptr [rbp - 0x190]
    r13 = v15090;

    // 0x1426a994c: sub r13, qword ptr [rbp - 0x118]
    r13 = t316;

    // 0x1426a9953: sub rbx, rdi
    rbx = v20758;

    // 0x1426a9956: imul rbx, rsi
    rbx = t317;

    // 0x1426a995a: sub rdx, rcx
    rdx = v20786;

    // 0x1426a995d: sub rdx, r12
    rdx = t318;

    // 0x1426a9960: sub rdx, rdi
    rdx = v21178;

    // 0x1426a9963: sub rdx, rbx
    rdx = t319;

    // 0x1426a9966: mov r10, qword ptr [rbp - 0xa8]
    r10 = v19682;

    // 0x1426a996d: imul rdx, r10
    rdx = v21194;

    // 0x1426a9971: mov r9, qword ptr [rbp - 0x30]
    r9 = t320;

    // 0x1426a9975: imul r9, rsi
    r9 = t321;

    // 0x1426a997d: mov rax, qword ptr [rbp - 0x70]
    rax = v19456;

    // 0x1426a9981: sub rax, r9
    rax = t322;

    // 0x1426a9984: mov r9, rax
    r9 = v21227;

    // 0x1426a9987: sub r9, qword ptr [rbp - 0x48]
    r9 = t323;

    // 0x1426a998b: mov rax, r10
    rax = v21202;

    // 0x1426a998e: imul r9, r10
    r9 = v21237;

    // 0x1426a9996: mov r12, qword ptr [rbp - 0x20]
    r12 = t324;

    // 0x1426a999a: mov r10, qword ptr [rbp - 0x40]
    r10 = v20943;

    // 0x1426a999e: sub r12, r10
    r12 = t325;

    // 0x1426a99a1: imul r12, rsi
    r12 = t326;

    // 0x1426a99a5: mov r9, r12
    r9 = v21274;

    // 0x1426a99ac: mov r12, qword ptr [rbp - 0x88]
    r12 = t327;

    // 0x1426a99b3: sub r12, r10
    r12 = t328;

    // 0x1426a99b6: sub r12, r9
    r12 = t329;

    // 0x1426a99b9: mov rsi, rax
    rsi = v21245;

    // 0x1426a99bc: imul r12, rax
    r12 = v21301;

    // 0x1426a99c0: mov rax, qword ptr [rbp - 0x10]
    rax = v20974;

    // 0x1426a99c4: mov r9, r8
    r9 = v20991;

    // 0x1426a99c7: sub r9, rax
    r9 = t330;

    // 0x1426a99ca: mov r8, qword ptr [rbp - 0x60]
    r8 = v18697;

    // 0x1426a99ce: imul r9, r8
    r9 = t331;

    // 0x1426a99d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v20966;

    // 0x1426a99d6: sub r10, rax
    r10 = t332;

    // 0x1426a99d9: mov rax, r10
    rax = v21335;

    // 0x1426a99dc: sub rax, r9
    rax = t333;

    // 0x1426a99df: imul rax, rsi
    rax = v21345;

    // 0x1426a99e7: imul r11, rsi
    r11 = v21140;

    // 0x1426a99eb: mov r10, qword ptr [rbp - 0x198]
    r10 = v15044;

    // 0x1426a99f2: sub r10, qword ptr [rbp - 0xe0]
    r10 = t334;

    // 0x1426a99f9: imul r10, rsi
    r10 = v21374;

    // 0x1426a99fd: mov rax, rsi
    rax = v21309;

    // 0x1426a9a00: or rax, r8
    rax = t335;

    // 0x1426a9a03: imul rax, r13
    rax = t336;

    // 0x1426a9a07: add rax, qword ptr [rbp - 0x118]
    rax = t337;

    // 0x1426a9a0e: mov rsi, qword ptr [rbp - 0x110]
    rsi = v14849;

    // 0x1426a9a40: add rcx, r13
    rcx = v21432;

    // 0x1426a9a43: add rcx, qword ptr [rbp - 0x50]
    rcx = t338;

    // 0x1426a9a47: add rcx, rdi
    rcx = v21448;

    // 0x1426a9a4a: add rcx, rbx
    rcx = t339;

    // 0x1426a9a4d: add rcx, rdx
    rcx = t340;

    // 0x1426a9a50: mov rdi, rsi
    rdi = v21407;

    // 0x1426a9a5a: mov rax, qword ptr [rbp - 0x48]
    rax = v19487;

    // 0x1426a9a5e: add rax, qword ptr [rbp - 0x130]
    rax = t341;

    // 0x1426a9a65: add rax, qword ptr [rbp - 0x30]
    rax = t342;

    // 0x1426a9a69: add rax, qword ptr [rbp - 0x70]
    rax = t343;

    // 0x1426a9a74: add r15, qword ptr [rbp - 0xc8]
    r15 = t344;

    // 0x1426a9a7b: add r15, qword ptr [rbp - 0xc0]
    r15 = v21530;

    // 0x1426a9a82: add r15, qword ptr [rbp - 0x68]
    r15 = t345;

    // 0x1426a9a86: add r15, qword ptr [rbp - 0x40]
    r15 = t346;

    // 0x1426a9a8a: add r15, qword ptr [rbp - 0x20]
    r15 = t347;

    // 0x1426a9a8e: add r15, r12
    r15 = t348;

    // 0x1426a9a9f: add r14, qword ptr [rbp - 0xd0]
    r14 = v21589;

    // 0x1426a9aa6: add r14, qword ptr [rbp - 0x58]
    r14 = t349;

    // 0x1426a9aaa: add r14, qword ptr [rbp - 0x10]
    r14 = t350;

    // 0x1426a9aae: add r14, r9
    r14 = t351;

    // 0x1426a9ab1: add r14, qword ptr [rbp - 0x28]
    r14 = t352;

    // 0x1426a9ac6: imul rax, qword ptr [rbp - 0xf0]
    rax = t353;

    // 0x1426a9ad8: imul rcx, qword ptr [rbp - 0x38]
    rcx = t354;

    // 0x1426a9add: add rcx, rax
    rcx = t355;

    // 0x1426a9ae0: add r11, rcx
    r11 = t356;

    // 0x1426a9aea: add r10, qword ptr [rbp - 0xe0]
    r10 = t357;

    // 0x1426a9af8: mov rax, qword ptr [rbp - 0x168]
    rax = v18768;

    // 0x1426a9aff: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v19362;

    // 0x1426a9b06: sub rax, rsi
    rax = t358;

    // 0x1426a9b09: mov r8, qword ptr [rbp - 0x158]
    r8 = v19510;

    // 0x1426a9b10: sub rax, r8
    rax = t359;

    // 0x1426a9b13: mov rcx, rax
    rcx = v21720;

    // 0x1426a9b20: add rax, rcx
    rax = t360;

    // 0x1426a9b23: imul rax, qword ptr [rbp - 0x60]
    rax = t361;

    // 0x1426a9b28: mov rdx, qword ptr [rbp - 0x100]
    rdx = v14886;

    // 0x1426a9b32: add rsi, r8
    rsi = t362;

    // 0x1426a9b3f: add rcx, rsi
    rcx = t363;

    // 0x1426a9b42: add rcx, rax
    rcx = t364;

    // 0x1426a9b60: mov r12, rdi
    r12 = v21480;

    // 0x1426a9b63: mov rax, qword ptr [rbp - 0x80]
    rax = v20597;

    // 0x1426a9b6e: add rax, qword ptr [rbp - 0xb0]
    rax = v21816;

    // 0x1426a9b75: add rax, qword ptr [rbp - 0x78]
    rax = t365;

    // 0x1426a9b79: add rax, qword ptr [rbp - 0x150]
    rax = t366;

    // 0x1426a9b80: add rax, qword ptr [rbp - 0x148]
    rax = t367;

    // 0x1426a9b87: add rax, qword ptr [rbp - 0x140]
    rax = v21848;

    // 0x1426a9b8e: mov rcx, rax
    rcx = v21856;

    // 0x1426a9b9b: add rax, rcx
    rax = t368;

    // 0x1426a9b9e: add rax, qword ptr [rbp - 0x138]
    rax = t369;

    // 0x1426a9bac: pop rbp
    rbp = v14859;

    // 0x1404540d6: mov rsp, r12
    rsp = v21812;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19705;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v20018;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v20195;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13462;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13524;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v21399;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v21472;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14186;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v21511;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v21570;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v21629;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v21668;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v21687;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14006e4f5: mov r9, rdx
    r9 = v21966;

    // 0x14006e4f8: mov rsi, rcx
    rsi = v21910;

    // 0x14006e505: mov rax, r9
    rax = v22020;

    // 0x14006e508: imul rax, rdx
    rax = t370;

    // 0x14006e50c: mov r8, rax
    r8 = v22028;

    // 0x14006e50f: shr r8, 0x20
    r8 = t371;

    // 0x14006e513: mov rcx, rax
    rcx = v22028;

    // 0x14006e516: shr rcx, 0x3c
    rcx = t372;

    // 0x14006e51a: shr r8, cl
    r8 = t373;

    // 0x14006e625: pop rdi
    rdi = v21962;

    // 0x14006e626: pop rsi
    rsi = v21930;

    // 0x14038d0ae: pop rax
    rax = v22085;

    // 0x14038d0c9: pop rax
    rax = v22329;

    // 0x14038d18b: pop rbx
    rbx = v21960;

    // 0x14038d18c: pop rax
    rax = v22376;

    // 0x14038d16b: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x141c16dcf: mov rax, qword ptr [r12]
    rax = v22725;

    // 0x140b8bf9b: mov rbp, rsp
    rbp = v22818;

    // 0x140b8bf9e: sub rsp, 0x1b0
    rsp = 0x7fff001fec80;

    // 0x140b8bfa5: mov r15, qword ptr [r12 + 0xa8]
    r15 = v22363;

    // 0x140b8bfb1: mov r14, qword ptr [r12 + 0x198]
    r14 = v22779;

    // 0x140b8c041: sub r15, r11
    r15 = 0x380;

    // 0x140b8c061: mov rdx, qword ptr [r12]
    rdx = v22758;

    // 0x140b8c06c: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x140b8c079: mov rax, qword ptr [r12 + 8]
    rax = v22057;

    // 0x140b8c082: mov rax, qword ptr [r12 + 0x30]
    rax = v22050;

    // 0x140b8c08b: mov rdi, qword ptr [r12 + 0x48]
    rdi = v21920;

    // 0x140b8c097: mov rax, qword ptr [r12 + 0x50]
    rax = v21922;

    // 0x140b8c0a0: mov rdx, qword ptr [r12 + 0x88]
    rdx = v22103;

    // 0x140b8c0ac: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v22438;

    // 0x140b8c0bb: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v22020;

    // 0x140b8c0c7: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v22454;

    // 0x140b8c0d6: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v21944;

    // 0x140b8c0e5: mov rbx, qword ptr [r12 + 0x100]
    rbx = v21946;

    // 0x140b8c0f4: mov r8, qword ptr [r12 + 0x108]
    r8 = v21948;

    // 0x140b8c103: mov r10, qword ptr [r12 + 0x120]
    r10 = v21952;

    // 0x140b8c112: mov r8, qword ptr [r12 + 0x128]
    r8 = v21954;

    // 0x140b8c121: mov r13, qword ptr [r12 + 0x150]
    r13 = v22451;

    // 0x140b8c130: mov r9, qword ptr [r12 + 0x158]
    r9 = v22100;

    // 0x140b8c13f: mov r8, qword ptr [r12 + 0x170]
    r8 = v22024;

    // 0x140b8c1e2: mov rax, qword ptr [rbp - 0x48]
    rax = v23116;

    // 0x140b8c2a0: mov rax, qword ptr [rbp - 0x20]
    rax = v23064;

    // 0x140b8c312: mov r8, qword ptr [rbp - 0x88]
    r8 = v23129;

    // 0x140b8c323: mov rbx, qword ptr [rbp - 0x30]
    rbx = v22976;

    // 0x140b8c32b: sub r8, rsi
    r8 = v23783;

    // 0x140b8c348: mov r13, qword ptr [rbp - 0x18]
    r13 = v22840;

    // 0x140b8c36c: mov rax, rcx
    rax = v23006;

    // 0x140b8c373: add rdx, r10
    rdx = v23856;

    // 0x140b8c376: add rsi, r11
    rsi = v23008;

    // 0x140b8c38e: mov rdx, r11
    rdx = v23008;

    // 0x140b8c391: mov rdi, r11
    rdi = v23008;

    // 0x140b8c397: mov r9, rdx
    r9 = v23914;

    // 0x140b8c3aa: mov r9, r8
    r9 = v23934;

    // 0x140b8c3ad: imul r9, qword ptr [rbp - 0x28]
    r9 = v23942;

    // 0x140b8c3c2: sub r10, r9
    r10 = 0x74c6084fa4a51776;

    // 0x140b8c3db: imul r11, rbx
    r11 = 0x0;

    // 0x140b8c3df: sub r8, r11
    r8 = v23983;

    // 0x140b8c3e2: add rsi, r11
    rsi = v23999;

    // 0x140b8c3e9: add rsi, r8
    rsi = v24019;

    // 0x140b8c3f6: mov ecx, dword ptr [r8 + rsi]
    rcx = 0x281cd0e2;

    // 0x140b8c408: xor rsi, r14
    rsi = 0xbdc2af4e33337615;

    // 0x140b8c418: add r8, rdx
    r8 = 0xb4b0d1bdb7a0ad86;

    // 0x140b8c41b: mov dl, byte ptr [rbp - 1]
    rdx = 0x423d50b1cccc8601;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t395;
    *(uint8_t*)0x7fff001feece = t396;
    *(uint8_t*)0x7fff001feecd = t397;
    *(uint8_t*)0x7fff001feecc = t398;
    *(uint8_t*)0x7fff001feecb = t399;
    *(uint8_t*)0x7fff001feeca = t400;
    *(uint8_t*)0x7fff001feec9 = t401;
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
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t409;
    *(uint8_t*)0x7fff001fef2e = t410;
    *(uint8_t*)0x7fff001fef2d = t411;
    *(uint8_t*)0x7fff001fef2c = t412;
    *(uint8_t*)0x7fff001fef2b = t413;
    *(uint8_t*)0x7fff001fef2a = t414;
    *(uint8_t*)0x7fff001fef29 = t415;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t416;
    *(uint8_t*)0x7fff001fef3e = t417;
    *(uint8_t*)0x7fff001fef3d = t418;
    *(uint8_t*)0x7fff001fef3c = t419;
    *(uint8_t*)0x7fff001fef3b = t420;
    *(uint8_t*)0x7fff001fef3a = t421;
    *(uint8_t*)0x7fff001fef39 = t422;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t423;
    *(uint8_t*)0x7fff001fef46 = t424;
    *(uint8_t*)0x7fff001fef45 = t425;
    *(uint8_t*)0x7fff001fef44 = t426;
    *(uint8_t*)0x7fff001fef43 = t427;
    *(uint8_t*)0x7fff001fef42 = t428;
    *(uint8_t*)0x7fff001fef41 = t429;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t437;
    *(uint8_t*)0x7fff001fef96 = t438;
    *(uint8_t*)0x7fff001fef95 = t439;
    *(uint8_t*)0x7fff001fef94 = t440;
    *(uint8_t*)0x7fff001fef93 = t441;
    *(uint8_t*)0x7fff001fef92 = t442;
    *(uint8_t*)0x7fff001fef91 = t443;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t444;
    *(uint8_t*)0x7fff001fef9e = t445;
    *(uint8_t*)0x7fff001fef9d = t446;
    *(uint8_t*)0x7fff001fef9c = t447;
    *(uint8_t*)0x7fff001fef9b = t448;
    *(uint8_t*)0x7fff001fef9a = t449;
    *(uint8_t*)0x7fff001fef99 = t450;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t451;
    *(uint8_t*)0x7fff001fefb6 = t452;
    *(uint8_t*)0x7fff001fefb5 = t453;
    *(uint8_t*)0x7fff001fefb4 = t454;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403b9e46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141bae141: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141bae152: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424c641b: push rbp
    *(uint8_t*)0x7fff001fee37 = t430;
    *(uint8_t*)0x7fff001fee36 = t431;
    *(uint8_t*)0x7fff001fee35 = t432;
    *(uint8_t*)0x7fff001fee34 = t433;
    *(uint8_t*)0x7fff001fee33 = t434;
    *(uint8_t*)0x7fff001fee32 = t435;
    *(uint8_t*)0x7fff001fee31 = t436;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424c644d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1952468b999468f5;

    // 0x1424c6460: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1952468b999468f6;

    // 0x1424c6467: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x1424c6473: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v2849;

    // 0x1424c647e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1424c64af: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2794;

    // 0x1424c655d: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3044;

    // 0x1424c6576: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t458;
    *(uint8_t*)0x7fff001fecbe = t459;
    *(uint8_t*)0x7fff001fecbd = t460;
    *(uint8_t*)0x7fff001fecbc = t461;
    *(uint8_t*)0x7fff001fecbb = t462;
    *(uint8_t*)0x7fff001fecba = t463;
    *(uint8_t*)0x7fff001fecb9 = t464;
    *(uint64_t*)0x7fff001fecb8 = v3153;

    // 0x1424c6580: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t465;
    *(uint8_t*)0x7fff001fecee = t466;
    *(uint8_t*)0x7fff001feced = t467;
    *(uint8_t*)0x7fff001fecec = t468;
    *(uint8_t*)0x7fff001feceb = t469;
    *(uint8_t*)0x7fff001fecea = t470;
    *(uint8_t*)0x7fff001fece9 = t471;
    *(uint64_t*)0x7fff001fece8 = v3166;

    // 0x1424c659a: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = t472;
    *(uint8_t*)0x7fff001fec4e = t473;
    *(uint8_t*)0x7fff001fec4d = t474;
    *(uint8_t*)0x7fff001fec4c = t475;
    *(uint8_t*)0x7fff001fec4b = t476;
    *(uint8_t*)0x7fff001fec4a = t477;
    *(uint8_t*)0x7fff001fec49 = t478;
    *(uint64_t*)0x7fff001fec48 = v3190;

    // 0x1424c65b5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3218;

    // 0x1424c65fa: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1424c6605: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3318;

    // 0x1424c6611: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t479;
    *(uint8_t*)0x7fff001fecf6 = t480;
    *(uint8_t*)0x7fff001fecf5 = t481;
    *(uint8_t*)0x7fff001fecf4 = t482;
    *(uint8_t*)0x7fff001fecf3 = t483;
    *(uint8_t*)0x7fff001fecf2 = t484;
    *(uint8_t*)0x7fff001fecf1 = t485;
    *(uint64_t*)0x7fff001fecf0 = v3331;

    // 0x1424c661d: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x60;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x4;
    *(uint64_t*)0x7fff001fec58 = v3344;

    // 0x1424c662c: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t486;
    *(uint8_t*)0x7fff001fec56 = t487;
    *(uint8_t*)0x7fff001fec55 = t488;
    *(uint8_t*)0x7fff001fec54 = t489;
    *(uint8_t*)0x7fff001fec53 = t490;
    *(uint8_t*)0x7fff001fec52 = t491;
    *(uint8_t*)0x7fff001fec51 = t492;
    *(uint64_t*)0x7fff001fec50 = v3357;

    // 0x1424c663b: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint8_t*)0x7fff001fec23 = 0x40;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x3d;
    *(uint64_t*)0x7fff001fec20 = v3370;

    // 0x1424c664a: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3383;

    // 0x1424c6659: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t493;
    *(uint8_t*)0x7fff001fec3e = t494;
    *(uint8_t*)0x7fff001fec3d = t495;
    *(uint8_t*)0x7fff001fec3c = t496;
    *(uint8_t*)0x7fff001fec3b = t497;
    *(uint8_t*)0x7fff001fec3a = t498;
    *(uint8_t*)0x7fff001fec39 = t499;
    *(uint64_t*)0x7fff001fec38 = v3396;

    // 0x1424c6668: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3409;

    // 0x1424c6677: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = t500;
    *(uint8_t*)0x7fff001fec2e = t501;
    *(uint8_t*)0x7fff001fec2d = t502;
    *(uint8_t*)0x7fff001fec2c = t503;
    *(uint8_t*)0x7fff001fec2b = t504;
    *(uint8_t*)0x7fff001fec2a = t505;
    *(uint8_t*)0x7fff001fec29 = t506;
    *(uint64_t*)0x7fff001fec28 = v3422;

    // 0x1424c66a7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c66b5: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3475;

    // 0x1424c66b9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3233;

    // 0x1424c6768: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v2959;

    // 0x1424c67a4: mov qword ptr [rbp - 0x138], rbx
    *(uint64_t*)0x7fff001fecf8 = v3694;

    // 0x1424c67bf: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3800;

    // 0x1424c6804: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c6815: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3905;

    // 0x1424c68e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x95555cad9f376610;

    // 0x1424c6923: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6a977da86dae64c7;

    // 0x1424c693a: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v4008;

    // 0x1424c6970: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x7883e49f4502bd88;

    // 0x1424c697d: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v3953;

    // 0x1424c69ca: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4398;

    // 0x1424c6a40: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc9975577cd7fff2b;

    // 0x1424c6a83: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x386e4a9b6ca0f3f7;

    // 0x1424c6ac2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcc719852ca0fa925;

    // 0x1424c6ae7: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v4721;

    // 0x1424c6b72: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4891;

    // 0x1424c6b8d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4916;

    // 0x1424c6b9f: cmp rax, rdx
    *(bytes<0>*)<sym> = v4936;

    // 0x1424c6bc4: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v5004;

    // 0x1424c6bd1: cmp rax, 9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c6bdb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4945;

    // 0x1424c6be3: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5049;

    // 0x1424c6bfd: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5002;

    // 0x1424c6c08: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5106;

    // 0x1424c6c33: test r11, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c6c39: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5201;

    // 0x1424c6c3d: cmp rax, 9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c6c52: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5249;

    // 0x1424c6c59: cmp rcx, r11
    *(bytes<0>*)<sym> = v5249;

    // 0x1424c6c64: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5279;

    // 0x1424c6c71: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1424c6ced: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v5275;

    // 0x1424c6d98: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c6d9e: cmp al, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1424c6e3e: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5807;

    // 0x1424c6e67: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v5845;

    // 0x1424c6e80: mov dword ptr [rbp - 0x14], ecx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1424c6ec1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc838e05e90c7084e;

    // 0x1424c6ec8: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6079;

    // 0x1424c6ed3: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v6092;

    // 0x1424c6ee2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v6119;

    // 0x1424c6f78: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v6292;

    // 0x1424c6fb4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c6fe7: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c7008: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c700f: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c702c: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c7057: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c7062: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c7075: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c707d: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c70c7: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6867;

    // 0x1424c70d8: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v6888;

    // 0x1424c70e3: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v6907;

    // 0x1424c70fe: cmp rdi, rax
    *(bytes<0>*)<sym> = v6936;

    // 0x1424c7110: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v6958;

    // 0x1424c7117: cmp rcx, rax
    *(bytes<0>*)<sym> = v6958;

    // 0x1424c7124: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v6988;

    // 0x1424c713d: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v7025;

    // 0x1424c7147: cmp rax, rdi
    *(bytes<0>*)<sym> = v7025;

    // 0x1424c714e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7053;

    // 0x1424c725c: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6841;

    // 0x1424c726c: cmp r11, rsi
    *(bytes<0>*)<sym> = v7414;

    // 0x1424c727c: cmp rax, r11
    *(bytes<0>*)<sym> = v7455;

    // 0x1424c73b7: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c73bc: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c73cc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7920;

    // 0x1424c7448: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1424c7455: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v7953;

    // 0x1424c7484: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v8049;

    // 0x1424c749d: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8183;

    // 0x1424c74d4: mov qword ptr [r9 + rcx], r8
    *(uint64_t*)0x7fff001feca8 = v6857;

    // 0x1424c74f0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb4b0ab472eebcb6a;

    // 0x1424c74f7: mov dword ptr [rbp - 0x160], edi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1424c7501: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v8302;

    // 0x1424c7510: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v8329;

    // 0x1424c7552: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v8395;

    // 0x1424c7561: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8410;

    // 0x1424c75c1: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v8387;

    // 0x1424c75df: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7d52805fcb244669;

    // 0x1424c7622: cmp r11, rax
    *(bytes<0>*)<sym> = 0x9c365846b6d25ec7;

    // 0x1424c7662: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xe570e7854f939abf;

    // 0x1424c767a: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8757;

    // 0x1424c768f: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v8786;

    // 0x1424c76ac: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v8822;

    // 0x1424c76c1: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8856;

    // 0x1424c7730: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x25117384d2f7de6;

    // 0x1424c7773: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9fb79d9e1cfa506a;

    // 0x1424c77b2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6c7408bb8e8ff688;

    // 0x1424c77ce: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v9196;

    // 0x1424c77f1: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v9232;

    // 0x1424c782c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9293;

    // 0x1424c7851: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v9346;

    // 0x1424c785a: cmp rcx, rsi
    *(bytes<0>*)<sym> = v9316;

    // 0x1424c7860: cmp rsi, rax
    *(bytes<0>*)<sym> = v9323;

    // 0x1424c79e4: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9818;

    // 0x1424c79f8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeea2647a60a1c5fb;

    // 0x1424c7a13: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v9875;

    // 0x1424c7a41: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c7a52: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424c7a5c: cmp rcx, rax
    *(bytes<0>*)<sym> = v9999;

    // 0x1424c7a6b: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1424c7a79: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v10050;

    // 0x1424c7bbe: mov dword ptr [rbp - 0x15c], r15d
    *(uint32_t*)0x7fff001fecd4 = 0x1;

    // 0x1424c7bcd: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v10511;

    // 0x1424c7c19: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10604;

    // 0x1424c7c42: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v10651;

    // 0x1424c7c5a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t507;
    *(uint8_t*)0x7fff001fee16 = t508;
    *(uint8_t*)0x7fff001fee15 = t509;
    *(uint8_t*)0x7fff001fee14 = t510;
    *(uint8_t*)0x7fff001fee13 = t511;
    *(uint8_t*)0x7fff001fee12 = t512;
    *(uint8_t*)0x7fff001fee11 = t513;
    *(uint64_t*)0x7fff001fee10 = v10688;

    // 0x1424c7c95: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10758;

    // 0x1424c7d92: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2283d81ecff4f6b;

    // 0x1424c7da6: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v11070;

    // 0x1424c7f00: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11462;

    // 0x1424c7f27: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v11510;

    // 0x1424c7f6c: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v11597;

    // 0x1424c7fb6: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v11691;

    // 0x1424c800f: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001fecaf = t514;
    *(uint8_t*)0x7fff001fecae = t515;
    *(uint8_t*)0x7fff001fecad = t516;
    *(uint8_t*)0x7fff001fecac = t517;
    *(uint8_t*)0x7fff001fecab = t518;
    *(uint8_t*)0x7fff001fecaa = t519;
    *(uint8_t*)0x7fff001feca9 = t520;
    *(uint64_t*)0x7fff001feca8 = v11791;

    // 0x1424c8023: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v11822;

    // 0x1424c802a: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v11842;

    // 0x1424c808f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v11965;

    // 0x1424c809d: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1424c80a3: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v11996;

    // 0x1424c8110: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v12117;

    // 0x1424c8144: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v12181;

    // 0x1424c8181: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v12265;

    // 0x1424c81de: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v12380;

    // 0x1424c8233: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe23300ce263b8de;

    // 0x1424c827c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd72f31f0508ba799;

    // 0x1424c82bd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xaea1a0a951bbe54a;

    // 0x1424c8319: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v12736;

    // 0x1424c836a: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v12864;

    // 0x1424c8389: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12896;

    // 0x1424c839b: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v12920;

    // 0x1424c83ee: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v13032;

    // 0x1424c8418: mov qword ptr [r14], rsi
    *(uint64_t*)0x7fff001fee40 = v12872;

    // 0x1424c841b: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t521;
    *(uint8_t*)0x7fff001fee76 = t522;
    *(uint8_t*)0x7fff001fee75 = t523;
    *(uint8_t*)0x7fff001fee74 = t524;
    *(uint8_t*)0x7fff001fee73 = t525;
    *(uint8_t*)0x7fff001fee72 = t526;
    *(uint8_t*)0x7fff001fee71 = t527;
    *(uint64_t*)0x7fff001fee70 = v13064;

    // 0x1424c8435: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13102;

    // 0x1424c8444: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v13119;

    // 0x1424c8459: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v13136;

    // 0x1424c84c5: mov qword ptr [rbp - 0x100], r13
    *(uint64_t*)0x7fff001fed30 = v12667;

    // 0x1424c84e6: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v13050;

    // 0x1424c84f4: mov qword ptr [r14 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v13325;

    // 0x1424c852a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13371;

    // 0x1424c8547: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v13401;

    // 0x1424c8559: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v13418;

    // 0x1424c857b: mov qword ptr [r14 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t528;
    *(uint8_t*)0x7fff001fee96 = t529;
    *(uint8_t*)0x7fff001fee95 = t530;
    *(uint8_t*)0x7fff001fee94 = t531;
    *(uint8_t*)0x7fff001fee93 = t532;
    *(uint8_t*)0x7fff001fee92 = t533;
    *(uint8_t*)0x7fff001fee91 = t534;
    *(uint64_t*)0x7fff001fee90 = v13462;

    // 0x1424c85b8: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t535;
    *(uint8_t*)0x7fff001feece = t536;
    *(uint8_t*)0x7fff001feecd = t537;
    *(uint8_t*)0x7fff001feecc = t538;
    *(uint8_t*)0x7fff001feecb = t539;
    *(uint8_t*)0x7fff001feeca = t540;
    *(uint8_t*)0x7fff001feec9 = t541;
    *(uint64_t*)0x7fff001feec8 = v13524;

    // 0x1424c85f7: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v13585;

    // 0x1424c8638: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13656;

    // 0x1424c864d: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v13689;

    // 0x1424c86b7: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v13796;

    // 0x1424c86c6: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v13820;

    // 0x1424c86de: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13853;

    // 0x1424c8778: mov qword ptr [r11 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v14063;

    // 0x1424c87dd: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t542;
    *(uint8_t*)0x7fff001fef46 = t543;
    *(uint8_t*)0x7fff001fef45 = t544;
    *(uint8_t*)0x7fff001fef44 = t545;
    *(uint8_t*)0x7fff001fef43 = t546;
    *(uint8_t*)0x7fff001fef42 = t547;
    *(uint8_t*)0x7fff001fef41 = t548;
    *(uint64_t*)0x7fff001fef40 = v14186;

    // 0x1424c8872: mov qword ptr [r11 + 0x108], rax
    *(uint64_t*)0x7fff001fef48 = v14371;

    // 0x1424c8899: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t549;
    *(uint8_t*)0x7fff001fef66 = t550;
    *(uint8_t*)0x7fff001fef65 = t551;
    *(uint8_t*)0x7fff001fef64 = t552;
    *(uint8_t*)0x7fff001fef63 = t553;
    *(uint8_t*)0x7fff001fef62 = t554;
    *(uint8_t*)0x7fff001fef61 = t555;
    *(uint64_t*)0x7fff001fef60 = v14404;

    // 0x1424c88bc: mov qword ptr [r11 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v14435;

    // 0x1424c8954: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t556;
    *(uint8_t*)0x7fff001fef96 = t557;
    *(uint8_t*)0x7fff001fef95 = t558;
    *(uint8_t*)0x7fff001fef94 = t559;
    *(uint8_t*)0x7fff001fef93 = t560;
    *(uint8_t*)0x7fff001fef92 = t561;
    *(uint8_t*)0x7fff001fef91 = t562;
    *(uint64_t*)0x7fff001fef90 = v14607;

    // 0x1424c89ce: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14778;

    // 0x1426a8583: push rbp
    *(uint8_t*)0x7fff001fee37 = t563;
    *(uint8_t*)0x7fff001fee36 = t564;
    *(uint8_t*)0x7fff001fee35 = t565;
    *(uint8_t*)0x7fff001fee34 = t566;
    *(uint8_t*)0x7fff001fee33 = t567;
    *(uint8_t*)0x7fff001fee32 = t568;
    *(uint8_t*)0x7fff001fee31 = t569;
    *(uint64_t*)0x7fff001fee30 = v14859;

    // 0x1426a8592: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x6;
    *(uint8_t*)0x7fff001fed36 = 0x30;
    *(uint8_t*)0x7fff001fed35 = 0x27;
    *(uint8_t*)0x7fff001fed34 = 0xe;
    *(uint8_t*)0x7fff001fed33 = 0x67;
    *(uint8_t*)0x7fff001fed32 = 0xca;
    *(uint8_t*)0x7fff001fed31 = 0xb3;
    *(uint64_t*)0x7fff001fed30 = v14886;

    // 0x1426a859e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t570;
    *(uint8_t*)0x7fff001fed76 = t571;
    *(uint8_t*)0x7fff001fed75 = t572;
    *(uint8_t*)0x7fff001fed74 = t573;
    *(uint8_t*)0x7fff001fed73 = t574;
    *(uint8_t*)0x7fff001fed72 = t575;
    *(uint8_t*)0x7fff001fed71 = t576;
    *(uint64_t*)0x7fff001fed70 = v14899;

    // 0x1426a85aa: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t577;
    *(uint8_t*)0x7fff001fed6e = t578;
    *(uint8_t*)0x7fff001fed6d = t579;
    *(uint8_t*)0x7fff001fed6c = t580;
    *(uint8_t*)0x7fff001fed6b = t581;
    *(uint8_t*)0x7fff001fed6a = t582;
    *(uint8_t*)0x7fff001fed69 = t583;
    *(uint64_t*)0x7fff001fed68 = v14912;

    // 0x1426a85b6: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v14925;

    // 0x1426a85ca: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v14940;

    // 0x1426a85e7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2218763a61d6d48e;

    // 0x1426a85f0: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v14979;

    // 0x1426a85fb: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v14938;

    // 0x1426a8602: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15007;

    // 0x1426a861b: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t584;
    *(uint8_t*)0x7fff001fec9e = t585;
    *(uint8_t*)0x7fff001fec9d = t586;
    *(uint8_t*)0x7fff001fec9c = t587;
    *(uint8_t*)0x7fff001fec9b = t588;
    *(uint8_t*)0x7fff001fec9a = t589;
    *(uint8_t*)0x7fff001fec99 = t590;
    *(uint64_t*)0x7fff001fec98 = v15044;

    // 0x1426a8634: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v15077;

    // 0x1426a8643: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t591;
    *(uint8_t*)0x7fff001feca6 = t592;
    *(uint8_t*)0x7fff001feca5 = t593;
    *(uint8_t*)0x7fff001feca4 = t594;
    *(uint8_t*)0x7fff001feca3 = t595;
    *(uint8_t*)0x7fff001feca2 = t596;
    *(uint8_t*)0x7fff001feca1 = t597;
    *(uint64_t*)0x7fff001feca0 = v15090;

    // 0x1426a8652: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v15103;

    // 0x1426a8661: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v15116;

    // 0x1426a866d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t598;
    *(uint8_t*)0x7fff001fedce = t599;
    *(uint8_t*)0x7fff001fedcd = t600;
    *(uint8_t*)0x7fff001fedcc = t601;
    *(uint8_t*)0x7fff001fedcb = t602;
    *(uint8_t*)0x7fff001fedca = t603;
    *(uint8_t*)0x7fff001fedc9 = t604;
    *(uint64_t*)0x7fff001fedc8 = v15129;

    // 0x1426a8679: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v15142;

    // 0x1426a8688: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t605;
    *(uint8_t*)0x7fff001fed46 = t606;
    *(uint8_t*)0x7fff001fed45 = t607;
    *(uint8_t*)0x7fff001fed44 = t608;
    *(uint8_t*)0x7fff001fed43 = t609;
    *(uint8_t*)0x7fff001fed42 = t610;
    *(uint8_t*)0x7fff001fed41 = t611;
    *(uint64_t*)0x7fff001fed40 = v15155;

    // 0x1426a8697: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t612;
    *(uint8_t*)0x7fff001fed7e = t613;
    *(uint8_t*)0x7fff001fed7d = t614;
    *(uint8_t*)0x7fff001fed7c = t615;
    *(uint8_t*)0x7fff001fed7b = t616;
    *(uint8_t*)0x7fff001fed7a = t617;
    *(uint8_t*)0x7fff001fed79 = t618;
    *(uint64_t*)0x7fff001fed78 = v15168;

    // 0x1426a86a6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t619;
    *(uint8_t*)0x7fff001fed56 = t620;
    *(uint8_t*)0x7fff001fed55 = t621;
    *(uint8_t*)0x7fff001fed54 = t622;
    *(uint8_t*)0x7fff001fed53 = t623;
    *(uint8_t*)0x7fff001fed52 = t624;
    *(uint8_t*)0x7fff001fed51 = t625;
    *(uint64_t*)0x7fff001fed50 = v15181;

    // 0x1426a86e4: cmp rax, 4
    *(bytes<0>*)<sym> = 0x23ce323c00;

    // 0x1426a8700: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15260;

    // 0x1426a870b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v15281;

    // 0x1426a8712: cmp rax, 9
    *(bytes<0>*)<sym> = 0x23ce323c00;

    // 0x1426a871c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v15309;

    // 0x1426a8763: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v15215;

    // 0x1426a8776: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v15425;

    // 0x1426a8780: cmp rdx, 1
    *(bytes<0>*)<sym> = 0x5c31cdc3ff;

    // 0x1426a878b: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v15206;

    // 0x1426a8792: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x5c31cdc400;

    // 0x1426a87a9: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v14849;

    // 0x1426a88d0: sub eax, edx
    *(bytes<0>*)<sym> = t626;

    // 0x1426a88e8: cmp rcx, 1
    *(bytes<0>*)<sym> = t627;

    // 0x1426a88ec: adc eax, -1
    *(bytes<0>*)<sym> = t628;

    // 0x1426a88f9: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t629;
    *(uint8_t*)0x7fff001fee1e = t630;
    *(uint8_t*)0x7fff001fee1d = t631;
    *(uint8_t*)0x7fff001fee1c = t632;
    *(uint8_t*)0x7fff001fee1b = t633;
    *(uint8_t*)0x7fff001fee1a = t634;
    *(uint8_t*)0x7fff001fee19 = t635;
    *(uint64_t*)0x7fff001fee18 = v15921;

    // 0x1426a8905: cmp rcx, rdi
    *(bytes<0>*)<sym> = t636;

    // 0x1426a8913: cmp rdx, rdi
    *(bytes<0>*)<sym> = t637;

    // 0x1426a8916: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t638;
    *(uint8_t*)0x7fff001feda6 = t639;
    *(uint8_t*)0x7fff001feda5 = t640;
    *(uint8_t*)0x7fff001feda4 = t641;
    *(uint8_t*)0x7fff001feda3 = t642;
    *(uint8_t*)0x7fff001feda2 = t643;
    *(uint8_t*)0x7fff001feda1 = t644;
    *(uint64_t*)0x7fff001feda0 = v16013;

    // 0x1426a891d: lea r14d, [rax + rsi]
    *(bytes<0>*)<sym> = t645;

    // 0x1426a8921: adc eax, esi
    *(bytes<0>*)<sym> = t646;

    // 0x1426a8923: shr eax, 0x18
    *(bytes<0>*)<sym> = t647;

    // 0x1426a8926: and eax, 1
    *(bytes<0>*)<sym> = t648;

    // 0x1426a8930: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t649;
    *(uint8_t*)0x7fff001fedbe = t650;
    *(uint8_t*)0x7fff001fedbd = t651;
    *(uint8_t*)0x7fff001fedbc = t652;
    *(uint8_t*)0x7fff001fedbb = t653;
    *(uint8_t*)0x7fff001fedba = t654;
    *(uint8_t*)0x7fff001fedb9 = t655;
    *(uint64_t*)0x7fff001fedb8 = v16101;

    // 0x1426a8a45: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v16463;

    // 0x1426a8a4c: movzx eax, r8b
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x1426a8a50: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t658;
    *(uint8_t*)0x7fff001fed4e = t659;
    *(uint8_t*)0x7fff001fed4d = t660;
    *(uint8_t*)0x7fff001fed4c = t661;
    *(uint8_t*)0x7fff001fed4b = t662;
    *(uint8_t*)0x7fff001fed4a = t663;
    *(uint8_t*)0x7fff001fed49 = t664;
    *(uint64_t*)0x7fff001fed48 = v16478;

    // 0x1426a8a5c: movzx eax, al
    *(bytes<0>*)<sym> = t657;

    // 0x1426a8a5f: and eax, 1
    *(bytes<0>*)<sym> = t665;

    // 0x1426a8b1b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v16644;

    // 0x1426a8b41: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16753;

    // 0x1426a8b4d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v16768;

    // 0x1426a8bad: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16884;

    // 0x1426a8bb5: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v16544;

    // 0x1426a8bd3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xffffffdc31cdc400;

    // 0x1426a8be8: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v16955;

    // 0x1426a8bef: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x23ce323c01;

    // 0x1426a8bfa: mov qword ptr [rbp - 0x170], r11
    *(uint64_t*)0x7fff001fecc0 = v16985;

    // 0x1426a8c13: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v17028;

    // 0x1426a8c17: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x23ce323c00;

    // 0x1426a8c1f: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v17054;

    // 0x1426a8c67: cmp qword ptr [rbp - 0x90], rdi
    *(bytes<0>*)<sym> = t666;

    // 0x1426a8c78: cmp rcx, rdi
    *(bytes<0>*)<sym> = t667;

    // 0x1426a8c7b: lea esi, [r14 + rdx]
    *(bytes<0>*)<sym> = t668;

    // 0x1426a8c7f: adc r14d, edx
    *(bytes<0>*)<sym> = t669;

    // 0x1426a8c82: shr r14d, 0x18
    *(bytes<0>*)<sym> = t670;

    // 0x1426a8c86: and r14d, 1
    *(bytes<0>*)<sym> = t671;

    // 0x1426a8d9e: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v17588;

    // 0x1426a8dc3: movzx edx, r12b
    *(bytes<0>*)<sym> = t672;
    *(bytes<0>*)<sym> = t673;

    // 0x1426a8dcd: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t674;
    *(uint8_t*)0x7fff001fecd6 = t675;
    *(uint8_t*)0x7fff001fecd5 = t676;
    *(uint8_t*)0x7fff001fecd4 = t677;
    *(uint8_t*)0x7fff001fecd3 = t678;
    *(uint8_t*)0x7fff001fecd2 = t679;
    *(uint8_t*)0x7fff001fecd1 = t680;
    *(uint64_t*)0x7fff001fecd0 = v17642;

    // 0x1426a8e7a: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fec88 = v17832;

    // 0x1426a8e81: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v17832;

    // 0x1426a8ec7: mov dword ptr [r8 + rdi], esi
    *(uint32_t*)0x7fff001fec88 = 0x436acedc;

    // 0x1426a8f4e: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x6;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v18077;

    // 0x1426a8f89: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v18149;

    // 0x1426a8f9d: mov dword ptr [rbp - 0x104], eax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1426a8fc3: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v18214;

    // 0x1426a8fd6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v18234;

    // 0x1426a8fe1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v18191;

    // 0x1426a90b1: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v18497;

    // 0x1426a90bc: movzx edi, dil
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x1426a90c0: and edi, 1
    *(bytes<0>*)<sym> = t683;

    // 0x1426a90c3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t684;
    *(uint8_t*)0x7fff001fede6 = t685;
    *(uint8_t*)0x7fff001fede5 = t686;
    *(uint8_t*)0x7fff001fede4 = t687;
    *(uint8_t*)0x7fff001fede3 = t688;
    *(uint8_t*)0x7fff001fede2 = t689;
    *(uint8_t*)0x7fff001fede1 = t690;
    *(uint64_t*)0x7fff001fede0 = v18527;

    // 0x1426a90ce: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t691;
    *(uint8_t*)0x7fff001fee26 = t692;
    *(uint8_t*)0x7fff001fee25 = t693;
    *(uint8_t*)0x7fff001fee24 = t694;
    *(uint8_t*)0x7fff001fee23 = t688;
    *(uint8_t*)0x7fff001fee22 = t689;
    *(uint8_t*)0x7fff001fee21 = t690;
    *(uint64_t*)0x7fff001fee20 = v18545;

    // 0x1426a90d5: and r11d, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x1426a90d8: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t696;
    *(uint8_t*)0x7fff001feda6 = t697;
    *(uint8_t*)0x7fff001feda5 = t698;
    *(uint8_t*)0x7fff001feda4 = t699;
    *(uint8_t*)0x7fff001feda3 = t700;
    *(uint8_t*)0x7fff001feda2 = t701;
    *(uint8_t*)0x7fff001feda1 = t702;
    *(uint64_t*)0x7fff001feda0 = v18566;

    // 0x1426a90e2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t703;
    *(uint8_t*)0x7fff001fedbe = t704;
    *(uint8_t*)0x7fff001fedbd = t705;
    *(uint8_t*)0x7fff001fedbc = t706;
    *(uint8_t*)0x7fff001fedbb = t707;
    *(uint8_t*)0x7fff001fedba = t708;
    *(uint8_t*)0x7fff001fedb9 = t709;
    *(uint64_t*)0x7fff001fedb8 = v18584;

    // 0x1426a912e: cmp r14, rcx
    *(bytes<0>*)<sym> = t710;

    // 0x1426a9139: and ecx, ebx
    *(bytes<0>*)<sym> = t711;

    // 0x1426a913e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t712;
    *(uint8_t*)0x7fff001fedd6 = t713;
    *(uint8_t*)0x7fff001fedd5 = t714;
    *(uint8_t*)0x7fff001fedd4 = t715;
    *(uint8_t*)0x7fff001fedd3 = t716;
    *(uint8_t*)0x7fff001fedd2 = t717;
    *(uint8_t*)0x7fff001fedd1 = t718;
    *(uint64_t*)0x7fff001fedd0 = v18697;

    // 0x1426a9171: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t719;
    *(uint8_t*)0x7fff001fecce = t720;
    *(uint8_t*)0x7fff001feccd = t721;
    *(uint8_t*)0x7fff001feccc = t722;
    *(uint8_t*)0x7fff001feccb = t723;
    *(uint8_t*)0x7fff001fecca = t724;
    *(uint8_t*)0x7fff001fecc9 = t725;
    *(uint64_t*)0x7fff001fecc8 = v18768;

    // 0x1426a92aa: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v19116;

    // 0x1426a9317: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t726;
    *(uint8_t*)0x7fff001fecfe = t727;
    *(uint8_t*)0x7fff001fecfd = t728;
    *(uint8_t*)0x7fff001fecfc = t729;
    *(uint8_t*)0x7fff001fecfb = t730;
    *(uint8_t*)0x7fff001fecfa = t731;
    *(uint8_t*)0x7fff001fecf9 = t732;
    *(uint64_t*)0x7fff001fecf8 = v19261;

    // 0x1426a93a2: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0xbf;
    *(uint8_t*)0x7fff001fed95 = 0xe3;
    *(uint8_t*)0x7fff001fed94 = 0x66;
    *(uint8_t*)0x7fff001fed93 = 0xc3;
    *(uint8_t*)0x7fff001fed92 = 0x2b;
    *(uint8_t*)0x7fff001fed91 = 0x19;
    *(uint64_t*)0x7fff001fed90 = v19362;

    // 0x1426a93b8: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v19395;

    // 0x1426a93c0: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19414;

    // 0x1426a93cd: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x9f;
    *(uint8_t*)0x7fff001fed06 = 0xe3;
    *(uint8_t*)0x7fff001fed05 = 0x59;
    *(uint8_t*)0x7fff001fed04 = 0xf6;
    *(uint8_t*)0x7fff001fed03 = 0xbc;
    *(uint8_t*)0x7fff001fed02 = 0xb4;
    *(uint8_t*)0x7fff001fed01 = 0xb1;
    *(uint64_t*)0x7fff001fed00 = v19437;

    // 0x1426a93d7: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v19456;

    // 0x1426a93e9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t733;
    *(uint8_t*)0x7fff001fedee = t734;
    *(uint8_t*)0x7fff001feded = t735;
    *(uint8_t*)0x7fff001fedec = t736;
    *(uint8_t*)0x7fff001fedeb = t737;
    *(uint8_t*)0x7fff001fedea = t738;
    *(uint8_t*)0x7fff001fede9 = t739;
    *(uint64_t*)0x7fff001fede8 = v19487;

    // 0x1426a93f4: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t740;
    *(uint8_t*)0x7fff001fecde = t741;
    *(uint8_t*)0x7fff001fecdd = t742;
    *(uint8_t*)0x7fff001fecdc = t743;
    *(uint8_t*)0x7fff001fecdb = t744;
    *(uint8_t*)0x7fff001fecda = t745;
    *(uint8_t*)0x7fff001fecd9 = t746;
    *(uint64_t*)0x7fff001fecd8 = v19510;

    // 0x1426a9410: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19539;

    // 0x1426a9421: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t747;
    *(uint8_t*)0x7fff001fedbe = t748;
    *(uint8_t*)0x7fff001fedbd = t749;
    *(uint8_t*)0x7fff001fedbc = t750;
    *(uint8_t*)0x7fff001fedbb = t751;
    *(uint8_t*)0x7fff001fedba = t752;
    *(uint8_t*)0x7fff001fedb9 = t753;
    *(uint64_t*)0x7fff001fedb8 = v19564;

    // 0x1426a943d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t754;
    *(uint8_t*)0x7fff001fece6 = t755;
    *(uint8_t*)0x7fff001fece5 = t756;
    *(uint8_t*)0x7fff001fece4 = t757;
    *(uint8_t*)0x7fff001fece3 = t758;
    *(uint8_t*)0x7fff001fece2 = t759;
    *(uint8_t*)0x7fff001fece1 = t760;
    *(uint64_t*)0x7fff001fece0 = v19599;

    // 0x1426a945f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t761;
    *(uint8_t*)0x7fff001fecee = t762;
    *(uint8_t*)0x7fff001feced = t763;
    *(uint8_t*)0x7fff001fecec = t764;
    *(uint8_t*)0x7fff001feceb = t765;
    *(uint8_t*)0x7fff001fecea = t766;
    *(uint8_t*)0x7fff001fece9 = t767;
    *(uint64_t*)0x7fff001fece8 = v19634;

    // 0x1426a947a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v19667;

    // 0x1426a94a3: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t768;
    *(uint8_t*)0x7fff001fee46 = t769;
    *(uint8_t*)0x7fff001fee45 = t770;
    *(uint8_t*)0x7fff001fee44 = t771;
    *(uint8_t*)0x7fff001fee43 = t772;
    *(uint8_t*)0x7fff001fee42 = t773;
    *(uint8_t*)0x7fff001fee41 = t774;
    *(uint64_t*)0x7fff001fee40 = v19269;

    // 0x1426a94a7: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t775;
    *(uint8_t*)0x7fff001fee4e = t776;
    *(uint8_t*)0x7fff001fee4d = t777;
    *(uint8_t*)0x7fff001fee4c = t778;
    *(uint8_t*)0x7fff001fee4b = t779;
    *(uint8_t*)0x7fff001fee4a = t780;
    *(uint8_t*)0x7fff001fee49 = t781;
    *(uint64_t*)0x7fff001fee48 = v19705;

    // 0x1426a9583: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v19682;

    // 0x1426a9591: mov qword ptr [r13 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t782;
    *(uint8_t*)0x7fff001fee76 = t783;
    *(uint8_t*)0x7fff001fee75 = t784;
    *(uint8_t*)0x7fff001fee74 = t785;
    *(uint8_t*)0x7fff001fee73 = t786;
    *(uint8_t*)0x7fff001fee72 = t787;
    *(uint8_t*)0x7fff001fee71 = t788;
    *(uint64_t*)0x7fff001fee70 = v20018;

    // 0x1426a962c: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t789;
    *(uint8_t*)0x7fff001fee8e = t790;
    *(uint8_t*)0x7fff001fee8d = t791;
    *(uint8_t*)0x7fff001fee8c = t792;
    *(uint8_t*)0x7fff001fee8b = t793;
    *(uint8_t*)0x7fff001fee8a = t794;
    *(uint8_t*)0x7fff001fee89 = t795;
    *(uint64_t*)0x7fff001fee88 = v20195;

    // 0x1426a9670: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t796;
    *(uint8_t*)0x7fff001fee16 = t797;
    *(uint8_t*)0x7fff001fee15 = t798;
    *(uint8_t*)0x7fff001fee14 = t799;
    *(uint8_t*)0x7fff001fee13 = t800;
    *(uint8_t*)0x7fff001fee12 = t801;
    *(uint8_t*)0x7fff001fee11 = t802;
    *(uint64_t*)0x7fff001fee10 = v20269;

    // 0x1426a9682: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t803;
    *(uint8_t*)0x7fff001fedae = t804;
    *(uint8_t*)0x7fff001fedad = t805;
    *(uint8_t*)0x7fff001fedac = t806;
    *(uint8_t*)0x7fff001fedab = t807;
    *(uint8_t*)0x7fff001fedaa = t808;
    *(uint8_t*)0x7fff001feda9 = t809;
    *(uint64_t*)0x7fff001feda8 = v20286;

    // 0x1426a96a1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t810;
    *(uint8_t*)0x7fff001fedce = t811;
    *(uint8_t*)0x7fff001fedcd = t812;
    *(uint8_t*)0x7fff001fedcc = t813;
    *(uint8_t*)0x7fff001fedcb = t814;
    *(uint8_t*)0x7fff001fedca = t815;
    *(uint8_t*)0x7fff001fedc9 = t816;
    *(uint64_t*)0x7fff001fedc8 = v20313;

    // 0x1426a96e0: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t817;
    *(uint8_t*)0x7fff001fed6e = t818;
    *(uint8_t*)0x7fff001fed6d = t819;
    *(uint8_t*)0x7fff001fed6c = t820;
    *(uint8_t*)0x7fff001fed6b = t821;
    *(uint8_t*)0x7fff001fed6a = t822;
    *(uint8_t*)0x7fff001fed69 = t823;
    *(uint64_t*)0x7fff001fed68 = v20376;

    // 0x1426a9712: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v20438;

    // 0x1426a9727: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v20455;

    // 0x1426a974a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v20484;

    // 0x1426a977e: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v20541;

    // 0x1426a9788: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v20560;

    // 0x1426a979a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v20597;

    // 0x1426a97a4: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xb9;
    *(uint8_t*)0x7fff001fed3e = 0xa;
    *(uint8_t*)0x7fff001fed3d = 0x1c;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0xce;
    *(uint8_t*)0x7fff001fed3a = 0x32;
    *(uint8_t*)0x7fff001fed39 = 0x3c;
    *(uint64_t*)0x7fff001fed38 = v20231;

    // 0x1426a97af: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v20627;

    // 0x1426a97f5: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v20680;

    // 0x1426a9800: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v20697;

    // 0x1426a9820: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t824;
    *(uint8_t*)0x7fff001fede6 = t825;
    *(uint8_t*)0x7fff001fede5 = t826;
    *(uint8_t*)0x7fff001fede4 = t827;
    *(uint8_t*)0x7fff001fede3 = t828;
    *(uint8_t*)0x7fff001fede2 = t829;
    *(uint8_t*)0x7fff001fede1 = t830;
    *(uint64_t*)0x7fff001fede0 = v20735;

    // 0x1426a9857: sub qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t831;
    *(uint8_t*)0x7fff001fee06 = t832;
    *(uint8_t*)0x7fff001fee05 = t833;
    *(uint8_t*)0x7fff001fee04 = t834;
    *(uint8_t*)0x7fff001fee03 = t835;
    *(uint8_t*)0x7fff001fee02 = t836;
    *(uint8_t*)0x7fff001fee01 = t837;
    *(uint64_t*)0x7fff001fee00 = t320;

    // 0x1426a9869: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t838;
    *(uint8_t*)0x7fff001fedce = t839;
    *(uint8_t*)0x7fff001fedcd = t840;
    *(uint8_t*)0x7fff001fedcc = t841;
    *(uint8_t*)0x7fff001fedcb = t842;
    *(uint8_t*)0x7fff001fedca = t843;
    *(uint8_t*)0x7fff001fedc9 = t844;
    *(uint64_t*)0x7fff001fedc8 = v20839;

    // 0x1426a987f: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t845;
    *(uint8_t*)0x7fff001fedde = t846;
    *(uint8_t*)0x7fff001feddd = t847;
    *(uint8_t*)0x7fff001feddc = t848;
    *(uint8_t*)0x7fff001feddb = t849;
    *(uint8_t*)0x7fff001fedda = t850;
    *(uint8_t*)0x7fff001fedd9 = t851;
    *(uint64_t*)0x7fff001fedd8 = v20874;

    // 0x1426a9889: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t852;
    *(uint8_t*)0x7fff001fee16 = t853;
    *(uint8_t*)0x7fff001fee15 = t854;
    *(uint8_t*)0x7fff001fee14 = t855;
    *(uint8_t*)0x7fff001fee13 = t856;
    *(uint8_t*)0x7fff001fee12 = t857;
    *(uint8_t*)0x7fff001fee11 = t858;
    *(uint64_t*)0x7fff001fee10 = t324;

    // 0x1426a988d: add qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t859;
    *(uint8_t*)0x7fff001fedae = t860;
    *(uint8_t*)0x7fff001fedad = t861;
    *(uint8_t*)0x7fff001fedac = t862;
    *(uint8_t*)0x7fff001fedab = t863;
    *(uint8_t*)0x7fff001fedaa = t864;
    *(uint8_t*)0x7fff001feda9 = t865;
    *(uint64_t*)0x7fff001feda8 = t327;

    // 0x1426a989f: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t866;
    *(uint8_t*)0x7fff001fedf6 = t867;
    *(uint8_t*)0x7fff001fedf5 = t868;
    *(uint8_t*)0x7fff001fedf4 = t869;
    *(uint8_t*)0x7fff001fedf3 = t870;
    *(uint8_t*)0x7fff001fedf2 = t871;
    *(uint8_t*)0x7fff001fedf1 = t872;
    *(uint64_t*)0x7fff001fedf0 = v20943;

    // 0x1426a98ad: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t873;
    *(uint8_t*)0x7fff001fee26 = t874;
    *(uint8_t*)0x7fff001fee25 = t875;
    *(uint8_t*)0x7fff001fee24 = t876;
    *(uint8_t*)0x7fff001fee23 = t877;
    *(uint8_t*)0x7fff001fee22 = t878;
    *(uint8_t*)0x7fff001fee21 = t879;
    *(uint64_t*)0x7fff001fee20 = v20974;

    // 0x1426a98bb: add qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t880;
    *(uint8_t*)0x7fff001fee0e = t881;
    *(uint8_t*)0x7fff001fee0d = t882;
    *(uint8_t*)0x7fff001fee0c = t883;
    *(uint8_t*)0x7fff001fee0b = t884;
    *(uint8_t*)0x7fff001fee0a = t885;
    *(uint8_t*)0x7fff001fee09 = t886;
    *(uint64_t*)0x7fff001fee08 = v20966;

    // 0x1426a9908: movzx r10d, al
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x1426a990c: and r10d, 1
    *(bytes<0>*)<sym> = t889;

    // 0x1426a9914: or r10d, esi
    *(bytes<0>*)<sym> = t890;

    // 0x1426a9922: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t891;
    *(uint8_t*)0x7fff001fedfe = t892;
    *(uint8_t*)0x7fff001fedfd = t893;
    *(uint8_t*)0x7fff001fedfc = t894;
    *(uint8_t*)0x7fff001fedfb = t895;
    *(uint8_t*)0x7fff001fedfa = t896;
    *(uint8_t*)0x7fff001fedf9 = t897;
    *(uint64_t*)0x7fff001fedf8 = v21113;

    // 0x1426a9979: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t898;
    *(uint8_t*)0x7fff001fee06 = t899;
    *(uint8_t*)0x7fff001fee05 = t900;
    *(uint8_t*)0x7fff001fee04 = t901;
    *(uint8_t*)0x7fff001fee03 = t902;
    *(uint8_t*)0x7fff001fee02 = t903;
    *(uint8_t*)0x7fff001fee01 = t904;
    *(uint64_t*)0x7fff001fee00 = v21210;

    // 0x1426a9992: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t905;
    *(uint8_t*)0x7fff001fedc6 = t906;
    *(uint8_t*)0x7fff001fedc5 = t907;
    *(uint8_t*)0x7fff001fedc4 = t908;
    *(uint8_t*)0x7fff001fedc3 = t909;
    *(uint8_t*)0x7fff001fedc2 = t910;
    *(uint8_t*)0x7fff001fedc1 = t911;
    *(uint64_t*)0x7fff001fedc0 = v21247;

    // 0x1426a99a8: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t912;
    *(uint8_t*)0x7fff001fee16 = t913;
    *(uint8_t*)0x7fff001fee15 = t914;
    *(uint8_t*)0x7fff001fee14 = t915;
    *(uint8_t*)0x7fff001fee13 = t916;
    *(uint8_t*)0x7fff001fee12 = t917;
    *(uint8_t*)0x7fff001fee11 = t918;
    *(uint64_t*)0x7fff001fee10 = v21274;

    // 0x1426a99e3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t919;
    *(uint8_t*)0x7fff001fee0e = t920;
    *(uint8_t*)0x7fff001fee0d = t921;
    *(uint8_t*)0x7fff001fee0c = t922;
    *(uint8_t*)0x7fff001fee0b = t923;
    *(uint8_t*)0x7fff001fee0a = t924;
    *(uint8_t*)0x7fff001fee09 = t925;
    *(uint64_t*)0x7fff001fee08 = v21353;

    // 0x1426a9a15: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t926;
    *(uint8_t*)0x7fff001fef2e = t927;
    *(uint8_t*)0x7fff001fef2d = t928;
    *(uint8_t*)0x7fff001fef2c = t929;
    *(uint8_t*)0x7fff001fef2b = t930;
    *(uint8_t*)0x7fff001fef2a = t931;
    *(uint8_t*)0x7fff001fef29 = t932;
    *(uint64_t*)0x7fff001fef28 = v21399;

    // 0x1426a9a53: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t933;
    *(uint8_t*)0x7fff001fef36 = t934;
    *(uint8_t*)0x7fff001fef35 = t935;
    *(uint8_t*)0x7fff001fef34 = t936;
    *(uint8_t*)0x7fff001fef33 = t937;
    *(uint8_t*)0x7fff001fef32 = t938;
    *(uint8_t*)0x7fff001fef31 = t939;
    *(uint64_t*)0x7fff001fef30 = v21472;

    // 0x1426a9a6d: mov qword ptr [rsi + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t940;
    *(uint8_t*)0x7fff001fef4e = t941;
    *(uint8_t*)0x7fff001fef4d = t942;
    *(uint8_t*)0x7fff001fef4c = t943;
    *(uint8_t*)0x7fff001fef4b = t944;
    *(uint8_t*)0x7fff001fef4a = t945;
    *(uint8_t*)0x7fff001fef49 = t946;
    *(uint64_t*)0x7fff001fef48 = v21511;

    // 0x1426a9a91: mov qword ptr [rsi + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t947;
    *(uint8_t*)0x7fff001fef66 = t948;
    *(uint8_t*)0x7fff001fef65 = t949;
    *(uint8_t*)0x7fff001fef64 = t950;
    *(uint8_t*)0x7fff001fef63 = t951;
    *(uint8_t*)0x7fff001fef62 = t952;
    *(uint8_t*)0x7fff001fef61 = t953;
    *(uint64_t*)0x7fff001fef60 = v21570;

    // 0x1426a9ab5: mov qword ptr [rsi + 0x128], r14
    *(uint8_t*)0x7fff001fef6f = t954;
    *(uint8_t*)0x7fff001fef6e = t955;
    *(uint8_t*)0x7fff001fef6d = t956;
    *(uint8_t*)0x7fff001fef6c = t957;
    *(uint8_t*)0x7fff001fef6b = t958;
    *(uint8_t*)0x7fff001fef6a = t959;
    *(uint8_t*)0x7fff001fef69 = t960;
    *(uint64_t*)0x7fff001fef68 = v21629;

    // 0x1426a9ae3: mov qword ptr [rsi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t961;
    *(uint8_t*)0x7fff001fef96 = t962;
    *(uint8_t*)0x7fff001fef95 = t963;
    *(uint8_t*)0x7fff001fef94 = t964;
    *(uint8_t*)0x7fff001fef93 = t965;
    *(uint8_t*)0x7fff001fef92 = t966;
    *(uint8_t*)0x7fff001fef91 = t967;
    *(uint64_t*)0x7fff001fef90 = v21668;

    // 0x1426a9af1: mov qword ptr [rsi + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t968;
    *(uint8_t*)0x7fff001fefb6 = t969;
    *(uint8_t*)0x7fff001fefb5 = t970;
    *(uint8_t*)0x7fff001fefb4 = t971;
    *(uint8_t*)0x7fff001fefb3 = t972;
    *(uint8_t*)0x7fff001fefb2 = t973;
    *(uint8_t*)0x7fff001fefb1 = t974;
    *(uint64_t*)0x7fff001fefb0 = v21687;

    // 0x1426a9b45: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t975;
    *(uint8_t*)0x7fff001fefde = t976;
    *(uint8_t*)0x7fff001fefdd = t977;
    *(uint8_t*)0x7fff001fefdc = t978;
    *(uint8_t*)0x7fff001fefdb = t979;
    *(uint8_t*)0x7fff001fefda = t980;
    *(uint8_t*)0x7fff001fefd9 = t981;
    *(uint64_t*)0x7fff001fefd8 = v21772;

    // 0x1426a9b59: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x88;
    *(uint8_t*)0x7fff001fefe6 = 0xb1;
    *(uint8_t*)0x7fff001fefe5 = 0xc8;
    *(uint8_t*)0x7fff001fefe4 = 0x10;
    *(uint8_t*)0x7fff001fefe3 = 0xb8;
    *(uint8_t*)0x7fff001fefe2 = 0x65;
    *(uint8_t*)0x7fff001fefe1 = 0xe4;
    *(uint64_t*)0x7fff001fefe0 = v21793;

    // 0x1404540e6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1404540ea;

    // 0x14006e4ef: push rsi
    *(uint8_t*)0x7fff001feff7 = t982;
    *(uint8_t*)0x7fff001feff6 = t983;
    *(uint8_t*)0x7fff001feff5 = t984;
    *(uint8_t*)0x7fff001feff4 = t985;
    *(uint8_t*)0x7fff001feff3 = t986;
    *(uint8_t*)0x7fff001feff2 = t987;
    *(uint8_t*)0x7fff001feff1 = t988;
    *(uint64_t*)0x7fff001feff0 = v21930;

    // 0x14006e4f0: push rdi
    *(uint8_t*)0x7fff001fefef = t989;
    *(uint8_t*)0x7fff001fefee = t990;
    *(uint8_t*)0x7fff001fefed = t991;
    *(uint8_t*)0x7fff001fefec = t992;
    *(uint8_t*)0x7fff001fefeb = t993;
    *(uint8_t*)0x7fff001fefea = t994;
    *(uint8_t*)0x7fff001fefe9 = t995;
    *(uint64_t*)0x7fff001fefe8 = v21962;

    // 0x14006e521: test rcx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14006e610: mov qword ptr [rsi + 0x10], 0
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = 0x0;

    // 0x14006e618: mov dword ptr [rsi + 0x18], 0
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint32_t*)0x18 = 0x0;

    // 0x1404540f2: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1404540f7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v22057;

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
    *(uint8_t*)0x7fff001fee77 = t996;
    *(uint8_t*)0x7fff001fee76 = t997;
    *(uint8_t*)0x7fff001fee75 = t998;
    *(uint8_t*)0x7fff001fee74 = t999;
    *(uint8_t*)0x7fff001fee73 = t1000;
    *(uint8_t*)0x7fff001fee72 = t1001;
    *(uint8_t*)0x7fff001fee71 = t1002;
    *(uint64_t*)0x7fff001fee70 = v22050;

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
    *(uint8_t*)0x7fff001fee8f = t1003;
    *(uint8_t*)0x7fff001fee8e = t1004;
    *(uint8_t*)0x7fff001fee8d = t1005;
    *(uint8_t*)0x7fff001fee8c = t1006;
    *(uint8_t*)0x7fff001fee8b = t1007;
    *(uint8_t*)0x7fff001fee8a = t1008;
    *(uint8_t*)0x7fff001fee89 = t1009;
    *(uint64_t*)0x7fff001fee88 = v21920;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1010;
    *(uint8_t*)0x7fff001fee96 = t1011;
    *(uint8_t*)0x7fff001fee95 = t1012;
    *(uint8_t*)0x7fff001fee94 = t1013;
    *(uint8_t*)0x7fff001fee93 = t1014;
    *(uint8_t*)0x7fff001fee92 = t1015;
    *(uint8_t*)0x7fff001fee91 = t1016;
    *(uint64_t*)0x7fff001fee90 = v21922;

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
    *(uint8_t*)0x7fff001feecf = t1017;
    *(uint8_t*)0x7fff001feece = t1018;
    *(uint8_t*)0x7fff001feecd = t1019;
    *(uint8_t*)0x7fff001feecc = t1020;
    *(uint8_t*)0x7fff001feecb = t1021;
    *(uint8_t*)0x7fff001feeca = t1022;
    *(uint8_t*)0x7fff001feec9 = t1023;
    *(uint64_t*)0x7fff001feec8 = v22103;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v22085;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v22315;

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
    *(uint64_t*)0x7fff001fee30 = v22329;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v22363;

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
    *(uint64_t*)0x7fff001fee28 = v22376;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1024;
    *(uint8_t*)0x7fff001fee26 = t1025;
    *(uint8_t*)0x7fff001fee25 = t1026;
    *(uint8_t*)0x7fff001fee24 = t1027;
    *(uint8_t*)0x7fff001fee23 = t1028;
    *(uint8_t*)0x7fff001fee22 = t1029;
    *(uint8_t*)0x7fff001fee21 = t1030;
    *(uint64_t*)0x7fff001fee20 = v21960;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v22438;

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
    *(uint8_t*)0x7fff001fef2f = t1031;
    *(uint8_t*)0x7fff001fef2e = t1032;
    *(uint8_t*)0x7fff001fef2d = t1033;
    *(uint8_t*)0x7fff001fef2c = t1034;
    *(uint8_t*)0x7fff001fef2b = t1035;
    *(uint8_t*)0x7fff001fef2a = t1036;
    *(uint8_t*)0x7fff001fef29 = t1037;
    *(uint64_t*)0x7fff001fef28 = v22020;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v22454;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1038;
    *(uint8_t*)0x7fff001fef3e = t1039;
    *(uint8_t*)0x7fff001fef3d = t1040;
    *(uint8_t*)0x7fff001fef3c = t1041;
    *(uint8_t*)0x7fff001fef3b = t1042;
    *(uint8_t*)0x7fff001fef3a = t1043;
    *(uint8_t*)0x7fff001fef39 = t1044;
    *(uint64_t*)0x7fff001fef38 = v21944;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1045;
    *(uint8_t*)0x7fff001fef46 = t1046;
    *(uint8_t*)0x7fff001fef45 = t1047;
    *(uint8_t*)0x7fff001fef44 = t1048;
    *(uint8_t*)0x7fff001fef43 = t1049;
    *(uint8_t*)0x7fff001fef42 = t1050;
    *(uint8_t*)0x7fff001fef41 = t1051;
    *(uint64_t*)0x7fff001fef40 = v21946;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = t1052;
    *(uint8_t*)0x7fff001fef4e = t1053;
    *(uint8_t*)0x7fff001fef4d = t1054;
    *(uint8_t*)0x7fff001fef4c = t1055;
    *(uint8_t*)0x7fff001fef4b = t1056;
    *(uint8_t*)0x7fff001fef4a = t1057;
    *(uint8_t*)0x7fff001fef49 = t1058;
    *(uint64_t*)0x7fff001fef48 = v21948;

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
    *(uint8_t*)0x7fff001fef67 = t1059;
    *(uint8_t*)0x7fff001fef66 = t1060;
    *(uint8_t*)0x7fff001fef65 = t1061;
    *(uint8_t*)0x7fff001fef64 = t1062;
    *(uint8_t*)0x7fff001fef63 = t1063;
    *(uint8_t*)0x7fff001fef62 = t1064;
    *(uint8_t*)0x7fff001fef61 = t1065;
    *(uint64_t*)0x7fff001fef60 = v21952;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t1066;
    *(uint8_t*)0x7fff001fef6e = t1067;
    *(uint8_t*)0x7fff001fef6d = t1068;
    *(uint8_t*)0x7fff001fef6c = t1069;
    *(uint8_t*)0x7fff001fef6b = t1070;
    *(uint8_t*)0x7fff001fef6a = t1071;
    *(uint8_t*)0x7fff001fef69 = t1072;
    *(uint64_t*)0x7fff001fef68 = v21954;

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
    *(uint8_t*)0x7fff001fef97 = t1073;
    *(uint8_t*)0x7fff001fef96 = t1074;
    *(uint8_t*)0x7fff001fef95 = t1075;
    *(uint8_t*)0x7fff001fef94 = t1076;
    *(uint8_t*)0x7fff001fef93 = t1077;
    *(uint8_t*)0x7fff001fef92 = t1078;
    *(uint8_t*)0x7fff001fef91 = t1079;
    *(uint64_t*)0x7fff001fef90 = v22451;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1080;
    *(uint8_t*)0x7fff001fef9e = t1081;
    *(uint8_t*)0x7fff001fef9d = t1082;
    *(uint8_t*)0x7fff001fef9c = t1083;
    *(uint8_t*)0x7fff001fef9b = t1084;
    *(uint8_t*)0x7fff001fef9a = t1085;
    *(uint8_t*)0x7fff001fef99 = t1086;
    *(uint64_t*)0x7fff001fef98 = v22100;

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
    *(uint8_t*)0x7fff001fefb7 = 0xff;
    *(uint8_t*)0x7fff001fefb6 = 0x51;
    *(uint8_t*)0x7fff001fefb5 = 0xaf;
    *(uint8_t*)0x7fff001fefb4 = 0xd7;
    *(uint8_t*)0x7fff001fefb3 = 0xed;
    *(uint8_t*)0x7fff001fefb2 = 0x55;
    *(uint8_t*)0x7fff001fefb1 = 0x8c;
    *(uint64_t*)0x7fff001fefb0 = v22024;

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

    // 0x140454101: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v22725;

    // 0x141c16de0: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x66;
    *(uint8_t*)0x7fff001fee46 = 0x4e;
    *(uint8_t*)0x7fff001fee45 = 0x4c;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0x2d;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v22758;

    // 0x141c16df1: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x76;
    *(uint8_t*)0x7fff001fefde = 0xed;
    *(uint8_t*)0x7fff001fefdd = 0xe;
    *(uint8_t*)0x7fff001fefdc = 0xb8;
    *(uint8_t*)0x7fff001fefdb = 0x17;
    *(uint8_t*)0x7fff001fefda = 0x45;
    *(uint8_t*)0x7fff001fefd9 = 0xf8;
    *(uint64_t*)0x7fff001fefd8 = v22779;

    // 0x140b8bf9a: push rbp
    *(uint8_t*)0x7fff001fee37 = t1059;
    *(uint8_t*)0x7fff001fee36 = t1060;
    *(uint8_t*)0x7fff001fee35 = t1061;
    *(uint8_t*)0x7fff001fee34 = t1062;
    *(uint8_t*)0x7fff001fee33 = t1063;
    *(uint8_t*)0x7fff001fee32 = t1064;
    *(uint8_t*)0x7fff001fee31 = t1065;
    *(uint64_t*)0x7fff001fee30 = v21952;

    // 0x140b8bfad: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v22840;

    // 0x140b8bfc5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbd62cd19ee15f903;

    // 0x140b8bfcb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22872;

    // 0x140b8bfde: cmp r14, rax
    *(bytes<0>*)<sym> = 0x49c606e878382cb;

    // 0x140b8bfe4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v22902;

    // 0x140b8bff5: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf5dfdcc741d79435;

    // 0x140b8bff8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140b8c008: cmp r14, rax
    *(bytes<0>*)<sym> = 0x49c606e878382cc;

    // 0x140b8c00e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22946;

    // 0x140b8c01e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5dfdcc741d79436;

    // 0x140b8c024: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22976;

    // 0x140b8c034: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbd62cd19ee15f904;

    // 0x140b8c065: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x66;
    *(uint8_t*)0x7fff001fed66 = 0x4e;
    *(uint8_t*)0x7fff001fed65 = 0x4c;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0xeb;
    *(uint8_t*)0x7fff001fed62 = 0x2d;
    *(uint8_t*)0x7fff001fed61 = 0x49;
    *(uint64_t*)0x7fff001fed60 = v23045;

    // 0x140b8c07e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v23064;

    // 0x140b8c087: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t1087;
    *(uint8_t*)0x7fff001fedbe = t1088;
    *(uint8_t*)0x7fff001fedbd = t1089;
    *(uint8_t*)0x7fff001fedbc = t1090;
    *(uint8_t*)0x7fff001fedbb = t1091;
    *(uint8_t*)0x7fff001fedba = t1092;
    *(uint8_t*)0x7fff001fedb9 = t1093;
    *(uint64_t*)0x7fff001fedb8 = v23077;

    // 0x140b8c090: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t1094;
    *(uint8_t*)0x7fff001fecd6 = t1095;
    *(uint8_t*)0x7fff001fecd5 = t1096;
    *(uint8_t*)0x7fff001fecd4 = t1097;
    *(uint8_t*)0x7fff001fecd3 = t1098;
    *(uint8_t*)0x7fff001fecd2 = t1099;
    *(uint8_t*)0x7fff001fecd1 = t1100;
    *(uint64_t*)0x7fff001fecd0 = v23090;

    // 0x140b8c09c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1101;
    *(uint8_t*)0x7fff001fedd6 = t1102;
    *(uint8_t*)0x7fff001fedd5 = t1103;
    *(uint8_t*)0x7fff001fedd4 = t1104;
    *(uint8_t*)0x7fff001fedd3 = t1105;
    *(uint8_t*)0x7fff001fedd2 = t1106;
    *(uint8_t*)0x7fff001fedd1 = t1107;
    *(uint64_t*)0x7fff001fedd0 = v23103;

    // 0x140b8c0a8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1108;
    *(uint8_t*)0x7fff001fedee = t1109;
    *(uint8_t*)0x7fff001feded = t1110;
    *(uint8_t*)0x7fff001fedec = t1111;
    *(uint8_t*)0x7fff001fedeb = t1112;
    *(uint8_t*)0x7fff001fedea = t1113;
    *(uint8_t*)0x7fff001fede9 = t1114;
    *(uint64_t*)0x7fff001fede8 = v23116;

    // 0x140b8c0b4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v23129;

    // 0x140b8c0c3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t1115;
    *(uint8_t*)0x7fff001fedc6 = t1116;
    *(uint8_t*)0x7fff001fedc5 = t1117;
    *(uint8_t*)0x7fff001fedc4 = t1118;
    *(uint8_t*)0x7fff001fedc3 = t1119;
    *(uint8_t*)0x7fff001fedc2 = t1120;
    *(uint8_t*)0x7fff001fedc1 = t1121;
    *(uint64_t*)0x7fff001fedc0 = v23142;

    // 0x140b8c0cf: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v23155;

    // 0x140b8c0de: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t1122;
    *(uint8_t*)0x7fff001feca6 = t1123;
    *(uint8_t*)0x7fff001feca5 = t1124;
    *(uint8_t*)0x7fff001feca4 = t1125;
    *(uint8_t*)0x7fff001feca3 = t1126;
    *(uint8_t*)0x7fff001feca2 = t1127;
    *(uint8_t*)0x7fff001feca1 = t1128;
    *(uint64_t*)0x7fff001feca0 = v23168;

    // 0x140b8c0ed: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t1129;
    *(uint8_t*)0x7fff001fed9e = t1130;
    *(uint8_t*)0x7fff001fed9d = t1131;
    *(uint8_t*)0x7fff001fed9c = t1132;
    *(uint8_t*)0x7fff001fed9b = t1133;
    *(uint8_t*)0x7fff001fed9a = t1134;
    *(uint8_t*)0x7fff001fed99 = t1135;
    *(uint64_t*)0x7fff001fed98 = v23181;

    // 0x140b8c0fc: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t1136;
    *(uint8_t*)0x7fff001fed8e = t1137;
    *(uint8_t*)0x7fff001fed8d = t1138;
    *(uint8_t*)0x7fff001fed8c = t1139;
    *(uint8_t*)0x7fff001fed8b = t1140;
    *(uint8_t*)0x7fff001fed8a = t1141;
    *(uint8_t*)0x7fff001fed89 = t1142;
    *(uint64_t*)0x7fff001fed88 = v23194;

    // 0x140b8c10b: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t1143;
    *(uint8_t*)0x7fff001fecb6 = t1144;
    *(uint8_t*)0x7fff001fecb5 = t1145;
    *(uint8_t*)0x7fff001fecb4 = t1146;
    *(uint8_t*)0x7fff001fecb3 = t1147;
    *(uint8_t*)0x7fff001fecb2 = t1148;
    *(uint8_t*)0x7fff001fecb1 = t1149;
    *(uint64_t*)0x7fff001fecb0 = v23207;

    // 0x140b8c11a: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t1150;
    *(uint8_t*)0x7fff001fec9e = t1151;
    *(uint8_t*)0x7fff001fec9d = t1152;
    *(uint8_t*)0x7fff001fec9c = t1153;
    *(uint8_t*)0x7fff001fec9b = t1154;
    *(uint8_t*)0x7fff001fec9a = t1155;
    *(uint8_t*)0x7fff001fec99 = t1156;
    *(uint64_t*)0x7fff001fec98 = v23220;

    // 0x140b8c129: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = t1157;
    *(uint8_t*)0x7fff001fecae = t1158;
    *(uint8_t*)0x7fff001fecad = t1159;
    *(uint8_t*)0x7fff001fecac = t1160;
    *(uint8_t*)0x7fff001fecab = t1161;
    *(uint8_t*)0x7fff001fecaa = t1162;
    *(uint8_t*)0x7fff001feca9 = t1163;
    *(uint64_t*)0x7fff001feca8 = v23233;

    // 0x140b8c138: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t1164;
    *(uint8_t*)0x7fff001fecbe = t1165;
    *(uint8_t*)0x7fff001fecbd = t1166;
    *(uint8_t*)0x7fff001fecbc = t1167;
    *(uint8_t*)0x7fff001fecbb = t1168;
    *(uint8_t*)0x7fff001fecba = t1169;
    *(uint8_t*)0x7fff001fecb9 = t1170;
    *(uint64_t*)0x7fff001fecb8 = v23246;

    // 0x140b8c147: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0x51;
    *(uint8_t*)0x7fff001fed6d = 0xaf;
    *(uint8_t*)0x7fff001fed6c = 0xd7;
    *(uint8_t*)0x7fff001fed6b = 0xed;
    *(uint8_t*)0x7fff001fed6a = 0x55;
    *(uint8_t*)0x7fff001fed69 = 0x8c;
    *(uint64_t*)0x7fff001fed68 = v23259;

    // 0x140b8c14e: mov qword ptr [rsi + r11], rbx
    *(uint8_t*)0x7fff001fec87 = t1129;
    *(uint8_t*)0x7fff001fec86 = t1130;
    *(uint8_t*)0x7fff001fec85 = t1131;
    *(uint8_t*)0x7fff001fec84 = t1132;
    *(uint8_t*)0x7fff001fec83 = t1133;
    *(uint8_t*)0x7fff001fec82 = t1134;
    *(uint8_t*)0x7fff001fec81 = t1135;
    *(uint64_t*)0x7fff001fec80 = v23181;

    // 0x140b8c173: mov qword ptr [r8 + r11], rax
    *(uint8_t*)0x7fff001fec87 = t1101;
    *(uint8_t*)0x7fff001fec86 = t1102;
    *(uint8_t*)0x7fff001fec85 = t1103;
    *(uint8_t*)0x7fff001fec84 = t1104;
    *(uint8_t*)0x7fff001fec83 = t1105;
    *(uint8_t*)0x7fff001fec82 = t1106;
    *(uint8_t*)0x7fff001fec81 = t1107;
    *(uint64_t*)0x7fff001fec80 = v23103;

    // 0x140b8c198: mov qword ptr [r8 + r11], rdx
    *(uint8_t*)0x7fff001fec87 = t1122;
    *(uint8_t*)0x7fff001fec86 = t1123;
    *(uint8_t*)0x7fff001fec85 = t1124;
    *(uint8_t*)0x7fff001fec84 = t1125;
    *(uint8_t*)0x7fff001fec83 = t1126;
    *(uint8_t*)0x7fff001fec82 = t1127;
    *(uint8_t*)0x7fff001fec81 = t1128;
    *(uint64_t*)0x7fff001fec80 = v23168;

    // 0x140b8c1bd: mov qword ptr [r8 + r11], rdi
    *(uint8_t*)0x7fff001fec87 = t1094;
    *(uint8_t*)0x7fff001fec86 = t1095;
    *(uint8_t*)0x7fff001fec85 = t1096;
    *(uint8_t*)0x7fff001fec84 = t1097;
    *(uint8_t*)0x7fff001fec83 = t1098;
    *(uint8_t*)0x7fff001fec82 = t1099;
    *(uint8_t*)0x7fff001fec81 = t1100;
    *(uint64_t*)0x7fff001fec80 = v23090;

    // 0x140b8c1e6: mov qword ptr [r8 + r11], rax
    *(uint8_t*)0x7fff001fec87 = t1171;
    *(uint8_t*)0x7fff001fec86 = t1172;
    *(uint8_t*)0x7fff001fec85 = t1173;
    *(uint8_t*)0x7fff001fec84 = t1174;
    *(uint8_t*)0x7fff001fec83 = t1175;
    *(uint8_t*)0x7fff001fec82 = t1176;
    *(uint8_t*)0x7fff001fec81 = t1177;
    *(uint64_t*)0x7fff001fec80 = v23440;

    // 0x140b8c20b: mov qword ptr [rsi + r11], r9
    *(uint8_t*)0x7fff001fec87 = t1164;
    *(uint8_t*)0x7fff001fec86 = t1165;
    *(uint8_t*)0x7fff001fec85 = t1166;
    *(uint8_t*)0x7fff001fec84 = t1167;
    *(uint8_t*)0x7fff001fec83 = t1168;
    *(uint8_t*)0x7fff001fec82 = t1169;
    *(uint8_t*)0x7fff001fec81 = t1170;
    *(uint64_t*)0x7fff001fec80 = v23246;

    // 0x140b8c230: mov qword ptr [rsi + r11], r10
    *(uint8_t*)0x7fff001fec87 = t1143;
    *(uint8_t*)0x7fff001fec86 = t1144;
    *(uint8_t*)0x7fff001fec85 = t1145;
    *(uint8_t*)0x7fff001fec84 = t1146;
    *(uint8_t*)0x7fff001fec83 = t1147;
    *(uint8_t*)0x7fff001fec82 = t1148;
    *(uint8_t*)0x7fff001fec81 = t1149;
    *(uint64_t*)0x7fff001fec80 = v23207;

    // 0x140b8c255: mov qword ptr [rsi + r11], r13
    *(uint8_t*)0x7fff001fec87 = t1157;
    *(uint8_t*)0x7fff001fec86 = t1158;
    *(uint8_t*)0x7fff001fec85 = t1159;
    *(uint8_t*)0x7fff001fec84 = t1160;
    *(uint8_t*)0x7fff001fec83 = t1161;
    *(uint8_t*)0x7fff001fec82 = t1162;
    *(uint8_t*)0x7fff001fec81 = t1163;
    *(uint64_t*)0x7fff001fec80 = v23233;

    // 0x140b8c27a: movups xmmword ptr [rsi + r11], xmm0
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint128_t*)0x7fff001fec80 = 0x0;

    // 0x140b8c2a4: mov qword ptr [rsi + r11], rax
    *(uint64_t*)0x7fff001fec80 = v23660;

    // 0x140b8c2e3: mov qword ptr [r8 + r11], r9
    *(uint64_t*)0x7fff001fec80 = v23711;

    // 0x140b8c301: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x44;
    *(uint8_t*)0x7fff001fedf6 = 0x70;
    *(uint8_t*)0x7fff001fedf5 = 0xd9;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0xd8;
    *(uint8_t*)0x7fff001fedf2 = 0x27;
    *(uint8_t*)0x7fff001fedf1 = 0x51;
    *(uint64_t*)0x7fff001fedf0 = v23745;

    // 0x140b8c37d: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001fec87 = 0x3a;
    *(uint8_t*)0x7fff001fec86 = 0x91;
    *(uint8_t*)0x7fff001fec85 = 0x19;
    *(uint8_t*)0x7fff001fec84 = 0xc5;
    *(uint8_t*)0x7fff001fec83 = 0x28;
    *(uint8_t*)0x7fff001fec82 = 0x1c;
    *(uint8_t*)0x7fff001fec81 = 0xd0;
    *(uint64_t*)0x7fff001fec80 = v23870;

    // 0x140b8c3fa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x28;
    *(uint8_t*)0x7fff001fedb2 = 0x1c;
    *(uint8_t*)0x7fff001fedb1 = 0xd0;
    *(uint64_t*)0x7fff001fedb0 = v24041;
```
