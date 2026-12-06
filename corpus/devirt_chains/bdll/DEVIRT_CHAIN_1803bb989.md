# Devirtualized pseudocode — chain bdll_1803bb989

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb989` |
| seed | `0x6540819f05535e9e` |
| insns_emulated | `4000` |
| expected_insns | `1261` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802928d3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3602 |
| raw mem_writes | 3053 |
| stmts after lifting | 6655 |
| constant-only writes before fold | 4517 |
| constant-only writes after fold  | 4517 |
| byte-stores coalesced | 315 |
| stmts killed by DCE | 3485 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001fefa6
   rcx = 0x7fff001ff030
   rdx = 0xa
   r12 = 0xa0f27191caf23fb7
   r13 = 0xe0c8fe9d8511d927
   rsp = 0x7fff001fef28
   rip = 0x1802928d8
```

## CSE common sub-expressions

```
    t1 = -(v7431)
    t2 = (v7421 - v7657)
    t3 = (v8201 - v8199)
    t4 = (v8195 + v8213)
    t5 = -(v8351)
    t6 = (v8203 - v8400)
    t7 = (v8400 + v8199)
    t8 = -(v8213)
    t9 = -(v8611)
   t10 = (v8601 - v8666)
   t11 = (v15584 * v15586)
   t12 = (v15608 - v15604)
   t13 = -(v15604)
   t14 = (v15592 - v15870)
   t15 = -(v15981)
   t16 = (v16031 * v15981)
   t17 = (v16274 + v16266)
   t18 = (v16341 - v16286)
   t19 = (v16276 - v16286)
   t20 = (v16374 - v16286)
   t21 = (v16410 + v16286)
   t22 = -(v16487)
   t23 = concat(extract<63:8>(v15964), 0x1)
   t24 = -(v16699)
   t25 = (v16663 - v16756)
   t26 = (v16487 - v16829)
   t27 = (v18050 ^ v18048)
   t28 = (v18052 * v18048)
   t29 = (v18063 >> 0x3c)
   t30 = (v18072 >> 0x20)
   t31 = (v18074 >> (zext<64>(extract<7:0>(v18065)) & 0x3f))
   t32 = (v18090 ^ v18088)
   t33 = (v18092 * v18088)
   t34 = (v18103 >> 0x3c)
   t35 = (v18112 >> 0x20)
   t36 = (v18114 >> (zext<64>(extract<7:0>(v18105)) & 0x3f))
   t37 = (v18081 ^ v18059)
   t38 = (v18128 * v18048)
   t39 = (v18121 ^ v18099)
   t40 = (v18139 * v18088)
   t41 = (v18146 ^ v18135)
   t42 = (v18157 ^ v18150)
   t43 = (v18168 ^ v18166)
   t44 = (v18170 * v18166)
   t45 = (v18181 >> 0x3c)
   t46 = (v18190 >> 0x20)
   t47 = (v18192 >> (zext<64>(extract<7:0>(v18183)) & 0x3f))
   t48 = (v18199 ^ v18177)
   t49 = (v18206 * v18166)
   t50 = (v18213 ^ v18135)
   t51 = (v18224 ^ v18217)
   t52 = (v18235 ^ v18233)
   t53 = (v18237 * v18233)
   t54 = (v18248 >> 0x3c)
   t55 = (v18257 >> 0x20)
   t56 = (v18259 >> (zext<64>(extract<7:0>(v18250)) & 0x3f))
   t57 = (v18226 | v18159)
   t58 = (v18266 ^ v18244)
   t59 = (v18280 * v18233)
   t60 = (v18287 ^ v18135)
   t61 = (v18298 ^ v18291)
   t62 = (v18042 + v18329)
   t63 = (v18300 | v18273)
   t64 = (v18417 >> 0x3e)
   t65 = (v18426 >> 0x1f)
   t66 = zext<?>(v18435)
   t67 = zext<?>(v18438)
   t68 = zext<?>(v18456)
   t69 = concat(0x0, ((v18462 == 0) ? 0x1 : 0x0))
   t70 = zext<?>(v18466)
   t71 = zext<?>(v18477)
   t72 = zext<?>(v18486)
   t73 = zext<?>(v18496)
   t74 = zext<?>(v18505)
   t75 = zext<?>(v18521)
   t76 = zext<?>(v18530)
   t77 = zext<?>(v18539)
   t78 = concat(extract<63:8>(v18506), ((v18552 == 0) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v18457), ((v18552 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)))
   t81 = concat(0x0, ((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)))
   t82 = concat(0x0, (((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)))
   t83 = concat(0x0, ((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582)))
   t84 = concat(0x0, -(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))))
   t85 = concat(0x0, (-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2))
   t86 = concat(0x0, ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1))
   t87 = (v18046 >> 0x3f)
   t88 = zext<?>(v18625)
   t89 = concat(extract<63:8>(v18626), (extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)))
   t90 = concat(extract<63:8>(v18626), ((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)))
   t91 = concat(extract<63:8>(v18626), (((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1))
   t92 = concat(extract<63:8>(v18626), ((((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1) & ((v18411 == 0) ? 0x1 : 0x0)))
   t93 = concat(extract<63:8>(v18618), (extract<7:0>(v18618) & ((((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1) & ((v18411 == 0) ? 0x1 : 0x0))))
   t94 = concat(extract<63:8>(v18618), ((extract<7:0>(v18618) & ((((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1) & ((v18411 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1) & ((v18411 == 0) ? 0x1 : 0x0))))
   t95 = zext<?>(v18692)
   t96 = (v18398 * v18693)
   t97 = (v18710 - v18706)
   t98 = (v18706 + v18644)
   t99 = (v18726 + v18396)
  t100 = (v19320 ^ v19316)
  t101 = (v19322 * v19316)
  t102 = (v19333 >> 0x3c)
  t103 = (v19342 >> 0x20)
  t104 = (v19344 >> (zext<64>(extract<7:0>(v19335)) & 0x3f))
  t105 = (v19351 ^ v19329)
  t106 = (v19369 * v19316)
  t107 = (v19382 ^ v19380)
  t108 = (v19384 * v19380)
  t109 = (v19395 >> 0x3c)
  t110 = (v19404 >> 0x20)
  t111 = (v19406 >> (zext<64>(extract<7:0>(v19397)) & 0x3f))
  t112 = (v19413 ^ v19391)
  t113 = (v19420 * v19380)
  t114 = (v19427 ^ v19376)
  t115 = (v19440 ^ v19438)
  t116 = (v19442 * v19438)
  t117 = (v19453 >> 0x3c)
  t118 = (v19462 >> 0x20)
  t119 = (v19464 >> (zext<64>(extract<7:0>(v19455)) & 0x3f))
  t120 = (v19478 ^ v19431)
  t121 = (v19471 ^ v19449)
  t122 = (v19498 * v19438)
  t123 = (v19505 ^ v19376)
  t124 = (v19518 ^ v19516)
  t125 = (v19520 * v19516)
  t126 = (v19531 >> 0x3c)
  t127 = (v19540 >> 0x20)
  t128 = (v19542 >> (zext<64>(extract<7:0>(v19533)) & 0x3f))
  t129 = (v19556 ^ v19509)
  t130 = (v19549 ^ v19527)
  t131 = (v19578 * v19516)
  t132 = (v19585 ^ v19376)
  t133 = (v19596 ^ v19589)
  t134 = (v19702 | v19480)
  t135 = (v19704 | v19605)
  t136 = concat(0xe10518, (0x1 | ((v19716 == 1) ? 0x1 : 0x0)))
  t137 = zext<?>(v20194)
  t138 = zext<?>(v20197)
  t139 = (v19700 * v20198)
  t140 = (v20244 - v20216)
  t141 = (v20254 + v20246)
  t142 = concat(extract<63:8>(v20246), 0x0)
  t143 = (v20479 + v20264)
  t144 = (v20486 - v20279)
  t145 = (v20502 + v20494)
  t146 = (v20529 - v20516)
  t147 = (v20539 + v20531)
  t148 = (v20928 + v20264)
  t149 = (v20935 - v20279)
  t150 = (v20967 + v20959)
  t151 = (v20979 + v20216)
  t152 = (v20987 + v20516)
  t153 = (v21011 + v21003)
  t154 = (v21102 | v19480)
  t155 = (v21104 | v19558)
  t156 = concat(0x0, ((v21163 == 0) ? 0x1 : 0x0))
  t157 = (v21464 - v21466)
  t158 = (v21476 + v21468)
  t159 = (v21478 * v18693)
  t160 = (v21494 + v21468)
  t161 = (v21466 + v21490)
  t162 = (v21501 - v21490)
  t163 = (v21525 + v21517)
  t164 = (v21541 - v21509)
  t165 = -(v21551)
  t166 = (v21551 + v21537)
  t167 = (v21543 - v21537)
  t168 = (v21577 - v21537)
  t169 = (v21609 * v21611)
  t170 = (v21585 + v21613)
  t171 = (v21601 - v21613)
  t172 = (v21593 - v21613)
  t173 = (v21617 + v21645)
  t174 = (v21633 - v21645)
  t175 = (v21625 - v21645)
  t176 = (v21727 * v21729)
  t177 = (v21731 + v21735)
  t178 = (v21745 + v21735)
  t179 = (v21735 + v21729)
  t180 = (v21737 - v21763)
  t181 = (v21775 - v21763)
  t182 = (v21755 - v21763)
  t183 = (v21763 + v18309)
  t184 = (v21462 - v21793)
  t185 = (v21810 + v21803)
  t186 = (v21767 * v21611)
  t187 = (v21832 - v21828)
  t188 = (v21785 - v21828)
  t189 = (v21846 - v21842)
  t190 = (v21818 - v21828)
  t191 = (v21868 - v21842)
  t192 = (v21894 + v21886)
  t193 = (v21793 + v21828)
  t194 = (v21904 + v21884)
  t195 = (v21928 + v21920)
  t196 = (v21961 - v21569)
  t197 = (v21971 * v21963)
  t198 = (v21979 - v21569)
  t199 = (v21986 - v21973)
  t200 = (v22002 + v21994)
  t201 = (v21973 + v22023)
  t202 = (v21963 - v22027)
  t203 = (v22027 + v21569)
  t204 = (v22062 >> 0x39)
  t205 = (v22064 - v21569)
  t206 = (v22071 - v21973)
  t207 = (v22079 - v22023)
  t208 = (v22144 - v22142)
  t209 = (v22165 | v22172)
  t210 = (v22174 * v22146)
  t211 = (v22195 & v22187)
  t212 = (v22197 - v22142)
  t213 = (v22142 + v22181)
  t214 = (v22204 - v22181)
  t215 = concat(0x0, (0x1 | ((v19716 == 1) ? 0x1 : 0x0)))
  t216 = zext<?>(v22660)
  t217 = zext<?>(v22663)
  t218 = (v22881 * v20198)
  t219 = (v22875 - v22889)
  t220 = (v22901 + v22893)
  t221 = (v22893 - v22911)
  t222 = (v22923 + v22915)
  t223 = (v22945 + v22937)
  t224 = (v22969 + v22967)
  t225 = (v22889 + v17854)
  t226 = (v22983 + v22911)
  t227 = (v23015 + v21047)
  t228 = (v23031 + v23023)
  t229 = (v23261 * v23259)
  t230 = (v23267 >> 0x20)
  t231 = (v23276 >> 0x3c)
  t232 = (v23269 >> (zext<64>(extract<7:0>(v23278)) & 0x3f))
  t233 = (v23285 ^ v23263)
  t234 = (v23292 * v23259)
  t235 = (v23299 ^ v23073)
  t236 = (v23257 * v23303)
  t237 = -(v23310)
  t238 = (v23347 * v23303)
  t239 = (v23353 ^ v23349)
  t240 = (v23428 * v23255)
  t241 = -(v23430)
  t242 = (v23468 * v23303)
  t243 = (v23474 ^ v23426)
  t244 = (v23476 + v23593)
  t245 = (v23617 - 0x80)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2051)
  t296 = extract<55:48>(v2051)
  t297 = extract<47:40>(v2051)
  t298 = extract<39:32>(v2051)
  t299 = extract<31:24>(v2051)
  t300 = extract<23:16>(v2051)
  t301 = extract<15:8>(v2051)
  t302 = extract<63:56>(v2247)
  t303 = extract<55:48>(v2247)
  t304 = extract<47:40>(v2247)
  t305 = extract<39:32>(v2247)
  t306 = extract<31:24>(v2247)
  t307 = extract<23:16>(v2247)
  t308 = extract<15:8>(v2247)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2805)
  t331 = extract<55:48>(v2805)
  t332 = extract<47:40>(v2805)
  t333 = extract<39:32>(v2805)
  t334 = extract<31:24>(v2805)
  t335 = extract<23:16>(v2805)
  t336 = extract<15:8>(v2805)
  t337 = extract<63:56>(v2831)
  t338 = extract<55:48>(v2831)
  t339 = extract<47:40>(v2831)
  t340 = extract<39:32>(v2831)
  t341 = extract<31:24>(v2831)
  t342 = extract<23:16>(v2831)
  t343 = extract<15:8>(v2831)
  t344 = extract<63:56>(v2844)
  t345 = extract<55:48>(v2844)
  t346 = extract<47:40>(v2844)
  t347 = extract<39:32>(v2844)
  t348 = extract<31:24>(v2844)
  t349 = extract<23:16>(v2844)
  t350 = extract<15:8>(v2844)
  t351 = extract<63:56>(v2941)
  t352 = extract<55:48>(v2941)
  t353 = extract<47:40>(v2941)
  t354 = extract<39:32>(v2941)
  t355 = extract<31:24>(v2941)
  t356 = extract<23:16>(v2941)
  t357 = extract<15:8>(v2941)
  t358 = extract<63:56>(v7951)
  t359 = extract<55:48>(v7951)
  t360 = extract<47:40>(v7951)
  t361 = extract<39:32>(v7951)
  t362 = extract<31:24>(v7951)
  t363 = extract<23:16>(v7951)
  t364 = extract<15:8>(v7951)
  t365 = extract<63:56>(v8039)
  t366 = extract<55:48>(v8039)
  t367 = extract<47:40>(v8039)
  t368 = extract<39:32>(v8039)
  t369 = extract<31:24>(v8039)
  t370 = extract<23:16>(v8039)
  t371 = extract<15:8>(v8039)
  t372 = extract<63:56>(v8517)
  t373 = extract<55:48>(v8517)
  t374 = extract<47:40>(v8517)
  t375 = extract<39:32>(v8517)
  t376 = extract<31:24>(v8517)
  t377 = extract<23:16>(v8517)
  t378 = extract<15:8>(v8517)
  t379 = extract<63:56>(v8768)
  t380 = extract<55:48>(v8768)
  t381 = extract<47:40>(v8768)
  t382 = extract<39:32>(v8768)
  t383 = extract<31:24>(v8768)
  t384 = extract<23:16>(v8768)
  t385 = extract<15:8>(v8768)
  t386 = extract<63:56>(v9217)
  t387 = extract<55:48>(v9217)
  t388 = extract<47:40>(v9217)
  t389 = extract<39:32>(v9217)
  t390 = extract<31:24>(v9217)
  t391 = extract<23:16>(v9217)
  t392 = extract<15:8>(v9217)
  t393 = extract<63:56>(v9435)
  t394 = extract<55:48>(v9435)
  t395 = extract<47:40>(v9435)
  t396 = extract<39:32>(v9435)
  t397 = extract<31:24>(v9435)
  t398 = extract<23:16>(v9435)
  t399 = extract<15:8>(v9435)
  t400 = extract<63:56>(v9492)
  t401 = extract<55:48>(v9492)
  t402 = extract<47:40>(v9492)
  t403 = extract<39:32>(v9492)
  t404 = extract<31:24>(v9492)
  t405 = extract<23:16>(v9492)
  t406 = extract<15:8>(v9492)
  t407 = extract<63:56>(v9505)
  t408 = extract<55:48>(v9505)
  t409 = extract<47:40>(v9505)
  t410 = extract<39:32>(v9505)
  t411 = extract<31:24>(v9505)
  t412 = extract<23:16>(v9505)
  t413 = extract<15:8>(v9505)
  t414 = extract<63:56>(v9518)
  t415 = extract<55:48>(v9518)
  t416 = extract<47:40>(v9518)
  t417 = extract<39:32>(v9518)
  t418 = extract<31:24>(v9518)
  t419 = extract<23:16>(v9518)
  t420 = extract<15:8>(v9518)
  t421 = extract<63:56>(v9531)
  t422 = extract<55:48>(v9531)
  t423 = extract<47:40>(v9531)
  t424 = extract<39:32>(v9531)
  t425 = extract<31:24>(v9531)
  t426 = extract<23:16>(v9531)
  t427 = extract<15:8>(v9531)
  t428 = extract<63:56>(v9544)
  t429 = extract<55:48>(v9544)
  t430 = extract<47:40>(v9544)
  t431 = extract<39:32>(v9544)
  t432 = extract<31:24>(v9544)
  t433 = extract<23:16>(v9544)
  t434 = extract<15:8>(v9544)
  t435 = extract<63:56>(v15964)
  t436 = extract<55:48>(v15964)
  t437 = extract<47:40>(v15964)
  t438 = extract<39:32>(v15964)
  t439 = extract<31:24>(v15964)
  t440 = extract<23:16>(v15964)
  t441 = extract<15:8>(v15964)
  t442 = extract<63:56>(v16057)
  t443 = extract<55:48>(v16057)
  t444 = extract<47:40>(v16057)
  t445 = extract<39:32>(v16057)
  t446 = extract<31:24>(v16057)
  t447 = extract<23:16>(v16057)
  t448 = extract<15:8>(v16057)
  t449 = extract<63:56>(v16468)
  t450 = extract<55:48>(v16468)
  t451 = extract<47:40>(v16468)
  t452 = extract<39:32>(v16468)
  t453 = extract<31:24>(v16468)
  t454 = extract<23:16>(v16468)
  t455 = extract<15:8>(v16468)
  t456 = extract<63:56>(v16622)
  t457 = extract<55:48>(v16622)
  t458 = extract<47:40>(v16622)
  t459 = extract<39:32>(v16622)
  t460 = extract<31:24>(v16622)
  t461 = extract<23:16>(v16622)
  t462 = extract<15:8>(v16622)
  t463 = extract<63:56>(v16808)
  t464 = extract<55:48>(v16808)
  t465 = extract<47:40>(v16808)
  t466 = extract<39:32>(v16808)
  t467 = extract<31:24>(v16808)
  t468 = extract<23:16>(v16808)
  t469 = extract<15:8>(v16808)
  t470 = extract<63:56>(v16851)
  t471 = extract<55:48>(v16851)
  t472 = extract<47:40>(v16851)
  t473 = extract<39:32>(v16851)
  t474 = extract<31:24>(v16851)
  t475 = extract<23:16>(v16851)
  t476 = extract<15:8>(v16851)
  t477 = extract<63:56>(v17642)
  t478 = extract<55:48>(v17642)
  t479 = extract<47:40>(v17642)
  t480 = extract<39:32>(v17642)
  t481 = extract<31:24>(v17642)
  t482 = extract<23:16>(v17642)
  t483 = extract<15:8>(v17642)
  t484 = extract<63:56>(v17873)
  t485 = extract<55:48>(v17873)
  t486 = extract<47:40>(v17873)
  t487 = extract<39:32>(v17873)
  t488 = extract<31:24>(v17873)
  t489 = extract<23:16>(v17873)
  t490 = extract<15:8>(v17873)
  t491 = extract<63:56>(v17938)
  t492 = extract<55:48>(v17938)
  t493 = extract<47:40>(v17938)
  t494 = extract<39:32>(v17938)
  t495 = extract<31:24>(v17938)
  t496 = extract<23:16>(v17938)
  t497 = extract<15:8>(v17938)
  t498 = extract<63:56>(v17951)
  t499 = extract<55:48>(v17951)
  t500 = extract<47:40>(v17951)
  t501 = extract<39:32>(v17951)
  t502 = extract<31:24>(v17951)
  t503 = extract<23:16>(v17951)
  t504 = extract<15:8>(v17951)
  t505 = extract<63:56>(v17964)
  t506 = extract<55:48>(v17964)
  t507 = extract<47:40>(v17964)
  t508 = extract<39:32>(v17964)
  t509 = extract<31:24>(v17964)
  t510 = extract<23:16>(v17964)
  t511 = extract<15:8>(v17964)
  t512 = extract<63:56>(v17977)
  t513 = extract<55:48>(v17977)
  t514 = extract<47:40>(v17977)
  t515 = extract<39:32>(v17977)
  t516 = extract<31:24>(v17977)
  t517 = extract<23:16>(v17977)
  t518 = extract<15:8>(v17977)
  t519 = extract<63:56>(v17990)
  t520 = extract<55:48>(v17990)
  t521 = extract<47:40>(v17990)
  t522 = extract<39:32>(v17990)
  t523 = extract<31:24>(v17990)
  t524 = extract<23:16>(v17990)
  t525 = extract<15:8>(v17990)
  t526 = extract<63:56>(v18348)
  t527 = extract<55:48>(v18348)
  t528 = extract<47:40>(v18348)
  t529 = extract<39:32>(v18348)
  t530 = extract<31:24>(v18348)
  t531 = extract<23:16>(v18348)
  t532 = extract<15:8>(v18348)
  t533 = extract<31:0>(v18046)
  t534 = -(v18435)
  t535 = (v18438 & 0x7fffffff)
  t536 = (extract<31:0>(v18428) + extract<31:0>(v18464))
  t537 = -(v18466)
  t538 = (v18477 & 0x7fffffff)
  t539 = (0x10 - extract<31:0>(v18046))
  t540 = (v18496 & 0x7fffffff)
  t541 = (v18505 - v18456)
  t542 = (v18466 - zext<?>(v18515))
  t543 = -(v18521)
  t544 = (v18530 & 0x7fffffff)
  t545 = (v18539 - v18486)
  t546 = extract<31:0>(v18618)
  t547 = ((extract<7:0>(v18618) & ((((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1) & ((v18411 == 0) ? 0x1 : 0x0))) ^ ((((extract<7:0>(v18618) & ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ ((-(((((((v18462 == 0) ? 0x1 : 0x0) & ((v18552 == 1) ? 0x1 : 0x0)) | ((v18552 == 0) ? 0x1 : 0x0)) + extract<7:0>(v18419)) - zext<?>(v18582))) & 0x2) >> 0x1)) ^ 0x1) & ((v18411 == 0) ? 0x1 : 0x0)))
  t548 = zext<?>(v18691)
  t549 = extract<63:56>(v18693)
  t550 = extract<55:48>(v18693)
  t551 = extract<47:40>(v18693)
  t552 = extract<39:32>(v18693)
  t553 = extract<31:24>(v18692)
  t554 = extract<23:16>(v18692)
  t555 = extract<15:8>(v18692)
  t556 = extract<63:56>(v18828)
  t557 = extract<55:48>(v18828)
  t558 = extract<47:40>(v18828)
  t559 = extract<39:32>(v18828)
  t560 = extract<31:24>(v18828)
  t561 = extract<23:16>(v18828)
  t562 = extract<15:8>(v18828)
  t563 = extract<63:56>(v19480)
  t564 = extract<55:48>(v19480)
  t565 = extract<47:40>(v19480)
  t566 = extract<39:32>(v19480)
  t567 = extract<31:24>(v19480)
  t568 = extract<23:16>(v19480)
  t569 = extract<15:8>(v19480)
  t570 = extract<63:56>(v19558)
  t571 = extract<55:48>(v19558)
  t572 = extract<47:40>(v19558)
  t573 = extract<39:32>(v19558)
  t574 = extract<31:24>(v19558)
  t575 = extract<23:16>(v19558)
  t576 = extract<15:8>(v19558)
  t577 = extract<63:56>(v19598)
  t578 = extract<55:48>(v19598)
  t579 = extract<47:40>(v19598)
  t580 = extract<39:32>(v19598)
  t581 = extract<31:24>(v19598)
  t582 = extract<23:16>(v19598)
  t583 = extract<15:8>(v19598)
  t584 = ((v19716 == 1) ? 0x1 : 0x0)
  t585 = (0x1 | ((v19716 == 1) ? 0x1 : 0x0))
  t586 = zext<?>(v20193)
  t587 = (v20194 & 0x1)
  t588 = extract<63:56>(v20198)
  t589 = extract<55:48>(v20198)
  t590 = extract<47:40>(v20198)
  t591 = extract<39:32>(v20198)
  t592 = extract<31:24>(v20197)
  t593 = extract<23:16>(v20197)
  t594 = extract<15:8>(v20197)
  t595 = extract<63:56>(v20216)
  t596 = extract<55:48>(v20216)
  t597 = extract<47:40>(v20216)
  t598 = extract<39:32>(v20216)
  t599 = extract<31:24>(v20216)
  t600 = extract<23:16>(v20216)
  t601 = extract<15:8>(v20216)
  t602 = extract<63:56>(v20516)
  t603 = extract<55:48>(v20516)
  t604 = extract<47:40>(v20516)
  t605 = extract<39:32>(v20516)
  t606 = extract<31:24>(v20516)
  t607 = extract<23:16>(v20516)
  t608 = extract<15:8>(v20516)
  t609 = extract<63:56>(v21047)
  t610 = extract<55:48>(v21047)
  t611 = extract<47:40>(v21047)
  t612 = extract<39:32>(v21047)
  t613 = extract<31:24>(v21047)
  t614 = extract<23:16>(v21047)
  t615 = extract<15:8>(v21047)
  t616 = extract<63:56>(v21055)
  t617 = extract<55:48>(v21055)
  t618 = extract<47:40>(v21055)
  t619 = extract<39:32>(v21055)
  t620 = extract<31:24>(v21055)
  t621 = extract<23:16>(v21055)
  t622 = extract<15:8>(v21055)
  t623 = extract<63:56>(v21708)
  t624 = extract<55:48>(v21708)
  t625 = extract<47:40>(v21708)
  t626 = extract<39:32>(v21708)
  t627 = extract<31:24>(v21708)
  t628 = extract<23:16>(v21708)
  t629 = extract<15:8>(v21708)
  t630 = extract<63:56>(v21942)
  t631 = extract<55:48>(v21942)
  t632 = extract<47:40>(v21942)
  t633 = extract<39:32>(v21942)
  t634 = extract<31:24>(v21942)
  t635 = extract<23:16>(v21942)
  t636 = extract<15:8>(v21942)
  t637 = extract<63:56>(v22121)
  t638 = extract<55:48>(v22121)
  t639 = extract<47:40>(v22121)
  t640 = extract<39:32>(v22121)
  t641 = extract<31:24>(v22121)
  t642 = extract<23:16>(v22121)
  t643 = extract<15:8>(v22121)
  t644 = extract<63:56>(v22232)
  t645 = extract<55:48>(v22232)
  t646 = extract<47:40>(v22232)
  t647 = extract<39:32>(v22232)
  t648 = extract<31:24>(v22232)
  t649 = extract<23:16>(v22232)
  t650 = extract<15:8>(v22232)
  t651 = zext<?>(v22659)
  t652 = (v22660 & 0x1)
  t653 = extract<63:56>(v23089)
  t654 = extract<55:48>(v23089)
  t655 = extract<47:40>(v23089)
  t656 = extract<39:32>(v23089)
  t657 = extract<31:24>(v23089)
  t658 = extract<23:16>(v23089)
  t659 = extract<15:8>(v23089)
  t660 = extract<63:56>(v23093)
  t661 = extract<55:48>(v23093)
  t662 = extract<47:40>(v23093)
  t663 = extract<39:32>(v23093)
  t664 = extract<31:24>(v23093)
  t665 = extract<23:16>(v23093)
  t666 = extract<15:8>(v23093)
  t667 = extract<63:56>(v23113)
  t668 = extract<55:48>(v23113)
  t669 = extract<47:40>(v23113)
  t670 = extract<39:32>(v23113)
  t671 = extract<31:24>(v23113)
  t672 = extract<23:16>(v23113)
  t673 = extract<15:8>(v23113)
  t674 = extract<63:56>(v23109)
  t675 = extract<55:48>(v23109)
  t676 = extract<47:40>(v23109)
  t677 = extract<39:32>(v23109)
  t678 = extract<31:24>(v23109)
  t679 = extract<23:16>(v23109)
  t680 = extract<15:8>(v23109)
  t681 = extract<63:56>(v23067)
  t682 = extract<55:48>(v23067)
  t683 = extract<47:40>(v23067)
  t684 = extract<39:32>(v23067)
  t685 = extract<31:24>(v23067)
  t686 = extract<23:16>(v23067)
  t687 = extract<15:8>(v23067)
  t688 = extract<63:56>(v23123)
  t689 = extract<55:48>(v23123)
  t690 = extract<47:40>(v23123)
  t691 = extract<39:32>(v23123)
  t692 = extract<31:24>(v23123)
  t693 = extract<23:16>(v23123)
  t694 = extract<15:8>(v23123)
  t695 = extract<63:56>(v23101)
  t696 = extract<55:48>(v23101)
  t697 = extract<47:40>(v23101)
  t698 = extract<39:32>(v23101)
  t699 = extract<31:24>(v23101)
  t700 = extract<23:16>(v23101)
  t701 = extract<15:8>(v23101)
  t702 = extract<63:56>(v23355)
  t703 = extract<55:48>(v23355)
  t704 = extract<47:40>(v23355)
  t705 = extract<39:32>(v23355)
  t706 = extract<31:24>(v23355)
  t707 = extract<23:16>(v23355)
  t708 = extract<15:8>(v23355)
  t709 = extract<63:56>(v23073)
  t710 = extract<55:48>(v23073)
  t711 = extract<47:40>(v23073)
  t712 = extract<39:32>(v23073)
  t713 = extract<31:24>(v23073)
  t714 = extract<23:16>(v23073)
  t715 = extract<15:8>(v23073)
  t716 = extract<63:56>(v23249)
  t717 = extract<55:48>(v23249)
  t718 = extract<47:40>(v23249)
  t719 = extract<39:32>(v23249)
  t720 = extract<31:24>(v23249)
  t721 = extract<23:16>(v23249)
  t722 = extract<15:8>(v23249)
  t723 = extract<31:24>(v23083)
  t724 = extract<23:16>(v23083)
  t725 = extract<15:8>(v23083)
  t726 = extract<7:0>(v23083)
  t727 = extract<31:0>(v23083)
  t728 = extract<63:56>(v23436)
  t729 = extract<55:48>(v23436)
  t730 = extract<47:40>(v23436)
  t731 = extract<39:32>(v23436)
  t732 = extract<31:24>(v23436)
  t733 = extract<23:16>(v23436)
  t734 = extract<15:8>(v23436)
  t735 = extract<63:56>(v23476)
  t736 = extract<55:48>(v23476)
  t737 = extract<47:40>(v23476)
  t738 = extract<39:32>(v23476)
  t739 = extract<31:24>(v23476)
  t740 = extract<23:16>(v23476)
  t741 = extract<15:8>(v23476)
  t742 = (v23476 - 0xf)
  t743 = (v23476 - 0x20)
  t744 = (v23476 - 0x80000)
  t745 = (v23795 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808c0b3d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814a7127: mov rbp, rsp
    rbp = v2770;

    // 0x1814a7131: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1814a713c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1814a7148: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1814a7154: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1814a7160: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1814a716f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1814a71ac: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1814a71d1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1814a71eb: add rax, rdx
    rax = v2969;

    // 0x1814a71ee: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1814a721f: mov r14, r8
    r14 = v2857;

    // 0x1814a7241: mov rdi, r10
    rdi = v3000;

    // 0x1814a7244: xor rdi, rsi
    rdi = v3064;

    // 0x1814a724b: mov rcx, rdi
    rcx = v3075;

    // 0x1814a7252: mov rax, rdi
    rax = v3075;

    // 0x1814a727e: mov rdi, r10
    rdi = v3000;

    // 0x1814a7281: xor rdi, rsi
    rdi = v3136;

    // 0x1814a7288: mov rcx, rdi
    rcx = v3147;

    // 0x1814a728f: mov rdx, rdi
    rdx = v3147;

    // 0x1814a72ad: mov rdi, r10
    rdi = v3000;

    // 0x1814a72b0: xor rdi, rsi
    rdi = v3194;

    // 0x1814a72b7: mov rcx, rdi
    rcx = v3205;

    // 0x1814a72be: mov r8, rdi
    r8 = v3205;

    // 0x1814a72c5: shr r8, cl
    r8 = v3220;

    // 0x1814a72f9: mov rdi, r10
    rdi = v3000;

    // 0x1814a72fc: xor rdi, rsi
    rdi = v3277;

    // 0x1814a7303: mov rcx, rdi
    rcx = v3288;

    // 0x1814a730a: mov r8, rdi
    r8 = v3288;

    // 0x1814a7332: mov rax, r10
    rax = v3000;

    // 0x1814a7339: mov rdx, rax
    rdx = v3357;

    // 0x1814a7343: mov rcx, r10
    rcx = v3000;

    // 0x1814a73cc: mov r11, r10
    r11 = v3000;

    // 0x1814a73e7: mov rax, qword ptr [rbp - 0x20]
    rax = v3037;

    // 0x1814a7409: mov rax, r10
    rax = v3000;

    // 0x1814a740c: xor rax, r14
    rax = v3687;

    // 0x1814a7413: mov rcx, rax
    rcx = v3698;

    // 0x1814a741a: mov rdx, rax
    rdx = v3698;

    // 0x1814a742e: mov rsi, r10
    rsi = v3000;

    // 0x1814a7431: xor rsi, r8
    rsi = v3727;

    // 0x1814a7438: mov rcx, rsi
    rcx = v3738;

    // 0x1814a743f: mov rdi, rsi
    rdi = v3738;

    // 0x1814a7471: mov rsi, r10
    rsi = v3000;

    // 0x1814a7474: xor rsi, rdx
    rsi = v3805;

    // 0x1814a747b: mov rcx, rsi
    rcx = v3816;

    // 0x1814a7482: mov r8, rsi
    r8 = v3816;

    // 0x1814a74ad: mov r8, r10
    r8 = v3000;

    // 0x1814a74b0: xor r8, rsi
    r8 = v3872;

    // 0x1814a74b7: mov rcx, r8
    rcx = v3883;

    // 0x1814a74be: mov r14, r8
    r14 = v3883;

    // 0x1814a74f6: mov r14, qword ptr [rbp - 0x60]
    r14 = v3106;

    // 0x1814a74fa: imul r14, rcx
    r14 = v3989;

    // 0x1814a7508: mov rbx, r10
    rbx = v3000;

    // 0x1814a7516: mov rdx, r10
    rdx = v3000;

    // 0x1814a751f: mov rdi, rdx
    rdi = v4037;

    // 0x1814a75b1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3668;

    // 0x1814a75b5: imul rcx, rax
    rcx = v4309;

    // 0x1814a75db: add r13, rax
    r13 = v4357;

    // 0x1814a7600: mov rax, r11
    rax = v4379;

    // 0x1814a7609: mov rdi, rax
    rdi = v4403;

    // 0x1814a7634: mov rcx, r11
    rcx = v4379;

    // 0x1814a7657: mov r14, qword ptr [rbp - 0x78]
    r14 = v3000;

    // 0x1814a765b: mov rdi, r14
    rdi = v4536;

    // 0x1814a765e: xor rdi, rsi
    rdi = v4534;

    // 0x1814a7665: mov rcx, rdi
    rcx = v4547;

    // 0x1814a766c: mov rax, rdi
    rax = v4547;

    // 0x1814a7697: mov rdi, r14
    rdi = v4536;

    // 0x1814a769a: xor rdi, rsi
    rdi = v4603;

    // 0x1814a76a1: mov rcx, rdi
    rcx = v4614;

    // 0x1814a76a8: mov rdx, rdi
    rdx = v4614;

    // 0x1814a76c6: mov rdi, r14
    rdi = v4536;

    // 0x1814a76c9: xor rdi, rsi
    rdi = v4661;

    // 0x1814a76d0: mov rcx, rdi
    rcx = v4672;

    // 0x1814a76d7: mov r8, rdi
    r8 = v4672;

    // 0x1814a7712: mov rdi, r14
    rdi = v4536;

    // 0x1814a7715: xor rdi, rsi
    rdi = v4744;

    // 0x1814a771c: mov rcx, rdi
    rcx = v4755;

    // 0x1814a7723: mov r8, rdi
    r8 = v4755;

    // 0x1814a7791: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3379;

    // 0x1814a77aa: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3357;

    // 0x1814a77d9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3976;

    // 0x1814a77e0: imul rdx, rax
    rdx = v4813;

    // 0x1814a77fa: mov r8, r11
    r8 = v4379;

    // 0x1814a7808: mov r9, r8
    r9 = v5124;

    // 0x1814a7838: mov rcx, r11
    rcx = v4379;

    // 0x1814a786f: mov r15, r14
    r15 = v4536;

    // 0x1814a7872: mov rdi, r14
    rdi = v4536;

    // 0x1814a7875: xor rdi, r11
    rdi = v5271;

    // 0x1814a787c: mov rcx, rdi
    rcx = v5284;

    // 0x1814a7883: mov r9, rdi
    r9 = v5284;

    // 0x1814a789a: xor r14, r8
    r14 = v5320;

    // 0x1814a78a1: mov rcx, r14
    rcx = v5329;

    // 0x1814a78a8: mov rdi, r14
    rdi = v5329;

    // 0x1814a78ca: mov r11, r15
    r11 = v5273;

    // 0x1814a78cd: xor r11, r8
    r11 = v5380;

    // 0x1814a78d4: mov rcx, r11
    rcx = v5391;

    // 0x1814a78db: mov r14, r11
    r14 = v5391;

    // 0x1814a7916: mov r11, r15
    r11 = v5273;

    // 0x1814a7919: xor r11, r8
    r11 = v5463;

    // 0x1814a7920: mov rcx, r11
    rcx = v5474;

    // 0x1814a7927: mov r14, r11
    r14 = v5474;

    // 0x1814a799a: mov r8, qword ptr [rbp - 0x60]
    r8 = v4037;

    // 0x1814a79ec: mov r14, qword ptr [rbp - 0x40]
    r14 = v4296;

    // 0x1814a79f6: imul rcx, r11
    rcx = v5532;

    // 0x1814a79fa: add rcx, rax
    rcx = v5804;

    // 0x1814a7a04: mov r11, qword ptr [rbp - 0x28]
    r11 = v2899;

    // 0x1814a7a1a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2857;

    // 0x1814a7a21: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3037;

    // 0x1814a7a25: mov rdx, rdi
    rdx = v5845;

    // 0x1814a7a55: imul rsi, r14
    rsi = v5886;

    // 0x1814a7a5f: mov r10, qword ptr [rbp - 0x18]
    r10 = v3976;

    // 0x1814a7a63: imul rcx, r10
    rcx = v5859;

    // 0x1814a7a82: add rax, rsi
    rax = v5946;

    // 0x1814a7a9d: mov rsi, rax
    rsi = v5968;

    // 0x1814a7aa0: mov r9, rax
    r9 = v5968;

    // 0x1814a7aa3: xor rsi, rdx
    rsi = v5970;

    // 0x1814a7aaa: mov rcx, rsi
    rcx = v5983;

    // 0x1814a7ab1: mov rax, rsi
    rax = v5983;

    // 0x1814a7ac8: mov r8, r9
    r8 = v5974;

    // 0x1814a7acb: mov r13, r9
    r13 = v5974;

    // 0x1814a7ace: xor r8, rdi
    r8 = v6019;

    // 0x1814a7ad5: mov rcx, r8
    rcx = v6032;

    // 0x1814a7adc: mov rsi, r8
    rsi = v6032;

    // 0x1814a7afe: mov r8, r9
    r8 = v5974;

    // 0x1814a7b01: xor r8, rdi
    r8 = v6083;

    // 0x1814a7b08: mov rcx, r8
    rcx = v6094;

    // 0x1814a7b0f: mov r9, r8
    r9 = v6094;

    // 0x1814a7b47: mov r8, r13
    r8 = v6023;

    // 0x1814a7b4a: xor r8, rsi
    r8 = v6160;

    // 0x1814a7b51: mov rcx, r8
    rcx = v6171;

    // 0x1814a7b58: mov r9, r8
    r9 = v6171;

    // 0x1814a7b8c: mov r8, r13
    r8 = v6023;

    // 0x1814a7b8f: xor r8, rdi
    r8 = v6243;

    // 0x1814a7b96: mov rcx, r8
    rcx = v6254;

    // 0x1814a7b9d: mov r9, r8
    r9 = v6254;

    // 0x1814a7bda: sub rax, rdx
    rax = v6337;

    // 0x1814a7bdd: imul rax, r10
    rax = v6339;

    // 0x1814a7be1: add rax, rdx
    rax = v6347;

    // 0x1814a7bee: mov rdi, r13
    rdi = v6023;

    // 0x1814a7bf1: xor rdi, rsi
    rdi = v6359;

    // 0x1814a7bf8: mov rcx, rdi
    rcx = v6370;

    // 0x1814a7bff: mov rdx, rdi
    rdx = v6370;

    // 0x1814a7c13: mov r9, r13
    r9 = v6023;

    // 0x1814a7c16: xor r9, r8
    r9 = v6399;

    // 0x1814a7c1d: mov rcx, r9
    rcx = v6410;

    // 0x1814a7c24: mov r10, r9
    r10 = v6410;

    // 0x1814a7c56: mov rdi, r13
    rdi = v6023;

    // 0x1814a7c59: xor rdi, rsi
    rdi = v6477;

    // 0x1814a7c60: mov rcx, rdi
    rcx = v6488;

    // 0x1814a7c67: mov r9, rdi
    r9 = v6488;

    // 0x1814a7c99: mov rdi, rsi
    rdi = v6562;

    // 0x1814a7cb3: mov r9, r13
    r9 = v6023;

    // 0x1814a7cbd: xor r9, r8
    r9 = v6587;

    // 0x1814a7cc4: mov rcx, r9
    rcx = v6609;

    // 0x1814a7ccb: mov r10, r9
    r10 = v6609;

    // 0x1814a7cff: mov rbx, r8
    rbx = v6679;

    // 0x1814a7d10: mov r9, r13
    r9 = v6023;

    // 0x1814a7d13: xor r9, r8
    r9 = v6699;

    // 0x1814a7d1a: mov rcx, r9
    rcx = v6710;

    // 0x1814a7d21: mov r10, r9
    r10 = v6710;

    // 0x1814a7d3c: mov rdx, r10
    rdx = v6750;

    // 0x1814a7d42: sub rdx, rdi
    rdx = v6770;

    // 0x1814a7d55: mov r8, r11
    r8 = v5826;

    // 0x1814a7d62: lea r8, [rax + rdi]
    r8 = v6351;

    // 0x1814a7d66: add r8, rcx
    r8 = v6818;

    // 0x1814a7d77: add r8, rsi
    r8 = v6820;

    // 0x1814a7d8e: add rax, rdi
    rax = v6871;

    // 0x1814a7d91: add rax, rcx
    rax = v6879;

    // 0x1814a7d94: add rax, rsi
    rax = v6887;

    // 0x1814a7db0: add rcx, rdx
    rcx = v6905;

    // 0x1814a7e05: mov r9, rdx
    r9 = v7058;

    // 0x1814a7e0c: or rsi, r9
    rsi = v7068;

    // 0x1814a7e45: or rsi, rax
    rsi = v7161;

    // 0x1814a7e48: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4379;

    // 0x1814a7e8d: mov r11, r10
    r11 = v7273;

    // 0x1814a7e94: or r8, r11
    r8 = v7283;

    // 0x1814a7e97: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4403;

    // 0x1814a7ecf: or r8, rax
    r8 = v7369;

    // 0x1814a7ed2: sub r8, rsi
    r8 = v7383;

    // 0x1814a7eda: add r8, rsi
    r8 = v7177;

    // 0x1814a7edd: mov r12, qword ptr [rbp - 0x18]
    r12 = v3976;

    // 0x1814a7ee1: or r12, qword ptr [rbp - 0x20]
    r12 = v7410;

    // 0x1814a7ee5: mov r15, qword ptr [rbp - 0x108]
    r15 = v2805;

    // 0x1814a7eec: sub r15, r8
    r15 = v7419;

    // 0x1814a7eef: mov r10, r15
    r10 = v7421;

    // 0x1814a7ef2: imul r10, r12
    r10 = v7429;

    // 0x1814a7ef6: mov r9, qword ptr [rbp - 0x30]
    r9 = v5832;

    // 0x1814a7f1c: mov r11, rdi
    r11 = v7498;

    // 0x1814a7f23: or r14, r11
    r14 = v7508;

    // 0x1814a7f63: sub r14, r8
    r14 = v7622;

    // 0x1814a7f66: add r14, rdi
    r14 = v7613;

    // 0x1814a7f69: sub r14, r10
    r14 = t1;

    // 0x1814a7f71: lea rdi, [r10 + r14]
    rdi = v7431;

    // 0x1814a7f75: sub r15, rdi
    r15 = t2;

    // 0x1814a7f78: add rdi, r8
    rdi = v7657;

    // 0x1814a7f7b: mov r9, r15
    r9 = v7659;

    // 0x1814a7f83: add rdi, r9
    rdi = v7667;

    // 0x1814a7fa9: mov rbx, rcx
    rbx = v7743;

    // 0x1814a7fb0: or rdx, rbx
    rdx = v7753;

    // 0x1814a7fb3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5124;

    // 0x1814a7ff1: sub rdx, r8
    rdx = v7855;

    // 0x1814a7ff8: add rdx, rax
    rdx = v7870;

    // 0x1814a7ffb: sub rdx, r10
    rdx = t1;

    // 0x1814a7ffe: sub rdx, r14
    rdx = v7885;

    // 0x1814a8001: sub rdx, r9
    rdx = v7893;

    // 0x1814a8004: sub r15, r9
    r15 = v7659;

    // 0x1814a800c: add rdi, rdx
    rdi = v7681;

    // 0x1814a800f: sub r15, rdx
    r15 = v7909;

    // 0x1814a8012: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6913;

    // 0x1814a801a: add r15, rdi
    r15 = v7921;

    // 0x1814a801d: mov r8, r15
    r8 = v7943;

    // 0x1814a802c: mov rax, qword ptr [rbp - 0x70]
    rax = v2857;

    // 0x1814a803a: mov r14, qword ptr [rbp - 0x38]
    r14 = v6679;

    // 0x1814a8046: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2831;

    // 0x1814a804d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6023;

    // 0x1814a8054: sub rcx, rdx
    rcx = v8016;

    // 0x1814a8057: or rax, rsi
    rax = v8009;

    // 0x1814a805a: imul rax, rcx
    rax = v8020;

    // 0x1814a805e: add rax, rdx
    rax = v8035;

    // 0x1814a8061: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3000;

    // 0x1814a8077: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3379;

    // 0x1814a8087: or rdi, rcx
    rdi = v8055;

    // 0x1814a8090: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3357;

    // 0x1814a80ae: or rdi, rcx
    rdi = v8130;

    // 0x1814a80b1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4952;

    // 0x1814a80bc: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4924;

    // 0x1814a80c0: or rbx, rcx
    rbx = v8153;

    // 0x1814a80ce: or rbx, rcx
    rbx = v8162;

    // 0x1814a80d4: mov r15, qword ptr [rbp - 0x58]
    r15 = v5065;

    // 0x1814a80d8: imul rbx, r15
    rbx = v8185;

    // 0x1814a80e0: mov r9, qword ptr [rbp - 0x118]
    r9 = v2844;

    // 0x1814a80e7: sub r9, rsi
    r9 = t3;

    // 0x1814a80ea: mov rcx, r12
    rcx = v7412;

    // 0x1814a80ed: imul rcx, r9
    rcx = v8203;

    // 0x1814a80fd: mov r11, qword ptr [rbp - 0x60]
    r11 = v4037;

    // 0x1814a810c: or rdx, r11
    rdx = v8219;

    // 0x1814a8116: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1814a811d: mov r10, qword ptr [rbp - 0x28]
    r10 = v6930;

    // 0x1814a812c: mov rax, qword ptr [rbp - 0x98]
    rax = v4017;

    // 0x1814a8141: or rdx, rax
    rdx = v8329;

    // 0x1814a8147: add rbx, rcx
    rbx = t4;

    // 0x1814a814a: mov rax, rdx
    rax = v8343;

    // 0x1814a814d: sub rax, rbx
    rax = t5;

    // 0x1814a8150: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5667;

    // 0x1814a815b: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5645;

    // 0x1814a8162: or rbx, r10
    rbx = v8378;

    // 0x1814a8168: mov r10, qword ptr [rbp - 0x48]
    r10 = v6544;

    // 0x1814a8170: lea r8, [rcx + rax]
    r8 = v8213;

    // 0x1814a8174: sub r9, r8
    r9 = t6;

    // 0x1814a8177: add r8, rsi
    r8 = t7;

    // 0x1814a817d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5703;

    // 0x1814a8188: add rbx, rsi
    rbx = v8428;

    // 0x1814a818b: sub rbx, rcx
    rbx = t8;

    // 0x1814a818e: sub rbx, rax
    rbx = v8443;

    // 0x1814a8191: mov rax, r9
    rax = v8402;

    // 0x1814a8198: add r8, rax
    r8 = v8410;

    // 0x1814a819b: sub rbx, rax
    rbx = v8451;

    // 0x1814a819e: sub r9, rax
    r9 = v8402;

    // 0x1814a81a1: mov r13, qword ptr [rbp - 0x40]
    r13 = v6836;

    // 0x1814a81a9: add r8, rbx
    r8 = v8465;

    // 0x1814a81ac: mov rax, r9
    rax = v8481;

    // 0x1814a81af: sub rax, rbx
    rax = v8503;

    // 0x1814a81b7: add rax, r8
    rax = v8495;

    // 0x1814a81c1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2857;

    // 0x1814a81cd: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5832;

    // 0x1814a81d1: mov r8, rsi
    r8 = v8555;

    // 0x1814a81d7: mov r9, qword ptr [rbp - 0x50]
    r9 = v4379;

    // 0x1814a81db: mov rax, r9
    rax = v8566;

    // 0x1814a81e1: sub rax, r8
    rax = v8570;

    // 0x1814a81e4: mov r11, r15
    r11 = v8193;

    // 0x1814a81eb: add rax, r8
    rax = v8559;

    // 0x1814a81ee: mov r8, qword ptr [rbp - 0x120]
    r8 = v2941;

    // 0x1814a81f5: sub r8, rax
    r8 = v8599;

    // 0x1814a81f8: mov r15, r12
    r15 = v7412;

    // 0x1814a81fb: imul r15, r8
    r15 = v8601;

    // 0x1814a81ff: mov rcx, rbx
    rcx = v8536;

    // 0x1814a820b: sub rsi, rax
    rsi = v8632;

    // 0x1814a820e: sub rsi, r15
    rsi = t9;

    // 0x1814a8218: lea rcx, [r15 + rsi]
    rcx = v8611;

    // 0x1814a821c: sub r8, rcx
    r8 = t10;

    // 0x1814a821f: add rcx, rax
    rcx = v8666;

    // 0x1814a8222: sub r9, rax
    r9 = v8659;

    // 0x1814a8225: sub r9, r15
    r9 = t9;

    // 0x1814a8228: sub r9, rsi
    r9 = v8692;

    // 0x1814a822b: mov rax, r8
    rax = v8668;

    // 0x1814a8232: add rcx, rax
    rcx = v8676;

    // 0x1814a8235: sub r9, rax
    r9 = v8700;

    // 0x1814a8238: sub r8, rax
    r8 = v8668;

    // 0x1814a823b: mov rbx, r13
    rbx = v8489;

    // 0x1814a8242: add rcx, r9
    rcx = v8714;

    // 0x1814a8245: mov rax, r8
    rax = v8730;

    // 0x1814a8248: sub rax, r9
    rax = v8752;

    // 0x1814a824b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6913;

    // 0x1814a8253: add rax, rcx
    rax = v8744;

    // 0x1814a8256: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x1814a8264: mov r8, qword ptr [rbp - 0x78]
    r8 = v3000;

    // 0x1814a826b: imul r11, r8
    r11 = v8791;

    // 0x1814a826f: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2985;

    // 0x1814a8284: add r11, r12
    r11 = v8799;

    // 0x1814a828e: mov r9, r10
    r9 = v8394;

    // 0x1814a8291: add r12, rdx
    r12 = v8843;

    // 0x1814a8294: add rax, r12
    rax = v8849;

    // 0x1814a8297: sub rsi, r12
    rsi = v8815;

    // 0x1814a829d: sub r8, rdx
    r8 = v8873;

    // 0x1814a82a0: mov rcx, rsi
    rcx = v8865;

    // 0x1814a82a7: add rax, rcx
    rax = v8891;

    // 0x1814a82aa: sub r8, rcx
    r8 = v8881;

    // 0x1814a82ad: sub rsi, rcx
    rsi = v8865;

    // 0x1814a82b0: mov rcx, r8
    rcx = v8903;

    // 0x1814a82b7: add rax, rcx
    rax = v8921;

    // 0x1814a82ba: mov rdx, rcx
    rdx = v8921;

    // 0x1814a82bd: mov rcx, rsi
    rcx = v8911;

    // 0x1814a82c0: sub rcx, rdx
    rcx = v8935;

    // 0x1814a82c7: add rcx, rax
    rcx = v8925;

    // 0x1814a82ca: mov r12, r13
    r12 = v8776;

    // 0x1814a82f3: sub rcx, rax
    rcx = v8984;

    // 0x1814a82f6: add rax, qword ptr [rbp - 0xb8]
    rax = v2792;

    // 0x1814a830e: add rdx, rcx
    rdx = v9004;

    // 0x1814a8322: mov rax, qword ptr [rbp - 0x20]
    rax = v6315;

    // 0x1814a832a: add rcx, qword ptr [rbp - 0x130]
    rcx = v2818;

    // 0x1814a8349: add rax, rdx
    rax = v9057;

    // 0x1814a834c: imul rax, qword ptr [rbp - 0x18]
    rax = v9059;

    // 0x1814a8366: sub rdx, rdi
    rdx = v9071;

    // 0x1814a837a: sub rdx, r8
    rdx = v9087;

    // 0x1814a8384: sub rdx, rsi
    rdx = v9109;

    // 0x1814a839b: add rax, rdi
    rax = v9151;

    // 0x1814a839e: add rax, r8
    rax = v9159;

    // 0x1814a83a1: add rax, rsi
    rax = v9167;

    // 0x1814a83a4: add rax, r9
    rax = v9175;

    // 0x1814a83bf: pop rbp
    rbp = v2057;

    // 0x18155192b: mov rbp, rsp
    rbp = v9222;

    // 0x181551935: mov rax, qword ptr [r12]
    rax = v8275;

    // 0x181551940: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x181551948: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9016;

    // 0x181551981: mov r14, rsi
    r14 = v9301;

    // 0x18155198b: mov rdx, rax
    rdx = v9305;

    // 0x181551991: mov rsi, rdx
    rsi = v9309;

    // 0x1815519ab: add rcx, rdi
    rcx = v9341;

    // 0x1815519bb: mov rdi, rdx
    rdi = v9309;

    // 0x1815519d5: add rsi, r8
    rsi = v9390;

    // 0x1815519e5: mov rdi, rdx
    rdi = v9309;

    // 0x1815519f8: mov rdi, qword ptr [r12 + 0x38]
    rdi = v7951;

    // 0x181551a08: add r8, r9
    r8 = v9452;

    // 0x181551a12: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181551a1e: mov rdi, qword ptr [r12 + 0x78]
    rdi = v8039;

    // 0x181551a2a: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8517;

    // 0x181551a39: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x181551a48: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v8768;

    // 0x181551a57: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x181551a84: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8949;

    // 0x181551aed: mov r10, rdx
    r10 = v9309;

    // 0x181551b07: add r8, r11
    r8 = v9684;

    // 0x181551b5c: add rsi, r8
    rsi = v9782;

    // 0x181551b9f: mov rdx, r15
    rdx = v9257;

    // 0x181551bde: mov rsi, rbx
    rsi = v9259;

    // 0x181551bfc: add rax, rdx
    rax = v9958;

    // 0x181551c1a: mov r14, rsi
    r14 = v9923;

    // 0x181551c2e: mov rdi, rax
    rdi = v10002;

    // 0x181551c31: mov r15, rax
    r15 = v10002;

    // 0x181551c45: mov r9, rbx
    r9 = v9976;

    // 0x181551c48: xor r9, r8
    r9 = v10033;

    // 0x181551c4f: mov rcx, r9
    rcx = v10044;

    // 0x181551c56: mov rax, r9
    rax = v10044;

    // 0x181551c7e: mov r9, rbx
    r9 = v9976;

    // 0x181551c81: xor r9, r8
    r9 = v10094;

    // 0x181551c88: mov rcx, r9
    rcx = v10105;

    // 0x181551c8f: mov rdi, r9
    rdi = v10105;

    // 0x181551cad: mov r9, rbx
    r9 = v9976;

    // 0x181551cb0: xor r9, r8
    r9 = v10152;

    // 0x181551cb7: mov rcx, r9
    rcx = v10163;

    // 0x181551cbe: mov r10, r9
    r10 = v10163;

    // 0x181551cf9: mov r9, rbx
    r9 = v9976;

    // 0x181551cfc: xor r9, r8
    r9 = v10235;

    // 0x181551d03: mov rcx, r9
    rcx = v10246;

    // 0x181551d0a: mov r10, r9
    r10 = v10246;

    // 0x181551d31: mov rax, rbx
    rax = v9976;

    // 0x181551d38: mov rdi, rbx
    rdi = v9976;

    // 0x181551d3f: mov rdx, rbx
    rdx = v9976;

    // 0x181551db4: mov r8, rdx
    r8 = v10329;

    // 0x181551dd1: mov r9, r15
    r9 = v10012;

    // 0x181551dfa: imul rsi, rcx
    rsi = v10075;

    // 0x181551dfe: mov rax, r11
    rax = v9903;

    // 0x181551e01: mov rcx, r11
    rcx = v9903;

    // 0x181551e08: mov r9, rcx
    r9 = v10625;

    // 0x181551e19: mov rcx, r11
    rcx = v9903;

    // 0x181551e26: mov rcx, r11
    rcx = v9903;

    // 0x181551e35: sub r8, r11
    r8 = v10684;

    // 0x181551e5c: mov r8, r11
    r8 = v9903;

    // 0x181551e6d: mov r14, rax
    r14 = v10621;

    // 0x181551e70: xor r14, r11
    r14 = v10773;

    // 0x181551e77: mov rcx, r14
    rcx = v10784;

    // 0x181551e7e: mov r9, r14
    r9 = v10784;

    // 0x181551ea2: mov r14, rax
    r14 = v10621;

    // 0x181551ea5: xor r14, r11
    r14 = v10840;

    // 0x181551eac: mov rcx, r14
    rcx = v10851;

    // 0x181551eb3: mov r10, r14
    r10 = v10851;

    // 0x181551ed1: mov r14, rax
    r14 = v10621;

    // 0x181551edb: xor r14, r11
    r14 = v10898;

    // 0x181551ee2: mov rcx, r14
    rcx = v10920;

    // 0x181551ee9: mov r15, r14
    r15 = v10920;

    // 0x181551f24: xor rax, r11
    rax = v10992;

    // 0x181551f2b: mov rcx, rax
    rcx = v11001;

    // 0x181551f32: mov r15, rax
    r15 = v11001;

    // 0x181551f6c: imul rdi, rcx
    rdi = v10568;

    // 0x181551f95: add r12, rcx
    r12 = v11153;

    // 0x181551fbd: mov rdx, rcx
    rdx = v11175;

    // 0x181551fc0: mov rdi, rcx
    rdi = v11175;

    // 0x181551fe4: mov rsi, rdx
    rsi = v11256;

    // 0x181551fee: mov rsi, rdi
    rsi = v11206;

    // 0x18155202d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10329;

    // 0x181552031: mov rax, rcx
    rax = v11380;

    // 0x181552050: mov rsi, rdx
    rsi = v11415;

    // 0x18155205c: mov rdx, rax
    rdx = v11384;

    // 0x18155208a: mov rax, rcx
    rax = v11380;

    // 0x1815520c0: mov rbx, rdx
    rbx = v11552;

    // 0x181552180: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11563;

    // 0x1815521cd: mov rax, qword ptr [rbp - 0x30]
    rax = v11604;

    // 0x1815521d3: mov r14, qword ptr [rbp - 0x10]
    r14 = v11624;

    // 0x18155221e: mov r14, qword ptr [rbp - 0x88]
    r14 = v11693;

    // 0x18155224a: mov r15, qword ptr [rbp - 0x18]
    r15 = v11867;

    // 0x181552299: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11752;

    // 0x1815522ad: mov r10, qword ptr [rbp - 0xe0]
    r10 = v11770;

    // 0x1815522d6: mov r14, qword ptr [rbp - 0x98]
    r14 = v11968;

    // 0x1815522f5: mov r15, qword ptr [rbp - 0x10]
    r15 = v12074;

    // 0x18155232c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11395;

    // 0x18155233d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v11422;

    // 0x181552347: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v11552;

    // 0x18155236d: mov r8, qword ptr [rbp - 0x30]
    r8 = v11604;

    // 0x181552375: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11526;

    // 0x181552380: mov r8, qword ptr [rbp - 0x40]
    r8 = v11504;

    // 0x1815523cb: mov rax, rdx
    rax = v12778;

    // 0x1815523f1: mov rdi, rdx
    rdi = v12839;

    // 0x18155243d: mov rcx, r15
    rcx = v12461;

    // 0x181552440: or rcx, r9
    rcx = v12972;

    // 0x181552454: or rsi, r14
    rsi = v12997;

    // 0x181552461: mov r10, rsi
    r10 = v13004;

    // 0x181552464: xor r10, r9
    r10 = v13011;

    // 0x18155246b: mov rcx, r10
    rcx = v13022;

    // 0x181552472: mov r8, r10
    r8 = v13022;

    // 0x181552486: mov r14, rsi
    r14 = v13004;

    // 0x181552489: xor r14, r11
    r14 = v13051;

    // 0x181552490: mov rcx, r14
    rcx = v13062;

    // 0x181552497: mov rdi, r14
    rdi = v13062;

    // 0x1815524c9: mov r10, rsi
    r10 = v13004;

    // 0x1815524cc: xor r10, r8
    r10 = v13129;

    // 0x1815524d3: mov rcx, r10
    rcx = v13140;

    // 0x1815524da: mov r11, r10
    r11 = v13140;

    // 0x181552508: xor rsi, r9
    rsi = v13203;

    // 0x18155250f: mov rcx, rsi
    rcx = v13212;

    // 0x181552516: mov r10, rsi
    r10 = v13212;

    // 0x18155254c: mov r15, qword ptr [rbp - 0x138]
    r15 = v10604;

    // 0x181552556: imul rax, qword ptr [rbp - 0x70]
    rax = v11468;

    // 0x18155255b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v11175;

    // 0x181552562: mov rdx, rsi
    rdx = v13326;

    // 0x181552573: add rsi, rcx
    rsi = v13337;

    // 0x181552597: mov r14, qword ptr [rbp - 0x120]
    r14 = v10621;

    // 0x18155259e: mov r9, r14
    r9 = v13381;

    // 0x1815525a1: xor r9, rdi
    r9 = v13379;

    // 0x1815525a8: mov rcx, r9
    rcx = v13392;

    // 0x1815525af: mov r8, r9
    r8 = v13392;

    // 0x1815525cd: mov r9, r14
    r9 = v13381;

    // 0x1815525d0: xor r9, rdi
    r9 = v13439;

    // 0x1815525d7: mov rcx, r9
    rcx = v13450;

    // 0x1815525de: mov rsi, r9
    rsi = v13450;

    // 0x181552609: mov r10, r14
    r10 = v13381;

    // 0x18155260c: xor r10, r9
    r10 = v13506;

    // 0x181552613: mov rcx, r10
    rcx = v13517;

    // 0x18155261a: mov r8, r10
    r8 = v13517;

    // 0x181552638: mov r10, r14
    r10 = v13381;

    // 0x18155263b: xor r10, r9
    r10 = v13564;

    // 0x181552642: mov rcx, r10
    rcx = v13575;

    // 0x181552649: mov r11, r10
    r11 = v13575;

    // 0x181552684: mov r12, qword ptr [rbp - 0x68]
    r12 = v11362;

    // 0x181552696: sub rsi, r14
    rsi = v13676;

    // 0x181552699: mov r9, rbx
    r9 = v13347;

    // 0x1815526c9: mov r11, qword ptr [rbp - 0x80]
    r11 = v10625;

    // 0x1815526fb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v11094;

    // 0x181552705: imul rcx, r10
    rcx = v13649;

    // 0x181552709: add rcx, rdx
    rcx = v13868;

    // 0x181552713: mov r12, qword ptr [rbp - 0x128]
    r12 = v9303;

    // 0x18155272c: mov r13, qword ptr [rbp - 0x140]
    r13 = v9923;

    // 0x181552736: mov r8, qword ptr [rbp - 0x50]
    r8 = v10002;

    // 0x18155273a: mov rcx, r8
    rcx = v13909;

    // 0x18155276a: imul rsi, rdi
    rsi = v13950;

    // 0x181552774: imul rax, r15
    rax = v13923;

    // 0x181552793: add rdx, rsi
    rdx = v14008;

    // 0x1815527a7: mov r9, qword ptr [rbp - 0x78]
    r9 = v10329;

    // 0x1815527ab: mov rsi, r9
    rsi = v14041;

    // 0x1815527ae: xor rsi, rax
    rsi = v14039;

    // 0x1815527b5: mov rcx, rsi
    rcx = v14052;

    // 0x1815527bc: mov rdi, rsi
    rdi = v14052;

    // 0x1815527d0: mov r10, r9
    r10 = v14041;

    // 0x1815527d3: xor r10, r8
    r10 = v14081;

    // 0x1815527da: mov rcx, r10
    rcx = v14092;

    // 0x1815527e1: mov r14, r10
    r14 = v14092;

    // 0x181552809: mov rdx, rax
    rdx = v14152;

    // 0x18155281d: mov rsi, r9
    rsi = v14041;

    // 0x181552820: xor rsi, rax
    rsi = v14172;

    // 0x181552827: mov rcx, rsi
    rcx = v14183;

    // 0x18155282e: mov r8, rsi
    r8 = v14183;

    // 0x181552860: mov r14, r15
    r14 = v13313;

    // 0x181552863: mov rsi, r15
    rsi = v13313;

    // 0x181552866: imul rsi, rax
    rsi = v14250;

    // 0x18155287c: mov r10, r9
    r10 = v14041;

    // 0x18155287f: xor r10, r8
    r10 = v14276;

    // 0x181552886: mov rcx, r10
    rcx = v14287;

    // 0x18155288d: mov r15, r10
    r15 = v14287;

    // 0x1815528cd: mov r8, r9
    r8 = v14041;

    // 0x1815528d0: xor r8, rax
    r8 = v14376;

    // 0x1815528d7: mov rcx, r8
    rcx = v14387;

    // 0x1815528de: mov r9, r8
    r9 = v14387;

    // 0x1815528f5: mov r15, r11
    r15 = v13896;

    // 0x1815528f8: xor r15, r10
    r15 = v14423;

    // 0x1815528ff: mov rcx, r15
    rcx = v14434;

    // 0x181552906: mov r8, r15
    r8 = v14434;

    // 0x18155292f: mov r10, r11
    r10 = v13896;

    // 0x181552932: xor r10, rdi
    r10 = v14496;

    // 0x181552939: mov rcx, r10
    rcx = v14507;

    // 0x181552940: mov rax, r10
    rax = v14507;

    // 0x18155295e: mov r10, r11
    r10 = v13896;

    // 0x181552961: xor r10, rdi
    r10 = v14554;

    // 0x181552968: mov rcx, r10
    rcx = v14565;

    // 0x18155296f: mov r15, r10
    r15 = v14565;

    // 0x1815529a4: mov r10, rax
    r10 = v14634;

    // 0x1815529c1: imul r15, r14
    r15 = v14658;

    // 0x1815529d9: mov rcx, r12
    rcx = v13890;

    // 0x1815529e8: mov rbx, r12
    rbx = v13890;

    // 0x1815529f2: or rax, r13
    rax = v14688;

    // 0x1815529f9: sub r15, rdi
    r15 = v14660;

    // 0x181552a1d: mov r12, r11
    r12 = v13896;

    // 0x181552a20: xor r12, r10
    r12 = v14779;

    // 0x181552a27: mov rcx, r12
    rcx = v14790;

    // 0x181552a2e: mov r9, r12
    r9 = v14790;

    // 0x181552a41: mov rdx, rbx
    rdx = v14715;

    // 0x181552a60: mov r10, rcx
    r10 = v14873;

    // 0x181552a6d: mov r12, r11
    r12 = v13896;

    // 0x181552a70: xor r12, r9
    r12 = v14877;

    // 0x181552a77: mov rcx, r12
    rcx = v14888;

    // 0x181552a7e: mov rbx, r12
    rbx = v14888;

    // 0x181552aa3: sub r15, r13
    r15 = v14748;

    // 0x181552aba: sub r15, rax
    r15 = v14966;

    // 0x181552ad1: add rsi, rdi
    rsi = v15014;

    // 0x181552ad4: add rsi, r13
    rsi = v15022;

    // 0x181552ad7: add rsi, rax
    rsi = v15030;

    // 0x181552ae7: mov rax, qword ptr [rbp - 0x58]
    rax = v11094;

    // 0x181552af8: add rdi, rcx
    rdi = v15048;

    // 0x181552b40: mov rsi, r9
    rsi = v15186;

    // 0x181552b47: or rcx, rsi
    rcx = v15196;

    // 0x181552b4d: mov r13, r11
    r13 = v13896;

    // 0x181552b98: or rcx, rsi
    rcx = v15314;

    // 0x181552b9b: mov r8, qword ptr [rbp - 0x118]
    r8 = v11175;

    // 0x181552bba: mov r11, r8
    r11 = v15337;

    // 0x181552bdb: mov r15, r9
    r15 = v15420;

    // 0x181552be2: or rsi, r15
    rsi = v15430;

    // 0x181552be5: mov r15, qword ptr [rbp - 0x168]
    r15 = v11219;

    // 0x181552bf2: mov r12, r15
    r12 = v15446;

    // 0x181552c22: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14020;

    // 0x181552c37: or rsi, r9
    rsi = v15543;

    // 0x181552c3a: sub rsi, rcx
    rsi = v15557;

    // 0x181552c42: add rsi, rcx
    rsi = v15330;

    // 0x181552c4f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9435;

    // 0x181552c53: imul rcx, rdi
    rcx = t11;

    // 0x181552c57: sub rdi, rsi
    rdi = v15586;

    // 0x181552c5a: mov r8, rdi
    r8 = v15592;

    // 0x181552c5d: mov r10, r14
    r10 = v14252;

    // 0x181552c60: imul r8, r14
    r8 = v15600;

    // 0x181552c64: sub rcx, rsi
    rcx = v15588;

    // 0x181552c67: sub rcx, r8
    rcx = t12;

    // 0x181552c6a: mov r14, qword ptr [rbp - 0x48]
    r14 = v14358;

    // 0x181552c7b: mov r9, rax
    r9 = v15630;

    // 0x181552c7e: or r9, r13
    r9 = v15632;

    // 0x181552c84: lea r15, [rax + r9]
    r15 = v15643;

    // 0x181552c8f: lea r9, [rax + r13]
    r9 = v15632;

    // 0x181552cb5: sub r15, rsi
    r15 = v15705;

    // 0x181552cb8: add r15, r12
    r15 = v15696;

    // 0x181552cbb: sub r15, r8
    r15 = t13;

    // 0x181552cbe: sub r15, rcx
    r15 = v15728;

    // 0x181552cc9: mov rax, r9
    rax = v15748;

    // 0x181552ccc: or rax, r13
    rax = v15632;

    // 0x181552ccf: add r13, r9
    r13 = v15632;

    // 0x181552cd5: add rax, r9
    rax = v15767;

    // 0x181552cf6: sub rax, rsi
    rax = v15831;

    // 0x181552cf9: add rax, r12
    rax = v15824;

    // 0x181552cfc: sub rax, r8
    rax = t13;

    // 0x181552cff: sub rax, rcx
    rax = v15854;

    // 0x181552d02: add rcx, r8
    rcx = v15604;

    // 0x181552d05: sub rdi, rcx
    rdi = t14;

    // 0x181552d08: add rcx, rsi
    rcx = v15870;

    // 0x181552d0b: sub rax, r15
    rax = v15862;

    // 0x181552d0e: sub rdi, r15
    rdi = v15878;

    // 0x181552d11: add rcx, r15
    rcx = v15886;

    // 0x181552d19: sub rdi, rax
    rdi = v15902;

    // 0x181552d1c: add rcx, rax
    rcx = v15910;

    // 0x181552d1f: mov rax, qword ptr [rbp - 0x30]
    rax = v15065;

    // 0x181552d23: or rax, qword ptr [rbp - 0x38]
    rax = v14919;

    // 0x181552d2b: mov r8, rax
    r8 = v15940;

    // 0x181552d32: add rcx, rdi
    rcx = v15930;

    // 0x181552d35: mov rsi, qword ptr [rbp - 0x98]
    rsi = v14336;

    // 0x181552d43: mov rdi, qword ptr [rbp - 0x178]
    rdi = v9492;

    // 0x181552d4a: sub rdx, rdi
    rdx = t15;

    // 0x181552d65: or rax, qword ptr [rbp - 0x18]
    rax = v14730;

    // 0x181552d77: imul rdx, rdi
    rdx = t16;

    // 0x181552d7b: sub rdx, rax
    rdx = v16033;

    // 0x181552d82: add rdx, rax
    rdx = v16027;

    // 0x181552d85: add rdx, rdi
    rdx = v15981;

    // 0x181552d88: mov rax, qword ptr [rbp - 0xf8]
    rax = v12671;

    // 0x181552d8f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12721;

    // 0x181552da7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v12814;

    // 0x181552db7: or r8, rdi
    r8 = v16081;

    // 0x181552dc0: mov rax, qword ptr [rbp - 0xf0]
    rax = v12839;

    // 0x181552ddb: or r8, rax
    r8 = v16147;

    // 0x181552dde: mov rdi, qword ptr [rbp - 0x100]
    rdi = v12887;

    // 0x181552de9: mov rax, qword ptr [rbp - 0x110]
    rax = v12778;

    // 0x181552df0: or rax, rdi
    rax = v16177;

    // 0x181552e00: mov rax, qword ptr [rbp - 0x108]
    rax = v12923;

    // 0x181552e0b: or r15, rax
    r15 = v16188;

    // 0x181552e0e: mov rax, qword ptr [rbp - 0x120]
    rax = v10621;

    // 0x181552e1c: mov rbx, r8
    rbx = v16161;

    // 0x181552e25: imul r15, qword ptr [rbp - 0x10]
    r15 = v16232;

    // 0x181552e2a: mov rsi, r10
    rsi = v15602;

    // 0x181552e2d: or rsi, r14
    rsi = v16244;

    // 0x181552e34: mov r12, rbx
    r12 = v16224;

    // 0x181552e3a: mov r10, qword ptr [rbp - 0x180]
    r10 = v9505;

    // 0x181552e41: add r10, r12
    r10 = t17;

    // 0x181552e44: mov rax, r10
    rax = v16276;

    // 0x181552e47: imul rax, rsi
    rax = v16284;

    // 0x181552e52: mov r13, qword ptr [rbp - 0x80]
    r13 = v10625;

    // 0x181552e5e: or r13, r9
    r13 = v16215;

    // 0x181552e6b: sub r13, rax
    r13 = t18;

    // 0x181552e6e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v13769;

    // 0x181552e79: add r11, qword ptr [rbp - 0xd8]
    r11 = v13741;

    // 0x181552e88: sub r10, rax
    r10 = t19;

    // 0x181552e8b: sub r10, r13
    r10 = v16386;

    // 0x181552e8e: sub r11, rax
    r11 = t20;

    // 0x181552e94: add r15, rax
    r15 = t21;

    // 0x181552e97: sub r11, r13
    r11 = v16402;

    // 0x181552e9a: add r15, r13
    r15 = v16418;

    // 0x181552e9d: mov r13, qword ptr [rbp - 0x28]
    r13 = v14717;

    // 0x181552ea5: sub r10, r11
    r10 = v16394;

    // 0x181552ea8: add r15, r11
    r15 = v16434;

    // 0x181552eb0: add r15, r10
    r15 = v16456;

    // 0x181552eb3: mov r9, qword ptr [rbp - 0x90]
    r9 = v14855;

    // 0x181552ec1: mov rax, qword ptr [rbp - 0x78]
    rax = v10329;

    // 0x181552ec5: mov r12, qword ptr [rbp - 0x188]
    r12 = v9518;

    // 0x181552ecc: sub rax, r12
    rax = t22;

    // 0x181552ed6: mov r10, qword ptr [rbp - 0x148]
    r10 = v8957;

    // 0x181552edd: mov r11, qword ptr [rbp - 0x68]
    r11 = v15082;

    // 0x181552ef3: setne cl
    rcx = t23;

    // 0x181552ef6: or cl, byte ptr [rbp - 1]
    rcx = t23;

    // 0x181552eff: or rsi, qword ptr [rbp - 0x30]
    rsi = v15065;

    // 0x181552f07: mov r15, qword ptr [rbp - 0x140]
    r15 = v9923;

    // 0x181552f17: mov rdx, qword ptr [rbp - 0x160]
    rdx = v13896;

    // 0x181552f1e: mov r9, rdx
    r9 = v16600;

    // 0x181552f24: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11175;

    // 0x181552f2b: mov r11, rdi
    r11 = v16611;

    // 0x181552f31: add rax, r12
    rax = v16487;

    // 0x181552f3b: sub r11, r9
    r11 = v16615;

    // 0x181552f43: add r11, r9
    r11 = v16604;

    // 0x181552f46: mov r14, qword ptr [rbp - 0x190]
    r14 = v9531;

    // 0x181552f4d: sub r14, r11
    r14 = v16661;

    // 0x181552f50: mov r9, r15
    r9 = v16581;

    // 0x181552f61: mov rax, qword ptr [rbp - 0x40]
    rax = v16246;

    // 0x181552f65: imul rax, r14
    rax = v16663;

    // 0x181552f69: sub rdx, r11
    rdx = v16690;

    // 0x181552f6c: sub rdx, rax
    rdx = t24;

    // 0x181552f72: mov r15, qword ptr [rbp - 0x50]
    r15 = v14688;

    // 0x181552f7a: sub rdi, r11
    rdi = v16719;

    // 0x181552f7d: sub rdi, rax
    rdi = t24;

    // 0x181552f80: sub rdi, rdx
    rdi = v16740;

    // 0x181552f83: add rdx, rax
    rdx = v16699;

    // 0x181552f86: sub r14, rdx
    r14 = t25;

    // 0x181552f89: add rdx, r11
    rdx = v16756;

    // 0x181552f90: mov rax, r14
    rax = v16764;

    // 0x181552f93: sub rax, rdi
    rax = v16784;

    // 0x181552f96: add rdx, rdi
    rdx = v16772;

    // 0x181552f99: mov rdi, qword ptr [rbp - 0x60]
    rdi = v15940;

    // 0x181552fa1: add rdx, rax
    rdx = v16794;

    // 0x181552fa4: mov r14, r10
    r14 = v16504;

    // 0x181552fae: mov rax, qword ptr [rbp - 0x198]
    rax = v9544;

    // 0x181552fb5: sub r12, rax
    r12 = t26;

    // 0x181552fbc: add r12, rax
    r12 = v16829;

    // 0x181552fbf: mov rcx, r12
    rcx = v16843;

    // 0x181552fd0: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v9570;

    // 0x181552fd7: sub r10, r9
    r10 = v16859;

    // 0x181552fdf: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v9557;

    // 0x181552fe6: sbb rdx, r11
    rdx = v16871;

    // 0x181552fe9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11094;

    // 0x181552fed: mov r12, qword ptr [rbp - 0x128]
    r12 = v9303;

    // 0x181552ffa: or rsi, r15
    rsi = v16726;

    // 0x181552ffd: mov r12, r15
    r12 = v16726;

    // 0x181553000: or rsi, rax
    rsi = v16892;

    // 0x181553003: or rsi, qword ptr [rbp - 0x38]
    rsi = v14919;

    // 0x18155300b: mov rax, rsi
    rax = v16915;

    // 0x18155300e: mov r13, qword ptr [rbp - 0x48]
    r13 = v14358;

    // 0x181553012: or rax, r13
    rax = v16935;

    // 0x181553019: mov r15, rdx
    r15 = v16944;

    // 0x18155301f: mov r10, rdx
    r10 = v16951;

    // 0x181553022: add r10, r15
    r10 = v16948;

    // 0x181553025: add rax, r9
    rax = v16857;

    // 0x181553039: mov r14, qword ptr [rbp - 0x78]
    r14 = v10329;

    // 0x181553040: imul r14, qword ptr [rbp - 0x10]
    r14 = v17005;

    // 0x181553048: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v9583;

    // 0x18155304f: add rcx, rbx
    rcx = v17017;

    // 0x181553052: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16246;

    // 0x18155305a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v16322;

    // 0x181553061: sub rsi, rdx
    rsi = v17043;

    // 0x181553068: add rbx, qword ptr [rbp - 0x120]
    rbx = v10621;

    // 0x18155306f: sub rbx, rdx
    rbx = v17063;

    // 0x181553072: sub rbx, rsi
    rbx = v17071;

    // 0x18155307a: sub rcx, rdx
    rcx = v17027;

    // 0x18155307d: sub rcx, rsi
    rcx = v17091;

    // 0x181553080: sub rcx, rbx
    rcx = v17099;

    // 0x18155308a: add r14, rdx
    r14 = v17037;

    // 0x18155308d: add r14, rsi
    r14 = v17059;

    // 0x181553090: add r14, rbx
    r14 = v17087;

    // 0x181553093: add r14, rcx
    r14 = v17115;

    // 0x1815530a0: mov rax, qword ptr [rbp - 0x1b8]
    rax = v9609;

    // 0x1815530a7: mov r9, rax
    r9 = v17163;

    // 0x1815530aa: sub r9, rbx
    r9 = v17165;

    // 0x1815530b2: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v9596;

    // 0x1815530b9: mov r11, rcx
    r11 = v17177;

    // 0x1815530bc: sbb r11, r15
    r11 = v17179;

    // 0x1815530c7: mov rdi, r9
    rdi = v17193;

    // 0x1815530ca: add rdi, rbx
    rdi = v17161;

    // 0x1815530cd: mov r8, r11
    r8 = v17189;

    // 0x1815530ee: mov rsi, rax
    rsi = v17225;

    // 0x1815530f1: add rdx, r12
    rdx = v17219;

    // 0x1815530f8: add rcx, rdx
    rcx = v17232;

    // 0x1815530fb: sub rsi, rbx
    rsi = v17230;

    // 0x1815530fe: sbb rcx, r15
    rcx = v17244;

    // 0x181553101: mov r12, qword ptr [rbp - 0x148]
    r12 = v8957;

    // 0x181553110: sub rsi, r9
    rsi = v17252;

    // 0x181553113: sbb rcx, r11
    rcx = v17260;

    // 0x18155311e: mov r9, qword ptr [rbp - 0x58]
    r9 = v16915;

    // 0x181553122: mov rax, r9
    rax = v17308;

    // 0x18155312c: add rdx, rcx
    rdx = v17317;

    // 0x18155312f: add rax, rdi
    rax = v17199;

    // 0x181553156: mov r10, qword ptr [rbp - 0x48]
    r10 = v14358;

    // 0x18155315e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14948;

    // 0x181553165: sub rdx, rax
    rdx = v17383;

    // 0x181553175: mov rdi, qword ptr [rbp - 0x38]
    rdi = v14919;

    // 0x18155317d: add rcx, rax
    rcx = v17379;

    // 0x18155318a: sub rax, rcx
    rax = v17417;

    // 0x18155318d: add rcx, qword ptr [rbp - 0x150]
    rcx = v9244;

    // 0x1815531a1: mov r9, qword ptr [rbp - 0x30]
    r9 = v15065;

    // 0x1815531a9: add rdx, rax
    rdx = v17437;

    // 0x1815531b4: mov rax, qword ptr [rbp - 0x138]
    rax = v10604;

    // 0x1815531c5: imul r8, rax
    r8 = v17472;

    // 0x1815531e2: imul rsi, rax
    rsi = v17490;

    // 0x1815531f7: sub rsi, rax
    rsi = v17498;

    // 0x18155320c: sub rsi, rcx
    rsi = v17516;

    // 0x181553220: sub rsi, rdx
    rsi = v17538;

    // 0x181553223: mov rdi, rsi
    rdi = v17560;

    // 0x181553237: add rax, r8
    rax = v17478;

    // 0x18155323a: add rax, rcx
    rax = v17584;

    // 0x18155323d: add rax, rdx
    rax = v17592;

    // 0x181553240: add rax, rsi
    rax = v17600;

    // 0x18155325b: pop rbp
    rbp = v9217;

    // 0x18046e74f: mov rbp, rsp
    rbp = v17647;

    // 0x18046e759: mov rax, qword ptr [r12]
    rax = v16506;

    // 0x18046e764: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x18046e76c: mov r14, qword ptr [r12 + 0x198]
    r14 = v17451;

    // 0x18046e7b8: mov rdx, rax
    rdx = v17746;

    // 0x18046e7cf: imul rsi, rdi
    rsi = v17766;

    // 0x18046e7de: mov rsi, rdx
    rsi = v17807;

    // 0x18046e7f7: imul rdx, rsi
    rdx = v17831;

    // 0x18046e80b: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18046e844: mov rdx, qword ptr [r12 + 0x38]
    rdx = v15964;

    // 0x18046e850: mov rdx, qword ptr [r12 + 0x78]
    rdx = v16057;

    // 0x18046e85c: mov rdx, qword ptr [r12 + 0x80]
    rdx = v16468;

    // 0x18046e86b: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x18046e87a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v16808;

    // 0x18046e889: mov rdx, qword ptr [r12 + 0x170]
    rdx = v17151;

    // 0x18046e895: mov rdx, qword ptr [r12 + 0x188]
    rdx = v17337;

    // 0x18046e8a4: mov rdx, qword ptr [r12 + 0x180]
    rdx = v17329;

    // 0x18046e8b3: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x18046e8c5: mov rdx, qword ptr [rdx + rcx]
    rdx = v9505;

    // 0x18046e8d3: mov r8, rdx
    r8 = v18046;

    // 0x18046e8d6: xor r8, rdi
    r8 = t27;

    // 0x18046e8d9: imul r8, rdi
    r8 = t28;

    // 0x18046e8dd: mov rcx, r8
    rcx = v18059;

    // 0x18046e8e0: shr rcx, 0x3c
    rcx = t29;

    // 0x18046e8e4: mov rsi, r8
    rsi = v18059;

    // 0x18046e8e7: shr rsi, 0x20
    rsi = t30;

    // 0x18046e8eb: shr rsi, cl
    rsi = t31;

    // 0x18046e8f8: mov r10, rdx
    r10 = v18046;

    // 0x18046e8fb: xor r10, r9
    r10 = t32;

    // 0x18046e8fe: imul r10, r9
    r10 = t33;

    // 0x18046e902: mov rcx, r10
    rcx = v18099;

    // 0x18046e905: shr rcx, 0x3c
    rcx = t34;

    // 0x18046e909: mov r11, r10
    r11 = v18099;

    // 0x18046e90c: shr r11, 0x20
    r11 = t35;

    // 0x18046e910: shr r11, cl
    r11 = t36;

    // 0x18046e913: xor rsi, r8
    rsi = t37;

    // 0x18046e916: imul rsi, rdi
    rsi = t38;

    // 0x18046e91a: xor r11, r10
    r11 = t39;

    // 0x18046e91d: imul r11, r9
    r11 = t40;

    // 0x18046e921: xor r11, rsi
    r11 = t41;

    // 0x18046e92e: xor rdi, r11
    rdi = t42;

    // 0x18046e93b: mov r9, rdx
    r9 = v18046;

    // 0x18046e93e: xor r9, r8
    r9 = t43;

    // 0x18046e941: imul r9, r8
    r9 = t44;

    // 0x18046e945: mov rcx, r9
    rcx = v18177;

    // 0x18046e948: shr rcx, 0x3c
    rcx = t45;

    // 0x18046e94c: mov r10, r9
    r10 = v18177;

    // 0x18046e94f: shr r10, 0x20
    r10 = t46;

    // 0x18046e953: shr r10, cl
    r10 = t47;

    // 0x18046e956: xor r10, r9
    r10 = t48;

    // 0x18046e959: imul r10, r8
    r10 = t49;

    // 0x18046e95d: xor r10, rsi
    r10 = t50;

    // 0x18046e96a: xor r8, r10
    r8 = t51;

    // 0x18046e977: mov r10, rdx
    r10 = v18046;

    // 0x18046e97a: xor r10, r9
    r10 = t52;

    // 0x18046e97d: imul r10, r9
    r10 = t53;

    // 0x18046e981: mov rcx, r10
    rcx = v18244;

    // 0x18046e984: shr rcx, 0x3c
    rcx = t54;

    // 0x18046e988: mov r11, r10
    r11 = v18244;

    // 0x18046e98b: shr r11, 0x20
    r11 = t55;

    // 0x18046e98f: shr r11, cl
    r11 = t56;

    // 0x18046e992: or r8, rdi
    r8 = t57;

    // 0x18046e995: xor r11, r10
    r11 = t58;

    // 0x18046e998: imul r11, r9
    r11 = t59;

    // 0x18046e99c: xor r11, rsi
    r11 = t60;

    // 0x18046e9a9: xor r9, r11
    r9 = t61;

    // 0x18046e9d4: add rbx, rsi
    rbx = t62;

    // 0x18046ea02: mov r12, r15
    r12 = v17682;

    // 0x18046ea08: or r9, r8
    r9 = t63;

    // 0x18046ea0f: mov r9, rdx
    r9 = v18046;

    // 0x18046ea12: shr r9, 0x3e
    r9 = t64;

    // 0x18046ea16: mov r10, rdx
    r10 = v18046;

    // 0x18046ea19: shr r10, 0x1f
    r10 = t65;

    // 0x18046ea1d: mov r11d, edx
    r11 = t66;

    // 0x18046ea20: neg r11d
    r11 = t67;

    // 0x18046ea2c: and r11d, r15d
    r11 = t68;

    // 0x18046ea2f: setne r8b
    r8 = t69;

    // 0x18046ea33: add r10d, r8d
    r10 = t70;

    // 0x18046ea36: mov r13d, r10d
    r13 = t70;

    // 0x18046ea39: neg r13d
    r13 = t71;

    // 0x18046ea3c: and r13d, r15d
    r13 = t72;

    // 0x18046ea44: sub ebx, edx
    rbx = t73;

    // 0x18046ea46: and ebx, r15d
    rbx = t74;

    // 0x18046ea4c: sbb r10d, 0
    r10 = t75;

    // 0x18046ea50: neg r10d
    r10 = t76;

    // 0x18046ea53: and r10d, r15d
    r10 = t77;

    // 0x18046ea59: setne bl
    rbx = t78;

    // 0x18046ea5c: sete r11b
    r11 = t79;

    // 0x18046ea60: and r8b, r11b
    r8 = t80;

    // 0x18046ea63: or r8b, bl
    r8 = t81;

    // 0x18046ea66: add r8b, r9b
    r8 = t82;

    // 0x18046ea6c: sbb r8b, 0
    r8 = t83;

    // 0x18046ea70: neg r8b
    r8 = t84;

    // 0x18046ea73: and r8b, 2
    r8 = t85;

    // 0x18046ea77: shr r8b, 1
    r8 = t86;

    // 0x18046ea7a: shr rdx, 0x3f
    rdx = t87;

    // 0x18046ea7e: mov ebx, edx
    rbx = t88;

    // 0x18046ea80: and bl, r8b
    rbx = t89;

    // 0x18046ea83: xor bl, r8b
    rbx = t90;

    // 0x18046ea9a: xor bl, 1
    rbx = t91;

    // 0x18046ea9d: and bl, byte ptr [rbp - 0x10]
    rbx = t92;

    // 0x18046eaa0: and dl, bl
    rdx = t93;

    // 0x18046eaa2: xor dl, bl
    rdx = t94;

    // 0x18046eaa4: movzx edx, dl
    rdx = t95;

    // 0x18046eaae: imul rsi, rdx
    rsi = t96;

    // 0x18046eab5: sub rcx, rsi
    rcx = t97;

    // 0x18046eab8: add rsi, r8
    rsi = t98;

    // 0x18046eabb: add rsi, r12
    rsi = t99;

    // 0x18046eacb: mov r8, rax
    r8 = v17746;

    // 0x18046eade: mov r9, qword ptr [rbp - 0x38]
    r9 = v17742;

    // 0x18046eae2: imul rcx, r9
    rcx = v18718;

    // 0x18046eafa: mov r11, r10
    r11 = v18794;

    // 0x18046eb15: mov rcx, qword ptr [rcx + rsi]
    rcx = v9505;

    // 0x18046eb33: mov r15, r11
    r15 = v18796;

    // 0x18046eb47: add rdx, rdi
    rdx = v18879;

    // 0x18046eb64: mov rsi, r14
    rsi = v17684;

    // 0x18046eb6a: mov rdx, rax
    rdx = v17746;

    // 0x18046eb84: add rbx, rdi
    rbx = v18941;

    // 0x18046eb94: mov rdx, rax
    rdx = v17746;

    // 0x18046ebae: add r14, rdi
    r14 = v18990;

    // 0x18046ebbe: mov rdx, rax
    rdx = v17746;

    // 0x18046ebd8: mov rdx, r12
    rdx = v18396;

    // 0x18046ebe2: add r11, rdi
    r11 = v19039;

    // 0x18046ec0a: imul r12, r9
    r12 = v19109;

    // 0x18046ec2e: imul rcx, r10
    rcx = v19148;

    // 0x18046ec65: mov r11, rsi
    r11 = v19211;

    // 0x18046ec68: xor r11, r9
    r11 = v19213;

    // 0x18046ec6f: mov rcx, r11
    rcx = v19224;

    // 0x18046ec76: mov r10, r11
    r10 = v19224;

    // 0x18046ec84: add r12, rdi
    r12 = v19203;

    // 0x18046ec98: mov r11, rsi
    r11 = v19211;

    // 0x18046ec9b: xor r11, r9
    r11 = v19276;

    // 0x18046eca2: mov rcx, r11
    rcx = v19287;

    // 0x18046eca9: mov rax, r11
    rax = v19287;

    // 0x18046ecbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v17873;

    // 0x18046ecc1: mov r13, rdx
    r13 = v19318;

    // 0x18046ecc4: xor r13, r15
    r13 = t100;

    // 0x18046ecc7: imul r13, r15
    r13 = t101;

    // 0x18046eccb: mov rcx, r13
    rcx = v19329;

    // 0x18046ecce: shr rcx, 0x3c
    rcx = t102;

    // 0x18046ecd2: mov rdi, r13
    rdi = v19329;

    // 0x18046ecd5: shr rdi, 0x20
    rdi = t103;

    // 0x18046ecd9: shr rdi, cl
    rdi = t104;

    // 0x18046ece3: xor rdi, r13
    rdi = t105;

    // 0x18046ece6: imul rdi, r15
    rdi = t106;

    // 0x18046ecf4: mov r15, rdx
    r15 = v19318;

    // 0x18046ecf7: xor r15, r9
    r15 = t107;

    // 0x18046ecfa: imul r15, r9
    r15 = t108;

    // 0x18046ecfe: mov rcx, r15
    rcx = v19391;

    // 0x18046ed01: shr rcx, 0x3c
    rcx = t109;

    // 0x18046ed05: mov r11, r15
    r11 = v19391;

    // 0x18046ed08: shr r11, 0x20
    r11 = t110;

    // 0x18046ed0c: shr r11, cl
    r11 = t111;

    // 0x18046ed0f: xor r11, r15
    r11 = t112;

    // 0x18046ed12: imul r11, r9
    r11 = t113;

    // 0x18046ed16: xor r11, rdi
    r11 = t114;

    // 0x18046ed23: mov r13, rdx
    r13 = v19318;

    // 0x18046ed26: xor r13, r15
    r13 = t115;

    // 0x18046ed29: imul r13, r15
    r13 = t116;

    // 0x18046ed2d: mov rcx, r13
    rcx = v19449;

    // 0x18046ed30: shr rcx, 0x3c
    rcx = t117;

    // 0x18046ed34: mov r9, r13
    r9 = v19449;

    // 0x18046ed37: shr r9, 0x20
    r9 = t118;

    // 0x18046ed3b: shr r9, cl
    r9 = t119;

    // 0x18046ed48: xor r8, r11
    r8 = t120;

    // 0x18046ed4f: xor r9, r13
    r9 = t121;

    // 0x18046ed52: imul r9, r15
    r9 = t122;

    // 0x18046ed56: xor r9, rdi
    r9 = t123;

    // 0x18046ed63: mov r15, rdx
    r15 = v19318;

    // 0x18046ed66: xor r15, r11
    r15 = t124;

    // 0x18046ed69: imul r15, r11
    r15 = t125;

    // 0x18046ed6d: mov rcx, r15
    rcx = v19527;

    // 0x18046ed70: shr rcx, 0x3c
    rcx = t126;

    // 0x18046ed74: mov r13, r15
    r13 = v19527;

    // 0x18046ed77: shr r13, 0x20
    r13 = t127;

    // 0x18046ed7b: shr r13, cl
    r13 = t128;

    // 0x18046ed88: xor rcx, r9
    rcx = t129;

    // 0x18046ed8b: mov r9, rcx
    r9 = v19558;

    // 0x18046ed95: xor r13, r15
    r13 = t130;

    // 0x18046ed98: imul r13, r11
    r13 = t131;

    // 0x18046ed9c: xor r13, rdi
    r13 = t132;

    // 0x18046eda9: xor rcx, r13
    rcx = t133;

    // 0x18046edac: mov rdi, rcx
    rdi = v19598;

    // 0x18046edc8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17807;

    // 0x18046edcc: imul rdx, rcx
    rdx = v19622;

    // 0x18046edde: imul rdx, rcx
    rdx = v19647;

    // 0x18046ee00: mov r11, rcx
    r11 = v19692;

    // 0x18046ee03: mov rcx, r9
    rcx = v19565;

    // 0x18046ee06: or rcx, r8
    rcx = t134;

    // 0x18046ee09: or rcx, rdi
    rcx = t135;

    // 0x18046ee1a: mov r9, rsi
    r9 = v19211;

    // 0x18046ee1d: xor r9, rdi
    r9 = v19722;

    // 0x18046ee24: mov rcx, r9
    rcx = v19733;

    // 0x18046ee2b: mov r15, r9
    r15 = v19733;

    // 0x18046ee73: mov rdi, rsi
    rdi = v19211;

    // 0x18046ee76: xor rdi, rax
    rdi = v19817;

    // 0x18046ee7d: mov rcx, rdi
    rcx = v19828;

    // 0x18046ee84: mov r9, rdi
    r9 = v19828;

    // 0x18046eebc: xor rsi, rax
    rsi = v19901;

    // 0x18046eec3: mov rcx, rsi
    rcx = v19910;

    // 0x18046eeca: mov rdi, rsi
    rdi = v19910;

    // 0x18046ef07: mov r15, qword ptr [rbp - 0x60]
    r15 = v18003;

    // 0x18046ef0b: mov r9, r15
    r9 = v19994;

    // 0x18046ef0e: xor r9, rdi
    r9 = v19992;

    // 0x18046ef15: mov rcx, r9
    rcx = v20005;

    // 0x18046ef1c: mov rdx, r9
    rdx = v20005;

    // 0x18046ef30: mov rax, r15
    rax = v19994;

    // 0x18046ef33: xor rax, r10
    rax = v20034;

    // 0x18046ef3a: mov rcx, rax
    rcx = v20045;

    // 0x18046ef41: mov r13, rax
    r13 = v20045;

    // 0x18046ef73: mov rdi, r15
    rdi = v19994;

    // 0x18046ef76: xor rdi, rax
    rdi = v20112;

    // 0x18046ef7d: mov rcx, rdi
    rcx = v20123;

    // 0x18046ef84: mov r10, rdi
    r10 = v20123;

    // 0x18046efa8: or sil, byte ptr [rbp - 1]
    rsi = t136;

    // 0x18046efac: movzx ecx, sil
    rcx = t137;

    // 0x18046efb0: and ecx, dword ptr [rbp - 0x38]
    rcx = t138;

    // 0x18046efb7: imul r11, rcx
    r11 = t139;

    // 0x18046efbf: mov r13, qword ptr [rbp - 0x78]
    r13 = v18908;

    // 0x18046efc6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18815;

    // 0x18046efcc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v19649;

    // 0x18046efd0: sub rsi, r11
    rsi = t140;

    // 0x18046efdd: add rdi, rsi
    rdi = t141;

    // 0x18046efe0: mov r11, rsi
    r11 = v20246;

    // 0x18046efea: imul rdi, rcx
    rdi = v20256;

    // 0x18046f006: sete sil
    rsi = t142;

    // 0x18046f014: mov r9, r15
    r9 = v19994;

    // 0x18046f017: xor r9, rax
    r9 = v20307;

    // 0x18046f01e: mov rcx, r9
    rcx = v20318;

    // 0x18046f025: mov r10, r9
    r10 = v20318;

    // 0x18046f039: mov r8, qword ptr [rbp - 0x28]
    r8 = v19060;

    // 0x18046f048: and sil, bl
    rsi = t142;

    // 0x18046f06e: mov r10, rcx
    r10 = v20404;

    // 0x18046f07b: mov r8, r15
    r8 = v19994;

    // 0x18046f07e: xor r8, rax
    r8 = v20408;

    // 0x18046f085: mov rcx, r8
    rcx = v20419;

    // 0x18046f08c: mov r9, r8
    r9 = v20419;

    // 0x18046f0ab: add r9, r11
    r9 = t143;

    // 0x18046f0ae: sub r9, rdi
    r9 = t144;

    // 0x18046f0bb: add rsi, r9
    rsi = t145;

    // 0x18046f0c2: lea rcx, [rdi + rsi]
    rcx = v20279;

    // 0x18046f0ca: mov rax, r11
    rax = v20264;

    // 0x18046f0cd: sub rax, rcx
    rax = t146;

    // 0x18046f0da: add r8, rax
    r8 = t147;

    // 0x18046f0e7: mov r15, rbx
    r15 = v20402;

    // 0x18046f0ea: mov r9, rbx
    r9 = v20402;

    // 0x18046f0ed: xor r9, rdx
    r9 = v20549;

    // 0x18046f0f4: mov rcx, r9
    rcx = v20562;

    // 0x18046f0fb: mov rax, r9
    rax = v20562;

    // 0x18046f102: shr rax, cl
    rax = v20577;

    // 0x18046f112: xor rbx, r9
    rbx = v20598;

    // 0x18046f119: mov rcx, rbx
    rcx = v20607;

    // 0x18046f120: mov r14, rbx
    r14 = v20607;

    // 0x18046f135: mov r12, qword ptr [rbp - 0xc0]
    r12 = v18796;

    // 0x18046f16e: mov r9, r15
    r9 = v20551;

    // 0x18046f171: xor r9, rdx
    r9 = v20705;

    // 0x18046f178: mov rcx, r9
    rcx = v20716;

    // 0x18046f17f: mov rbx, r9
    rbx = v20716;

    // 0x18046f1ae: mov rbx, r15
    rbx = v20551;

    // 0x18046f1b8: xor rbx, rdx
    rbx = v20775;

    // 0x18046f1bf: mov rcx, rbx
    rcx = v20797;

    // 0x18046f1c6: mov r14, rbx
    r14 = v20797;

    // 0x18046f1ff: xor r15, r14
    r15 = v20879;

    // 0x18046f206: mov rcx, r15
    rcx = v20888;

    // 0x18046f20d: mov r10, r15
    r10 = v20888;

    // 0x18046f221: add r10, r11
    r10 = t148;

    // 0x18046f224: sub r10, rdi
    r10 = t149;

    // 0x18046f227: sub r10, rsi
    r10 = v20943;

    // 0x18046f22a: sub r10, r8
    r10 = v20951;

    // 0x18046f237: add rax, r10
    rax = t150;

    // 0x18046f23a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19632;

    // 0x18046f245: add rcx, qword ptr [rbp - 0x50]
    rcx = t151;

    // 0x18046f249: add rcx, qword ptr [rbp - 0x40]
    rcx = t152;

    // 0x18046f24d: add rcx, r8
    rcx = v20995;

    // 0x18046f25a: add rsi, rcx
    rsi = t153;

    // 0x18046f266: mov r11, rcx
    r11 = v21023;

    // 0x18046f26d: add rsi, rax
    rsi = v21013;

    // 0x18046f270: mov r10, rsi
    r10 = v21047;

    // 0x18046f287: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v19598;

    // 0x18046f28e: or rdi, qword ptr [rbp - 0x48]
    rdi = t154;

    // 0x18046f292: mov r9, qword ptr [rbp - 0x78]
    r9 = v18908;

    // 0x18046f2a5: mov r8, qword ptr [rbp - 0x10]
    r8 = v18815;

    // 0x18046f2ae: or rdi, qword ptr [rbp - 0xd0]
    rdi = t155;

    // 0x18046f2b5: setne cl
    rcx = t156;

    // 0x18046f2b8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v19968;

    // 0x18046f2bf: or rsi, qword ptr [rbp - 0xb0]
    rsi = v19877;

    // 0x18046f2c8: or rsi, qword ptr [rbp - 0xb8]
    rsi = v19793;

    // 0x18046f2d4: mov rcx, r8
    rcx = v21144;

    // 0x18046f2d9: mov r14, qword ptr [rbp - 0x70]
    r14 = v20450;

    // 0x18046f2e4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v17712;

    // 0x18046f2eb: or rdi, rcx
    rdi = v21210;

    // 0x18046f2ee: or rdi, rdx
    rdi = v21230;

    // 0x18046f2f1: or rdi, r13
    rdi = v21237;

    // 0x18046f2fe: imul rcx, rdi
    rcx = v21251;

    // 0x18046f30c: mov rax, rdi
    rax = v21244;

    // 0x18046f30f: mul rdx
    rax = v21257;

    // 0x18046f312: add rdx, rcx
    rdx = v21253;

    // 0x18046f32f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v17899;

    // 0x18046f33a: mov r8, qword ptr [rbp - 0x108]
    r8 = v17886;

    // 0x18046f348: mov rcx, rdx
    rcx = v21307;

    // 0x18046f34b: add rcx, r8
    rcx = v21302;

    // 0x18046f34e: add rcx, rsi
    rcx = v21296;

    // 0x18046f351: mov rbx, qword ptr [rbp - 0x80]
    rbx = v17268;

    // 0x18046f366: imul rsi, rdi
    rsi = v21353;

    // 0x18046f374: mov rax, rdi
    rax = v21244;

    // 0x18046f377: mul rdx
    rax = v21359;

    // 0x18046f37a: add rdx, rsi
    rdx = v21355;

    // 0x18046f39b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v17925;

    // 0x18046f3a6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v17912;

    // 0x18046f3b4: add rdx, rcx
    rdx = v21415;

    // 0x18046f3b7: add rdx, rsi
    rdx = v21409;

    // 0x18046f3c2: mov r8, qword ptr [rbp - 0xe0]
    r8 = v18396;

    // 0x18046f3c9: mov rax, r8
    rax = v21462;

    // 0x18046f3cc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v18828;

    // 0x18046f3d3: sub rax, rdx
    rax = t157;

    // 0x18046f3d6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v18644;

    // 0x18046f3dd: add rcx, rax
    rcx = t158;

    // 0x18046f3e0: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t159;

    // 0x18046f3e8: mov rsi, rcx
    rsi = v21486;

    // 0x18046f3f8: add rcx, rax
    rcx = t160;

    // 0x18046f3fb: add rdx, rsi
    rdx = t161;

    // 0x18046f3fe: sub rcx, rsi
    rcx = t162;

    // 0x18046f40b: add rax, rcx
    rax = t163;

    // 0x18046f40e: mov r10, qword ptr [rbp - 0x30]
    r10 = v17807;

    // 0x18046f412: imul rax, r10
    rax = v21527;

    // 0x18046f416: mov rsi, qword ptr [rbp - 0x130]
    rsi = v17938;

    // 0x18046f41d: sub rsi, rdx
    rsi = t164;

    // 0x18046f420: mov rcx, rdx
    rcx = v21509;

    // 0x18046f423: mov rdx, qword ptr [rbp - 0x68]
    rdx = v17873;

    // 0x18046f427: mov r13, qword ptr [rbp - 0xa0]
    r13 = v20551;

    // 0x18046f42e: sub rdx, r13
    rdx = v21553;

    // 0x18046f431: imul rdx, r10
    rdx = v21557;

    // 0x18046f435: add rdx, r13
    rdx = v21565;

    // 0x18046f438: sub r13, rcx
    r13 = t165;

    // 0x18046f43b: add rcx, rax
    rcx = t166;

    // 0x18046f43e: sub rsi, rax
    rsi = t167;

    // 0x18046f441: sub r13, rax
    r13 = t168;

    // 0x18046f444: mov rax, rsi
    rax = v21593;

    // 0x18046f447: mov r12, qword ptr [rbp - 0x18]
    r12 = v20198;

    // 0x18046f44b: imul rax, r12
    rax = t169;

    // 0x18046f44f: add rcx, rax
    rcx = t170;

    // 0x18046f452: sub r13, rax
    r13 = t171;

    // 0x18046f455: sub rsi, rax
    rsi = t172;

    // 0x18046f458: mov rax, r13
    rax = v21625;

    // 0x18046f45b: mov r15, qword ptr [rbp - 0x20]
    r15 = v20266;

    // 0x18046f45f: imul rax, r15
    rax = v21641;

    // 0x18046f463: add rcx, rax
    rcx = t173;

    // 0x18046f466: sub rsi, rax
    rsi = t174;

    // 0x18046f469: sub r13, rax
    r13 = t175;

    // 0x18046f46c: mov rax, rsi
    rax = v21657;

    // 0x18046f473: add rcx, rax
    rcx = v21649;

    // 0x18046f476: sub r13, rax
    r13 = v21665;

    // 0x18046f479: mov rax, r11
    rax = v21034;

    // 0x18046f47c: or rax, qword ptr [rbp - 0x28]
    rax = v20662;

    // 0x18046f484: add r13, rcx
    r13 = v21679;

    // 0x18046f495: mov rdi, qword ptr [rbp - 0x150]
    rdi = v17951;

    // 0x18046f49c: imul rcx, rdi
    rcx = t176;

    // 0x18046f4a0: mov r11, qword ptr [rbp - 0x138]
    r11 = v18329;

    // 0x18046f4a7: add rcx, r11
    rcx = t177;

    // 0x18046f4aa: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17977;

    // 0x18046f4b1: add rsi, r11
    rsi = t178;

    // 0x18046f4b4: add r11, rdi
    r11 = t179;

    // 0x18046f4b7: imul rsi, r10
    rsi = v21747;

    // 0x18046f4bb: sub rcx, rsi
    rcx = t180;

    // 0x18046f4be: mov r10, qword ptr [rbp - 0x140]
    r10 = v18348;

    // 0x18046f4c5: sub r10, rsi
    r10 = t181;

    // 0x18046f4c8: sub r11, rsi
    r11 = t182;

    // 0x18046f4cb: add rsi, qword ptr [rbp - 0x148]
    rsi = t183;

    // 0x18046f4df: sub r8, rsi
    r8 = t184;

    // 0x18046f4e2: add r8, rdi
    r8 = t185;

    // 0x18046f4e5: mov r13, r12
    r13 = v21611;

    // 0x18046f4e8: imul rcx, r12
    rcx = t186;

    // 0x18046f4ec: mov rdi, r10
    rdi = v21777;

    // 0x18046f4ef: sub rdi, rcx
    rdi = t187;

    // 0x18046f4f2: imul rdi, r15
    rdi = v21834;

    // 0x18046f4f6: sub r11, rcx
    r11 = t188;

    // 0x18046f4f9: sub r11, rdi
    r11 = t189;

    // 0x18046f500: mov r12, r14
    r12 = v21208;

    // 0x18046f503: sub r8, rcx
    r8 = t190;

    // 0x18046f506: sub r8, rdi
    r8 = t191;

    // 0x18046f509: mov r10, rdi
    r10 = v21842;

    // 0x18046f50c: sub r8, r11
    r8 = v21876;

    // 0x18046f519: add rdi, r8
    rdi = t192;

    // 0x18046f51c: add rsi, rcx
    rsi = t193;

    // 0x18046f51f: add rsi, r10
    rsi = t194;

    // 0x18046f522: add rsi, r11
    rsi = v21912;

    // 0x18046f52f: add rcx, rsi
    rcx = t195;

    // 0x18046f536: add rcx, rdi
    rcx = v21930;

    // 0x18046f53d: mov r14, qword ptr [rbp - 0x158]
    r14 = v17964;

    // 0x18046f544: sub r14, rdx
    r14 = t196;

    // 0x18046f547: mov rsi, r13
    rsi = v21826;

    // 0x18046f54a: imul rsi, r14
    rsi = t197;

    // 0x18046f55b: sub rcx, rdx
    rcx = t198;

    // 0x18046f55e: sub rcx, rsi
    rcx = t199;

    // 0x18046f56b: add rdi, rcx
    rdi = t200;

    // 0x18046f57e: imul rdi, r15
    rdi = v22004;

    // 0x18046f582: lea r10, [rsi + rdi]
    r10 = t201;

    // 0x18046f586: sub r14, r10
    r14 = t202;

    // 0x18046f589: add r10, rdx
    r10 = t203;

    // 0x18046f592: mov r13, qword ptr [rbp - 0x68]
    r13 = v17873;

    // 0x18046f596: mov r11, r13
    r11 = v22060;

    // 0x18046f599: shr r11, cl
    r11 = t204;

    // 0x18046f59c: sub r11, rdx
    r11 = t205;

    // 0x18046f59f: sub r11, rsi
    r11 = t206;

    // 0x18046f5a2: sub r11, rdi
    r11 = t207;

    // 0x18046f5a5: mov rcx, r14
    rcx = v22029;

    // 0x18046f5ac: add r10, rcx
    r10 = v22037;

    // 0x18046f5af: sub r11, rcx
    r11 = v22087;

    // 0x18046f5b6: add r11, r10
    r11 = v22101;

    // 0x18046f5b9: mov r14, rbx
    r14 = v21329;

    // 0x18046f5c3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17977;

    // 0x18046f5ca: mov rcx, qword ptr [rbp - 0x160]
    rcx = v17990;

    // 0x18046f5d1: sub rcx, rsi
    rcx = t208;

    // 0x18046f5d4: mov r10, qword ptr [rbp - 0x30]
    r10 = v17807;

    // 0x18046f5d8: mov rdx, r10
    rdx = v22154;

    // 0x18046f5de: or rdx, r12
    rdx = v22158;

    // 0x18046f5e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v20198;

    // 0x18046f5e5: or rdx, rbx
    rdx = t209;

    // 0x18046f5e8: imul rdx, rcx
    rdx = t210;

    // 0x18046f5f9: mov rdi, r13
    rdi = v22060;

    // 0x18046f5fc: and rdi, rcx
    rdi = t211;

    // 0x18046f5ff: sub rdi, rsi
    rdi = t212;

    // 0x18046f602: add rsi, rdx
    rsi = t213;

    // 0x18046f605: sub rdi, rdx
    rdi = t214;

    // 0x18046f60c: add rdi, rsi
    rdi = v22212;

    // 0x18046f624: mov r11, qword ptr [rbp - 0x60]
    r11 = v18003;

    // 0x18046f62c: mov r8, r10
    r8 = v22154;

    // 0x18046f63d: mov rdx, r8
    rdx = v22263;

    // 0x18046f644: add rdx, rdi
    rdx = v22257;

    // 0x18046f665: add rdi, r8
    rdi = v22283;

    // 0x18046f66c: sub r8, rdi
    r8 = v22283;

    // 0x18046f66f: add rsi, r8
    rsi = v22315;

    // 0x18046f672: add r11, r8
    r11 = v22315;

    // 0x18046f675: mov r8, qword ptr [rbp - 0xd8]
    r8 = v20292;

    // 0x18046f67c: add r8, rsi
    r8 = v22323;

    // 0x18046f67f: add rsi, rcx
    rsi = v22187;

    // 0x18046f686: mov rcx, r11
    rcx = v22331;

    // 0x18046f689: sub rcx, r8
    rcx = v22361;

    // 0x18046f690: sub rsi, r8
    rsi = v22349;

    // 0x18046f693: sub rsi, rcx
    rsi = v22375;

    // 0x18046f69a: add rdi, rdx
    rdi = v22275;

    // 0x18046f69d: add rdi, r8
    rdi = v22357;

    // 0x18046f6a0: add rdi, rcx
    rdi = v22371;

    // 0x18046f6a3: add rdi, rsi
    rdi = v22391;

    // 0x18046f6b0: mov r8, qword ptr [rbp - 0x168]
    r8 = v18029;

    // 0x18046f6b7: mov rcx, r8
    rcx = v22429;

    // 0x18046f6c8: mov rax, r8
    rax = v22429;

    // 0x18046f6ce: mov r13, rax
    r13 = v22441;

    // 0x18046f6d1: add rdx, rcx
    rdx = v22433;

    // 0x18046f6d4: mov r14, qword ptr [rbp - 0x90]
    r14 = v18016;

    // 0x18046f6df: add r15, rdx
    r15 = v22448;

    // 0x18046f6e2: mov r9, qword ptr [rbp - 0x48]
    r9 = v21115;

    // 0x18046f6ea: mov r11, r9
    r11 = v22472;

    // 0x18046f6fb: mov r10, r9
    r10 = v22481;

    // 0x18046f70c: mov rax, r9
    rax = v22481;

    // 0x18046f712: mov rcx, rax
    rcx = v22497;

    // 0x18046f715: add rdx, r10
    rdx = v22489;

    // 0x18046f71c: mov r10, r11
    r10 = v22512;

    // 0x18046f723: add r10, rdx
    r10 = v22504;

    // 0x18046f726: add rcx, r13
    rcx = v22446;

    // 0x18046f744: mov rax, r8
    rax = v22429;

    // 0x18046f747: mov rbx, r8
    rbx = v22429;

    // 0x18046f74d: mov r8, rax
    r8 = v22558;

    // 0x18046f750: add rdx, r13
    rdx = v22548;

    // 0x18046f757: add r15, rdx
    r15 = v22565;

    // 0x18046f768: mov rax, r9
    rax = v22481;

    // 0x18046f76e: mov r14, rax
    r14 = v22593;

    // 0x18046f771: add rdx, rsi
    rdx = v22585;

    // 0x18046f778: add r11, rdx
    r11 = v22600;

    // 0x18046f77b: add r8, rax
    r8 = v22593;

    // 0x18046f78a: or al, byte ptr [rbp - 1]
    rax = t215;

    // 0x18046f78d: movzx eax, al
    rax = t216;

    // 0x18046f790: and eax, dword ptr [rbp - 0x38]
    rax = t217;

    // 0x18046f79b: add rcx, r8
    rcx = v22675;

    // 0x18046f7a1: mov r13, qword ptr [rbp - 0x10]
    r13 = v21210;

    // 0x18046f7a5: or r13, qword ptr [rbp - 0x50]
    r13 = v22695;

    // 0x18046f7ad: mov rax, rbx
    rax = v22556;

    // 0x18046f7bd: mov rsi, rax
    rsi = v22712;

    // 0x18046f7c0: add rdx, r12
    rdx = v22704;

    // 0x18046f7c3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v18016;

    // 0x18046f7ce: add rbx, rdx
    rbx = v22719;

    // 0x18046f7d1: add rsi, r14
    rsi = v22598;

    // 0x18046f7d7: sub rsi, r8
    rsi = v22741;

    // 0x18046f7da: sbb rbx, r15
    rbx = v22749;

    // 0x18046f7dd: mov rax, r13
    rax = v22697;

    // 0x18046f7e7: or rdx, rbx
    rdx = v22775;

    // 0x18046f7ea: add rax, rcx
    rax = v22679;

    // 0x18046f7f0: mov r12, qword ptr [rbp - 0x80]
    r12 = v17268;

    // 0x18046f82c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v17807;

    // 0x18046f83a: imul rdi, rax
    rdi = v22873;

    // 0x18046f84b: imul rax, qword ptr [rbp - 0x18]
    rax = t218;

    // 0x18046f850: sub rdi, rax
    rdi = t219;

    // 0x18046f85d: add rcx, rdi
    rcx = t220;

    // 0x18046f860: imul rcx, qword ptr [rbp - 0x20]
    rcx = v22903;

    // 0x18046f865: sub rdi, rcx
    rdi = t221;

    // 0x18046f872: add rdx, rdi
    rdx = t222;

    // 0x18046f87a: sub rdi, rdx
    rdi = v22915;

    // 0x18046f887: add rsi, rdi
    rsi = t223;

    // 0x18046f88f: sub rdi, rsi
    rdi = v22937;

    // 0x18046f892: mov r8, rdi
    r8 = v22959;

    // 0x18046f89f: add rdi, r8
    rdi = t224;

    // 0x18046f8a7: add rax, qword ptr [rbp - 0x170]
    rax = t225;

    // 0x18046f8ae: add rax, rcx
    rax = t226;

    // 0x18046f8b1: add rax, rdx
    rax = v22991;

    // 0x18046f8b4: add rax, rsi
    rax = v22999;

    // 0x18046f8b7: add rax, rdi
    rax = v23007;

    // 0x18046f8ba: add rax, qword ptr [rbp - 0x58]
    rax = t227;

    // 0x18046f8c8: add rcx, rax
    rcx = t228;

    // 0x18046f8d2: pop rbp
    rbp = v17642;

    // 0x1803f1878: mov rsp, r12
    rsp = v22807;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v21708;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v21942;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v22121;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16622;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v22232;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16851;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v22419;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800d1a58: mov r9, rcx
    r9 = v23081;

    // 0x1800d1a5b: movabs r12, 0xa0f27191caf23fb7
    r12 = 0xa0f27191caf23fb7;

    // 0x1800d1a6f: movabs r15, 0x91136e7acd25181c
    r15 = 0x91136e7acd25181c;

    // 0x1800d1a8d: mov r10, r8
    r10 = v23073;

    // 0x1800d1a90: imul r10, rax
    r10 = t229;

    // 0x1800d1a94: mov rbp, r10
    rbp = v23263;

    // 0x1800d1a97: shr rbp, 0x20
    rbp = t230;

    // 0x1800d1a9b: mov rcx, r10
    rcx = v23263;

    // 0x1800d1a9e: shr rcx, 0x3c
    rcx = t231;

    // 0x1800d1aa2: shr rbp, cl
    rbp = t232;

    // 0x1800d1aa5: xor rbp, r10
    rbp = t233;

    // 0x1800d1aa8: imul rbp, rax
    rbp = t234;

    // 0x1800d1aac: xor rbp, r8
    rbp = t235;

    // 0x1800d1aaf: imul r14, rbp
    r14 = t236;

    // 0x1800d1aba: neg r14
    r14 = t237;

    // 0x1800d1ae9: imul rax, rbp
    rax = t238;

    // 0x1800d1af7: xor r13, rax
    r13 = t239;

    // 0x1800d1b03: lock cmpxchg qword ptr [rcx + r14], r13
    rax = v23364;

    // 0x1800d1b1d: movabs rbx, 0x7c441ca33291bb66
    rbx = 0x7c441ca33291bb66;

    // 0x1800d1b31: mov rdx, rbp
    rdx = v23303;

    // 0x1800d1b34: imul rdx, r15
    rdx = t240;

    // 0x1800d1b3f: neg rdx
    rdx = t241;

    // 0x1800d1b5f: imul rdi, rbp
    rdi = t242;

    // 0x1800d1b63: mov r8, rdi
    r8 = v23470;

    // 0x1800d1b66: xor r8, r9
    r8 = t243;

    // 0x1800d1b69: xor esi, esi
    rsi = 0x0;

    // 0x1800d1b77: call 0x1802925d0
    rsp = 0x7fff001fef28;

    // 0x1802925d0: mov rax, rcx
    rax = v23490;

    // 0x1802925d3: mov r9, rcx
    r9 = v23490;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925ea: imul r11, rdx
    r11 = 0x0;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x180292896: mov r9, rcx
    r9 = v23490;

    // 0x18029289d: sub r9, 0x10
    r9 = 0xfffffffffffffff6;

    // 0x1802928a4: sub rdx, r9
    rdx = 0xa;

    // 0x1802928a7: add r8, r9
    r8 = t244;

    // 0x1802928e7: add rcx, 0x80
    rcx = 0x7fff001ff030;

    // 0x1802928ee: sub r8, 0x80
    r8 = t245;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t253;
    *(uint8_t*)0x7fff001fee7e = t254;
    *(uint8_t*)0x7fff001fee7d = t255;
    *(uint8_t*)0x7fff001fee7c = t256;
    *(uint8_t*)0x7fff001fee7b = t257;
    *(uint8_t*)0x7fff001fee7a = t258;
    *(uint8_t*)0x7fff001fee79 = t259;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001feebf = t267;
    *(uint8_t*)0x7fff001feebe = t268;
    *(uint8_t*)0x7fff001feebd = t269;
    *(uint8_t*)0x7fff001feebc = t270;
    *(uint8_t*)0x7fff001feebb = t271;
    *(uint8_t*)0x7fff001feeba = t272;
    *(uint8_t*)0x7fff001feeb9 = t273;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t274;
    *(uint8_t*)0x7fff001feec6 = t275;
    *(uint8_t*)0x7fff001feec5 = t276;
    *(uint8_t*)0x7fff001feec4 = t277;
    *(uint8_t*)0x7fff001feec3 = t278;
    *(uint8_t*)0x7fff001feec2 = t279;
    *(uint8_t*)0x7fff001feec1 = t280;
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
    *(uint8_t*)0x7fff001feee7 = t281;
    *(uint8_t*)0x7fff001feee6 = t282;
    *(uint8_t*)0x7fff001feee5 = t283;
    *(uint8_t*)0x7fff001feee4 = t284;
    *(uint8_t*)0x7fff001feee3 = t285;
    *(uint8_t*)0x7fff001feee2 = t286;
    *(uint8_t*)0x7fff001feee1 = t287;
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
    *(uint8_t*)0x7fff001feeff = t288;
    *(uint8_t*)0x7fff001feefe = t289;
    *(uint8_t*)0x7fff001feefd = t290;
    *(uint8_t*)0x7fff001feefc = t291;
    *(uint8_t*)0x7fff001feefb = t292;
    *(uint8_t*)0x7fff001feefa = t293;
    *(uint8_t*)0x7fff001feef9 = t294;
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
    *(uint8_t*)0x7fff001fef0f = t295;
    *(uint8_t*)0x7fff001fef0e = t296;
    *(uint8_t*)0x7fff001fef0d = t297;
    *(uint8_t*)0x7fff001fef0c = t298;
    *(uint8_t*)0x7fff001fef0b = t299;
    *(uint8_t*)0x7fff001fef0a = t300;
    *(uint8_t*)0x7fff001fef09 = t301;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t302;
    *(uint8_t*)0x7fff001fef36 = t303;
    *(uint8_t*)0x7fff001fef35 = t304;
    *(uint8_t*)0x7fff001fef34 = t305;
    *(uint8_t*)0x7fff001fef33 = t306;
    *(uint8_t*)0x7fff001fef32 = t307;
    *(uint8_t*)0x7fff001fef31 = t308;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t316;
    *(uint8_t*)0x7fff001fef7e = t317;
    *(uint8_t*)0x7fff001fef7d = t318;
    *(uint8_t*)0x7fff001fef7c = t319;
    *(uint8_t*)0x7fff001fef7b = t320;
    *(uint8_t*)0x7fff001fef7a = t321;
    *(uint8_t*)0x7fff001fef79 = t322;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t323;
    *(uint8_t*)0x7fff001fefbe = t324;
    *(uint8_t*)0x7fff001fefbd = t325;
    *(uint8_t*)0x7fff001fefbc = t326;
    *(uint8_t*)0x7fff001fefbb = t327;
    *(uint8_t*)0x7fff001fefba = t328;
    *(uint8_t*)0x7fff001fefb9 = t329;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803bb9a0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808c0b4e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808c0b5f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814a7126: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814a7135: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x1814a7141: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t330;
    *(uint8_t*)0x7fff001fed2e = t331;
    *(uint8_t*)0x7fff001fed2d = t332;
    *(uint8_t*)0x7fff001fed2c = t333;
    *(uint8_t*)0x7fff001fed2b = t334;
    *(uint8_t*)0x7fff001fed2a = t335;
    *(uint8_t*)0x7fff001fed29 = t336;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1814a714d: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x1814a7159: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t337;
    *(uint8_t*)0x7fff001fed26 = t338;
    *(uint8_t*)0x7fff001fed25 = t339;
    *(uint8_t*)0x7fff001fed24 = t340;
    *(uint8_t*)0x7fff001fed23 = t341;
    *(uint8_t*)0x7fff001fed22 = t342;
    *(uint8_t*)0x7fff001fed21 = t343;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x1814a7168: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t344;
    *(uint8_t*)0x7fff001fed1e = t345;
    *(uint8_t*)0x7fff001fed1d = t346;
    *(uint8_t*)0x7fff001fed1c = t347;
    *(uint8_t*)0x7fff001fed1b = t348;
    *(uint8_t*)0x7fff001fed1a = t349;
    *(uint8_t*)0x7fff001fed19 = t350;
    *(uint64_t*)0x7fff001fed18 = v2844;

    // 0x1814a718e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdfd078cb2a190bef;

    // 0x1814a71a1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdfd078cb2a190bf0;

    // 0x1814a71a8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x1814a71d9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t351;
    *(uint8_t*)0x7fff001fed16 = t352;
    *(uint8_t*)0x7fff001fed15 = t353;
    *(uint8_t*)0x7fff001fed14 = t354;
    *(uint8_t*)0x7fff001fed13 = t355;
    *(uint8_t*)0x7fff001fed12 = t356;
    *(uint8_t*)0x7fff001fed11 = t357;
    *(uint64_t*)0x7fff001fed10 = v2941;

    // 0x1814a71e4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2912;

    // 0x1814a71f6: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v2985;

    // 0x1814a720b: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1814a7222: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2857;

    // 0x1814a7230: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3037;

    // 0x1814a7269: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3106;

    // 0x1814a733c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3357;

    // 0x1814a7351: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3379;

    // 0x1814a735a: mov dword ptr [rbp - 0x8c], eax
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1814a7365: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1814a7370: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1814a7378: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1814a7386: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1814a738d: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1814a73af: cmp eax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a73b9: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a73fb: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3668;

    // 0x1814a74f2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3976;

    // 0x1814a7504: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3000;

    // 0x1814a750f: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v4017;

    // 0x1814a7522: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4037;

    // 0x1814a752d: mov dword ptr [rbp - 0x84], ecx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1814a7538: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1814a7540: cmp r12d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a754a: test dword ptr [rbp - 0x50], 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7566: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7577: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a75ad: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4296;

    // 0x1814a760c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4403;

    // 0x1814a7617: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x1814a763b: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x1814a7761: cmp edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0xfff;

    // 0x1814a776f: cmp edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a778a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4924;

    // 0x1814a778e: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a779b: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v4952;

    // 0x1814a77a7: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a77d5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5065;

    // 0x1814a77fd: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4379;

    // 0x1814a780b: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v5124;

    // 0x1814a7818: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfe000008;

    // 0x1814a783f: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1814a7966: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7974: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a798f: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v5645;

    // 0x1814a79a2: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v5667;

    // 0x1814a79ac: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a79c1: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5703;

    // 0x1814a79e9: mov dword ptr [rbp - 0x7c], edi
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x1814a7bbb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x67692228925f4ca0;

    // 0x1814a7bc8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6315;

    // 0x1814a7c8b: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v6544;

    // 0x1814a7cb6: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v6023;

    // 0x1814a7cec: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5eaa8d2fe0533a27;

    // 0x1814a7d02: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6679;

    // 0x1814a7d35: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v6750;

    // 0x1814a7d6f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6836;

    // 0x1814a7da8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6913;

    // 0x1814a7db3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6930;

    // 0x1814a7de3: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5832;

    // 0x1814a7df5: cmp eax, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1814a7dfc: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1814a7e17: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7e2b: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7e77: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7e80: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1814a7eae: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7f0b: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1814a7f12: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1814a7f33: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7f49: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7f96: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a7f9e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1814a7fcb: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a8071: cmp edi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x28;

    // 0x1814a808a: cmp esi, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a80fa: cmp edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x28;

    // 0x1814a810f: cmp r10d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814a8121: mov qword ptr [r11], r10
    *(uint64_t*)0x7fff001fee40 = v8275;

    // 0x1814a8124: mov qword ptr [r11 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t358;
    *(uint8_t*)0x7fff001fee7e = t359;
    *(uint8_t*)0x7fff001fee7d = t360;
    *(uint8_t*)0x7fff001fee7c = t361;
    *(uint8_t*)0x7fff001fee7b = t362;
    *(uint8_t*)0x7fff001fee7a = t363;
    *(uint8_t*)0x7fff001fee79 = t364;
    *(uint64_t*)0x7fff001fee78 = v7951;

    // 0x1814a8128: mov qword ptr [r11 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t365;
    *(uint8_t*)0x7fff001feebe = t366;
    *(uint8_t*)0x7fff001feebd = t367;
    *(uint8_t*)0x7fff001feebc = t368;
    *(uint8_t*)0x7fff001feebb = t369;
    *(uint8_t*)0x7fff001feeba = t370;
    *(uint8_t*)0x7fff001feeb9 = t371;
    *(uint64_t*)0x7fff001feeb8 = v8039;

    // 0x1814a81ba: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t372;
    *(uint8_t*)0x7fff001feec6 = t373;
    *(uint8_t*)0x7fff001feec5 = t374;
    *(uint8_t*)0x7fff001feec4 = t375;
    *(uint8_t*)0x7fff001feec3 = t376;
    *(uint8_t*)0x7fff001feec2 = t377;
    *(uint8_t*)0x7fff001feec1 = t378;
    *(uint64_t*)0x7fff001feec0 = v8517;

    // 0x1814a825d: mov qword ptr [r13 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t379;
    *(uint8_t*)0x7fff001fef0e = t380;
    *(uint8_t*)0x7fff001fef0d = t381;
    *(uint8_t*)0x7fff001fef0c = t382;
    *(uint8_t*)0x7fff001fef0b = t383;
    *(uint8_t*)0x7fff001fef0a = t384;
    *(uint8_t*)0x7fff001fef09 = t385;
    *(uint64_t*)0x7fff001fef08 = v8768;

    // 0x1814a82cd: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8949;

    // 0x1814a8311: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9016;

    // 0x18155192a: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v9217;

    // 0x181551939: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v9244;

    // 0x181551967: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc9ca67b303a3aba3;

    // 0x18155197a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc9ca67b303a3aba4;

    // 0x1815519fd: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t393;
    *(uint8_t*)0x7fff001fedd6 = t394;
    *(uint8_t*)0x7fff001fedd5 = t395;
    *(uint8_t*)0x7fff001fedd4 = t396;
    *(uint8_t*)0x7fff001fedd3 = t397;
    *(uint8_t*)0x7fff001fedd2 = t398;
    *(uint8_t*)0x7fff001fedd1 = t399;
    *(uint64_t*)0x7fff001fedd0 = v9435;

    // 0x181551a0b: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v8957;

    // 0x181551a17: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v9479;

    // 0x181551a23: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t400;
    *(uint8_t*)0x7fff001fecbe = t401;
    *(uint8_t*)0x7fff001fecbd = t402;
    *(uint8_t*)0x7fff001fecbc = t403;
    *(uint8_t*)0x7fff001fecbb = t404;
    *(uint8_t*)0x7fff001fecba = t405;
    *(uint8_t*)0x7fff001fecb9 = t406;
    *(uint64_t*)0x7fff001fecb8 = v9492;

    // 0x181551a32: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t407;
    *(uint8_t*)0x7fff001fecb6 = t408;
    *(uint8_t*)0x7fff001fecb5 = t409;
    *(uint8_t*)0x7fff001fecb4 = t410;
    *(uint8_t*)0x7fff001fecb3 = t411;
    *(uint8_t*)0x7fff001fecb2 = t412;
    *(uint8_t*)0x7fff001fecb1 = t413;
    *(uint64_t*)0x7fff001fecb0 = v9505;

    // 0x181551a41: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t414;
    *(uint8_t*)0x7fff001fecae = t415;
    *(uint8_t*)0x7fff001fecad = t416;
    *(uint8_t*)0x7fff001fecac = t417;
    *(uint8_t*)0x7fff001fecab = t418;
    *(uint8_t*)0x7fff001fecaa = t419;
    *(uint8_t*)0x7fff001feca9 = t420;
    *(uint64_t*)0x7fff001feca8 = v9518;

    // 0x181551a50: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t421;
    *(uint8_t*)0x7fff001feca6 = t422;
    *(uint8_t*)0x7fff001feca5 = t423;
    *(uint8_t*)0x7fff001feca4 = t424;
    *(uint8_t*)0x7fff001feca3 = t425;
    *(uint8_t*)0x7fff001feca2 = t426;
    *(uint8_t*)0x7fff001feca1 = t427;
    *(uint64_t*)0x7fff001feca0 = v9531;

    // 0x181551a5f: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t428;
    *(uint8_t*)0x7fff001fec9e = t429;
    *(uint8_t*)0x7fff001fec9d = t430;
    *(uint8_t*)0x7fff001fec9c = t431;
    *(uint8_t*)0x7fff001fec9b = t432;
    *(uint8_t*)0x7fff001fec9a = t433;
    *(uint8_t*)0x7fff001fec99 = t434;
    *(uint64_t*)0x7fff001fec98 = v9544;

    // 0x181551a6e: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v9557;

    // 0x181551a7d: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9570;

    // 0x181551a8c: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9583;

    // 0x181551a9b: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9596;

    // 0x181551aaa: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9609;

    // 0x181551ada: movdqu xmmword ptr [r10 + r8], xmm1
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x181551b14: movdqu xmmword ptr [r10 + r8], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint128_t*)0x7fff001ff080 = 0x0;

    // 0x181551b34: mov qword ptr [r9 + rsi], r10
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v9732;

    // 0x181551b83: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v9809;

    // 0x181551b8f: mov byte ptr [rdi + rcx], dl
    *(uint8_t*)0x7fff001ff0c0 = 0x0;

    // 0x181551bb5: mov qword ptr [rbp - 0x128], r14
    *(uint64_t*)0x7fff001fed08 = v9303;

    // 0x181551bf5: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v9257;

    // 0x181551c1d: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v9923;

    // 0x181551c34: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10002;

    // 0x181551d47: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181551d5f: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181551d79: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10329;

    // 0x181551d8c: cmp r8d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181551d9c: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181551df3: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v10604;

    // 0x181551e0b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v10625;

    // 0x181551e1f: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v10649;

    // 0x181551e3b: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181551e46: mov dword ptr [rbp - 0x48], r10d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x181551e4a: cmp r8, rcx
    *(bytes<0>*)<sym> = v10694;

    // 0x181551ed4: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v10621;

    // 0x181551f68: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11094;

    // 0x181551fab: mov dword ptr [rbp - 0x12c], eax
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x181551fc3: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v11175;

    // 0x181551fce: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v11219;

    // 0x181551fd7: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181551ff7: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552006: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552029: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v11362;

    // 0x181552046: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v11395;

    // 0x181552065: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v11422;

    // 0x18155207c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11468;

    // 0x181552083: mov dword ptr [rbp - 0xb8], r12d
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18155208f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11504;

    // 0x1815520b6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11563;

    // 0x1815520c3: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v11552;

    // 0x1815520cd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11604;

    // 0x1815520d8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v11624;

    // 0x1815520ec: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1815520ff: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v11693;

    // 0x18155210c: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x181552118: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x181552128: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v11752;

    // 0x181552132: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v11770;

    // 0x18155214f: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v11526;

    // 0x18155215d: mov dword ptr [rbp - 0x90], r14d
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181552167: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155216e: mov dword ptr [rbp - 0xd0], r14d
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x181552179: mov dword ptr [rbp - 0x100], r14d
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x181552187: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v11867;

    // 0x18155219b: mov dword ptr [rbp - 0xa8], ebx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1815521ac: mov dword ptr [rbp - 0x28], ebx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1815521b9: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1815521c1: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815521c6: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v11968;

    // 0x1815521e3: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1815521fb: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552210: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v12074;

    // 0x181552217: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552240: cmp dword ptr [rbp - 0x28], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815522ca: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815522d3: cmp dword ptr [rbp - 0x28], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815522e0: cmp edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155230c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155231f: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552363: cmp dword ptr [rbp - 0x100], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18155238e: cmp r10d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815523a1: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815523ac: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v12721;

    // 0x1815523b0: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v12671;

    // 0x1815523bf: mov dword ptr [rbp - 0x1c], edx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1815523ce: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v12778;

    // 0x1815523e1: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v12814;

    // 0x1815523f4: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v12839;

    // 0x181552406: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18155240d: cmp eax, esi
    *(bytes<0>*)<sym> = 0x2;

    // 0x181552415: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v12887;

    // 0x18155241e: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552426: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v12923;

    // 0x181552548: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13300;

    // 0x181552583: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815526a4: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815526be: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v13741;

    // 0x1815526c5: cmp rsi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815526d1: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v13769;

    // 0x1815526f6: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x181552796: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v14020;

    // 0x18155280c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v14152;

    // 0x18155284f: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v14232;

    // 0x1815528ae: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v14336;

    // 0x1815528bf: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v14358;

    // 0x181552917: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v14467;

    // 0x181552986: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v14596;

    // 0x1815529a7: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v14634;

    // 0x1815529df: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v14688;

    // 0x1815529ee: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14717;

    // 0x1815529f5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14730;

    // 0x181552a56: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v14855;

    // 0x181552a8e: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v14919;

    // 0x181552a9c: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v14948;

    // 0x181552af0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15065;

    // 0x181552afb: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v15082;

    // 0x181552b2d: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552b35: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181552b50: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v13896;

    // 0x181552b6d: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552bc1: cmp dword ptr [rbp - 0x12c], r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181552bce: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181552bf7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552c11: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552c96: cmp rax, r9
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181552c9d: cmp r9, r15
    *(bytes<0>*)<sym> = v15661;

    // 0x181552ce1: cmp r9, r13
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181552ce8: cmp r13, rax
    *(bytes<0>*)<sym> = v15759;

    // 0x181552d2e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v15940;

    // 0x181552da3: cmp r8d, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = 0x29;

    // 0x181552dba: cmp eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181552e30: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v16246;

    // 0x181552e4b: cmp r9, qword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = v16215;

    // 0x181552e64: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v16322;

    // 0x181552ee1: mov qword ptr [r10], r11
    *(uint64_t*)0x7fff001fee40 = v16506;

    // 0x181552ee4: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
    *(uint64_t*)0x7fff001fee78 = v15964;

    // 0x181552ee8: mov qword ptr [r10 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v16057;

    // 0x181552eec: mov qword ptr [r10 + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
    *(uint64_t*)0x7fff001feec0 = v16468;

    // 0x181552f34: mov qword ptr [r10 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t456;
    *(uint8_t*)0x7fff001feee6 = t457;
    *(uint8_t*)0x7fff001feee5 = t458;
    *(uint8_t*)0x7fff001feee4 = t459;
    *(uint8_t*)0x7fff001feee3 = t460;
    *(uint8_t*)0x7fff001feee2 = t461;
    *(uint8_t*)0x7fff001feee1 = t462;
    *(uint64_t*)0x7fff001feee0 = v16622;

    // 0x181552fa7: mov qword ptr [r10 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t463;
    *(uint8_t*)0x7fff001fef0e = t464;
    *(uint8_t*)0x7fff001fef0d = t465;
    *(uint8_t*)0x7fff001fef0c = t466;
    *(uint8_t*)0x7fff001fef0b = t467;
    *(uint8_t*)0x7fff001fef0a = t468;
    *(uint8_t*)0x7fff001fef09 = t469;
    *(uint64_t*)0x7fff001fef08 = v16808;

    // 0x181553007: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v16915;

    // 0x18155302b: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t470;
    *(uint8_t*)0x7fff001fef66 = t471;
    *(uint8_t*)0x7fff001fef65 = t472;
    *(uint8_t*)0x7fff001fef64 = t473;
    *(uint8_t*)0x7fff001fef63 = t474;
    *(uint8_t*)0x7fff001fef62 = t475;
    *(uint8_t*)0x7fff001fef61 = t476;
    *(uint64_t*)0x7fff001fef60 = v16851;

    // 0x181553032: mov qword ptr [r14 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v16965;

    // 0x181553108: mov qword ptr [r12 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v16973;

    // 0x181553116: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v17151;

    // 0x181553135: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v17329;

    // 0x18155313d: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v17337;

    // 0x1815531ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v17451;

    // 0x18046e74e: push rbp
    *(uint8_t*)0x7fff001fee37 = t477;
    *(uint8_t*)0x7fff001fee36 = t478;
    *(uint8_t*)0x7fff001fee35 = t479;
    *(uint8_t*)0x7fff001fee34 = t480;
    *(uint8_t*)0x7fff001fee33 = t481;
    *(uint8_t*)0x7fff001fee32 = t482;
    *(uint8_t*)0x7fff001fee31 = t483;
    *(uint64_t*)0x7fff001fee30 = v17642;

    // 0x18046e75d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x98;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0x66;
    *(uint8_t*)0x7fff001fed9c = 0xb0;
    *(uint8_t*)0x7fff001fed9b = 0x64;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v17669;

    // 0x18046e78d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3bff3a26cdbcebf9;

    // 0x18046e794: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17712;

    // 0x18046e7a7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3bff3a26cdbcebfa;

    // 0x18046e7cb: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17742;

    // 0x18046e7e1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17807;

    // 0x18046e7fb: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v17268;

    // 0x18046e804: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xcf;
    *(uint8_t*)0x7fff001fecc6 = 0xe5;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0x7f;
    *(uint8_t*)0x7fff001fecc3 = 0xec;
    *(uint8_t*)0x7fff001fecc2 = 0xf2;
    *(uint8_t*)0x7fff001fecc1 = 0x9a;
    *(uint64_t*)0x7fff001fecc0 = v17854;

    // 0x18046e810: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t484;
    *(uint8_t*)0x7fff001fedce = t485;
    *(uint8_t*)0x7fff001fedcd = t486;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint8_t*)0x7fff001fedcb = t488;
    *(uint8_t*)0x7fff001fedca = t489;
    *(uint8_t*)0x7fff001fedc9 = t490;
    *(uint64_t*)0x7fff001fedc8 = v17873;

    // 0x18046e819: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v17886;

    // 0x18046e825: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v17899;

    // 0x18046e831: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17912;

    // 0x18046e83d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17925;

    // 0x18046e849: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t491;
    *(uint8_t*)0x7fff001fed06 = t492;
    *(uint8_t*)0x7fff001fed05 = t493;
    *(uint8_t*)0x7fff001fed04 = t494;
    *(uint8_t*)0x7fff001fed03 = t495;
    *(uint8_t*)0x7fff001fed02 = t496;
    *(uint8_t*)0x7fff001fed01 = t497;
    *(uint64_t*)0x7fff001fed00 = v17938;

    // 0x18046e855: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t498;
    *(uint8_t*)0x7fff001fece6 = t499;
    *(uint8_t*)0x7fff001fece5 = t500;
    *(uint8_t*)0x7fff001fece4 = t501;
    *(uint8_t*)0x7fff001fece3 = t502;
    *(uint8_t*)0x7fff001fece2 = t503;
    *(uint8_t*)0x7fff001fece1 = t504;
    *(uint64_t*)0x7fff001fece0 = v17951;

    // 0x18046e864: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t505;
    *(uint8_t*)0x7fff001fecde = t506;
    *(uint8_t*)0x7fff001fecdd = t507;
    *(uint8_t*)0x7fff001fecdc = t508;
    *(uint8_t*)0x7fff001fecdb = t509;
    *(uint8_t*)0x7fff001fecda = t510;
    *(uint8_t*)0x7fff001fecd9 = t511;
    *(uint64_t*)0x7fff001fecd8 = v17964;

    // 0x18046e873: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t512;
    *(uint8_t*)0x7fff001fedae = t513;
    *(uint8_t*)0x7fff001fedad = t514;
    *(uint8_t*)0x7fff001fedac = t515;
    *(uint8_t*)0x7fff001fedab = t516;
    *(uint8_t*)0x7fff001fedaa = t517;
    *(uint8_t*)0x7fff001feda9 = t518;
    *(uint64_t*)0x7fff001feda8 = v17977;

    // 0x18046e882: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t519;
    *(uint8_t*)0x7fff001fecd6 = t520;
    *(uint8_t*)0x7fff001fecd5 = t521;
    *(uint8_t*)0x7fff001fecd4 = t522;
    *(uint8_t*)0x7fff001fecd3 = t523;
    *(uint8_t*)0x7fff001fecd2 = t524;
    *(uint8_t*)0x7fff001fecd1 = t525;
    *(uint64_t*)0x7fff001fecd0 = v17990;

    // 0x18046e891: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18003;

    // 0x18046e89d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18016;

    // 0x18046e8ac: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18029;

    // 0x18046e9b9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xcc;
    *(uint8_t*)0x7fff001fecee = 0x53;
    *(uint8_t*)0x7fff001feced = 0x13;
    *(uint8_t*)0x7fff001fecec = 0xad;
    *(uint8_t*)0x7fff001feceb = 0x66;
    *(uint8_t*)0x7fff001fecea = 0x44;
    *(uint8_t*)0x7fff001fece9 = 0x9b;
    *(uint64_t*)0x7fff001fece8 = v18309;

    // 0x18046e9cd: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x65;
    *(uint8_t*)0x7fff001fecfe = 0x6e;
    *(uint8_t*)0x7fff001fecfd = 0x12;
    *(uint8_t*)0x7fff001fecfc = 0xd4;
    *(uint8_t*)0x7fff001fecfb = 0x6f;
    *(uint8_t*)0x7fff001fecfa = 0x80;
    *(uint8_t*)0x7fff001fecf9 = 0xd2;
    *(uint64_t*)0x7fff001fecf8 = v18329;

    // 0x18046e9d7: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t526;
    *(uint8_t*)0x7fff001fecf6 = t527;
    *(uint8_t*)0x7fff001fecf5 = t528;
    *(uint8_t*)0x7fff001fecf4 = t529;
    *(uint8_t*)0x7fff001fecf3 = t530;
    *(uint8_t*)0x7fff001fecf2 = t531;
    *(uint8_t*)0x7fff001fecf1 = t532;
    *(uint64_t*)0x7fff001fecf0 = v18348;

    // 0x18046ea1d: mov r11d, edx
    *(bytes<0>*)<sym> = t533;

    // 0x18046ea20: neg r11d
    *(bytes<0>*)<sym> = t534;

    // 0x18046ea2c: and r11d, r15d
    *(bytes<0>*)<sym> = t535;

    // 0x18046ea33: add r10d, r8d
    *(bytes<0>*)<sym> = t536;

    // 0x18046ea39: neg r13d
    *(bytes<0>*)<sym> = t537;

    // 0x18046ea3c: and r13d, r15d
    *(bytes<0>*)<sym> = t538;

    // 0x18046ea44: sub ebx, edx
    *(bytes<0>*)<sym> = t539;

    // 0x18046ea46: and ebx, r15d
    *(bytes<0>*)<sym> = t540;

    // 0x18046ea49: cmp ebx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x18046ea4c: sbb r10d, 0
    *(bytes<0>*)<sym> = t542;

    // 0x18046ea50: neg r10d
    *(bytes<0>*)<sym> = t543;

    // 0x18046ea53: and r10d, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x18046ea56: test r13d, r13d
    *(bytes<0>*)<sym> = v18486;

    // 0x18046ea69: cmp r10d, r13d
    *(bytes<0>*)<sym> = t545;

    // 0x18046ea7e: mov ebx, edx
    *(bytes<0>*)<sym> = t546;

    // 0x18046ea93: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xa4;
    *(uint8_t*)0x7fff001fed46 = 0x8e;
    *(uint8_t*)0x7fff001fed45 = 0x33;
    *(uint8_t*)0x7fff001fed44 = 0x1c;
    *(uint8_t*)0x7fff001fed43 = 0x8e;
    *(uint8_t*)0x7fff001fed42 = 0x80;
    *(uint8_t*)0x7fff001fed41 = 0xcd;
    *(uint64_t*)0x7fff001fed40 = v18644;

    // 0x18046eaa4: movzx edx, dl
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x18046eaa7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t549;
    *(uint8_t*)0x7fff001fed3e = t550;
    *(uint8_t*)0x7fff001fed3d = t551;
    *(uint8_t*)0x7fff001fed3c = t552;
    *(uint8_t*)0x7fff001fed3b = t553;
    *(uint8_t*)0x7fff001fed3a = t554;
    *(uint8_t*)0x7fff001fed39 = t555;
    *(uint64_t*)0x7fff001fed38 = v18693;

    // 0x18046eaf3: cmp r14, r8
    *(bytes<0>*)<sym> = 0xd5745a1372befe98;

    // 0x18046eb0a: cmp r14, r8
    *(bytes<0>*)<sym> = 0x54ac0bd40702956;

    // 0x18046eb11: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v18815;

    // 0x18046eb19: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t556;
    *(uint8_t*)0x7fff001fed4e = t557;
    *(uint8_t*)0x7fff001fed4d = t558;
    *(uint8_t*)0x7fff001fed4c = t559;
    *(uint8_t*)0x7fff001fed4b = t560;
    *(uint8_t*)0x7fff001fed4a = t561;
    *(uint8_t*)0x7fff001fed49 = t562;
    *(uint64_t*)0x7fff001fed48 = v18828;

    // 0x18046eb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x54ac0bd40702955;

    // 0x18046eb36: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v18796;

    // 0x18046eb57: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18046ebdb: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v18396;

    // 0x18046ebe5: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v19060;

    // 0x18046ebf3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xac;
    *(uint8_t*)0x7fff001fedbe = 0xa2;
    *(uint8_t*)0x7fff001fedbd = 0x2b;
    *(uint8_t*)0x7fff001fedbc = 0x3;
    *(uint8_t*)0x7fff001fedbb = 0xa6;
    *(uint8_t*)0x7fff001fedba = 0x35;
    *(uint8_t*)0x7fff001fedb9 = 0xc7;
    *(uint64_t*)0x7fff001fedb8 = v18908;

    // 0x18046ed4b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
    *(uint64_t*)0x7fff001fede8 = v19480;

    // 0x18046ed8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t570;
    *(uint8_t*)0x7fff001fed66 = t571;
    *(uint8_t*)0x7fff001fed65 = t572;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint8_t*)0x7fff001fed63 = t574;
    *(uint8_t*)0x7fff001fed62 = t575;
    *(uint8_t*)0x7fff001fed61 = t576;
    *(uint64_t*)0x7fff001fed60 = v19558;

    // 0x18046edaf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t577;
    *(uint8_t*)0x7fff001fed6e = t578;
    *(uint8_t*)0x7fff001fed6d = t579;
    *(uint8_t*)0x7fff001fed6c = t580;
    *(uint8_t*)0x7fff001fed6b = t581;
    *(uint8_t*)0x7fff001fed6a = t582;
    *(uint8_t*)0x7fff001fed69 = t583;
    *(uint64_t*)0x7fff001fed68 = v19598;

    // 0x18046edd0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v19632;

    // 0x18046ede2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v19649;

    // 0x18046ede9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x6e;
    *(uint8_t*)0x7fff001fed0e = 0x5d;
    *(uint8_t*)0x7fff001fed0d = 0xd3;
    *(uint8_t*)0x7fff001fed0c = 0x1d;
    *(uint8_t*)0x7fff001fed0b = 0xd;
    *(uint8_t*)0x7fff001fed0a = 0xab;
    *(uint8_t*)0x7fff001fed09 = 0xa0;
    *(uint64_t*)0x7fff001fed08 = v19664;

    // 0x18046ee0c: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t584;
    *(uint8_t*)0x7fff001fee2f = t584;

    // 0x18046ee42: mov dword ptr [rcx + rbx], eax
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint32_t*)0x7fff001ff0a0 = 0x0;

    // 0x18046ee5c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19793;

    // 0x18046ee66: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x18046eea5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v19877;

    // 0x18046eeaf: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18046eef0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19968;

    // 0x18046eefa: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18046efac: movzx ecx, sil
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x18046efb0: and ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t587;

    // 0x18046efb3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t588;
    *(uint8_t*)0x7fff001fee1e = t589;
    *(uint8_t*)0x7fff001fee1d = t590;
    *(uint8_t*)0x7fff001fee1c = t591;
    *(uint8_t*)0x7fff001fee1b = t592;
    *(uint8_t*)0x7fff001fee1a = t593;
    *(uint8_t*)0x7fff001fee19 = t594;
    *(uint64_t*)0x7fff001fee18 = v20198;

    // 0x18046efbb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t595;
    *(uint8_t*)0x7fff001fede6 = t596;
    *(uint8_t*)0x7fff001fede5 = t597;
    *(uint8_t*)0x7fff001fede4 = t598;
    *(uint8_t*)0x7fff001fede3 = t599;
    *(uint8_t*)0x7fff001fede2 = t600;
    *(uint8_t*)0x7fff001fede1 = t601;
    *(uint64_t*)0x7fff001fede0 = v20216;

    // 0x18046efe6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20266;

    // 0x18046efff: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v20292;

    // 0x18046f03d: mov dword ptr [rcx + r8], r14d
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint32_t*)0x7fff001ff0a4 = 0x0;

    // 0x18046f05a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x752fc6b7a2ce736d;

    // 0x18046f09d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20450;

    // 0x18046f0c6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t602;
    *(uint8_t*)0x7fff001fedf6 = t603;
    *(uint8_t*)0x7fff001fedf5 = t604;
    *(uint8_t*)0x7fff001fedf4 = t605;
    *(uint8_t*)0x7fff001fedf3 = t606;
    *(uint8_t*)0x7fff001fedf2 = t607;
    *(uint8_t*)0x7fff001fedf1 = t608;
    *(uint64_t*)0x7fff001fedf0 = v20516;

    // 0x18046f145: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20662;

    // 0x18046f15d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7993c63e25b52c86;

    // 0x18046f19d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa26005a01fd0b16e;

    // 0x18046f1b1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v20551;

    // 0x18046f1ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f629bdcbcd701e5;

    // 0x18046f269: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v21023;

    // 0x18046f273: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t609;
    *(uint8_t*)0x7fff001fedde = t610;
    *(uint8_t*)0x7fff001feddd = t611;
    *(uint8_t*)0x7fff001feddc = t612;
    *(uint8_t*)0x7fff001feddb = t613;
    *(uint8_t*)0x7fff001fedda = t614;
    *(uint8_t*)0x7fff001fedd9 = t615;
    *(uint64_t*)0x7fff001fedd8 = v21047;

    // 0x18046f283: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21084;

    // 0x18046f29c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21115;

    // 0x18046f2e0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21210;

    // 0x18046f355: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = t616;
    *(uint8_t*)0x7fff001fee46 = t617;
    *(uint8_t*)0x7fff001fee45 = t618;
    *(uint8_t*)0x7fff001fee44 = t619;
    *(uint8_t*)0x7fff001fee43 = t620;
    *(uint8_t*)0x7fff001fee42 = t621;
    *(uint8_t*)0x7fff001fee41 = t622;
    *(uint64_t*)0x7fff001fee40 = v21055;

    // 0x18046f358: mov qword ptr [rbx + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v21306;

    // 0x18046f397: mov qword ptr [rbx + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v21321;

    // 0x18046f3ba: mov qword ptr [rbx + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v21419;

    // 0x18046f3be: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v21432;

    // 0x18046f487: mov qword ptr [rbx + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t623;
    *(uint8_t*)0x7fff001fee7e = t624;
    *(uint8_t*)0x7fff001fee7d = t625;
    *(uint8_t*)0x7fff001fee7c = t626;
    *(uint8_t*)0x7fff001fee7b = t627;
    *(uint8_t*)0x7fff001fee7a = t628;
    *(uint8_t*)0x7fff001fee79 = t629;
    *(uint64_t*)0x7fff001fee78 = v21708;

    // 0x18046f539: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t630;
    *(uint8_t*)0x7fff001feebe = t631;
    *(uint8_t*)0x7fff001feebd = t632;
    *(uint8_t*)0x7fff001feebc = t633;
    *(uint8_t*)0x7fff001feebb = t634;
    *(uint8_t*)0x7fff001feeba = t635;
    *(uint8_t*)0x7fff001feeb9 = t636;
    *(uint64_t*)0x7fff001feeb8 = v21942;

    // 0x18046f5bc: mov qword ptr [rbx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t637;
    *(uint8_t*)0x7fff001feec6 = t638;
    *(uint8_t*)0x7fff001feec5 = t639;
    *(uint8_t*)0x7fff001feec4 = t640;
    *(uint8_t*)0x7fff001feec3 = t641;
    *(uint8_t*)0x7fff001feec2 = t642;
    *(uint8_t*)0x7fff001feec1 = t643;
    *(uint64_t*)0x7fff001feec0 = v22121;

    // 0x18046f60f: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t644;
    *(uint8_t*)0x7fff001fef0e = t645;
    *(uint8_t*)0x7fff001fef0d = t646;
    *(uint8_t*)0x7fff001fef0c = t647;
    *(uint8_t*)0x7fff001fef0b = t648;
    *(uint8_t*)0x7fff001fef0a = t649;
    *(uint8_t*)0x7fff001fef09 = t650;
    *(uint64_t*)0x7fff001fef08 = v22232;

    // 0x18046f78d: movzx eax, al
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t651;

    // 0x18046f790: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t652;

    // 0x18046f7f4: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v22419;

    // 0x18046f7fc: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v22791;

    // 0x18046f804: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v22799;

    // 0x18046f824: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v22852;

    // 0x1803f187b: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803f1880;

    // 0x1803f1888: call 0x1800d1a45
    *(uint64_t*)0x7fff001feff8 = 0x1803f188d;

    // 0x1800d1a45: push r15
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v23089;

    // 0x1800d1a47: push r14
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v23093;

    // 0x1800d1a49: push r13
    *(uint8_t*)0x7fff001fefe7 = t667;
    *(uint8_t*)0x7fff001fefe6 = t668;
    *(uint8_t*)0x7fff001fefe5 = t669;
    *(uint8_t*)0x7fff001fefe4 = t670;
    *(uint8_t*)0x7fff001fefe3 = t671;
    *(uint8_t*)0x7fff001fefe2 = t672;
    *(uint8_t*)0x7fff001fefe1 = t673;
    *(uint64_t*)0x7fff001fefe0 = v23113;

    // 0x1800d1a4b: push r12
    *(uint64_t*)0x7fff001fefd8 = v23103;

    // 0x1800d1a4d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t674;
    *(uint8_t*)0x7fff001fefd6 = t675;
    *(uint8_t*)0x7fff001fefd5 = t676;
    *(uint8_t*)0x7fff001fefd4 = t677;
    *(uint8_t*)0x7fff001fefd3 = t678;
    *(uint8_t*)0x7fff001fefd2 = t679;
    *(uint8_t*)0x7fff001fefd1 = t680;
    *(uint64_t*)0x7fff001fefd0 = v23109;

    // 0x1800d1a4e: push rdi
    *(uint8_t*)0x7fff001fefcf = t681;
    *(uint8_t*)0x7fff001fefce = t682;
    *(uint8_t*)0x7fff001fefcd = t683;
    *(uint8_t*)0x7fff001fefcc = t684;
    *(uint8_t*)0x7fff001fefcb = t685;
    *(uint8_t*)0x7fff001fefca = t686;
    *(uint8_t*)0x7fff001fefc9 = t687;
    *(uint64_t*)0x7fff001fefc8 = v23067;

    // 0x1800d1a4f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t688;
    *(uint8_t*)0x7fff001fefc6 = t689;
    *(uint8_t*)0x7fff001fefc5 = t690;
    *(uint8_t*)0x7fff001fefc4 = t691;
    *(uint8_t*)0x7fff001fefc3 = t692;
    *(uint8_t*)0x7fff001fefc2 = t693;
    *(uint8_t*)0x7fff001fefc1 = t694;
    *(uint64_t*)0x7fff001fefc0 = v23123;

    // 0x1800d1a50: push rbx
    *(uint8_t*)0x7fff001fefbf = t695;
    *(uint8_t*)0x7fff001fefbe = t696;
    *(uint8_t*)0x7fff001fefbd = t697;
    *(uint8_t*)0x7fff001fefbc = t698;
    *(uint8_t*)0x7fff001fefbb = t699;
    *(uint8_t*)0x7fff001fefba = t700;
    *(uint8_t*)0x7fff001fefb9 = t701;
    *(uint64_t*)0x7fff001fefb8 = v23101;

    // 0x1800d1ac1: cmp rax, 2
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x1800d1ad6: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800d1b03: lock cmpxchg qword ptr [rcx + r14], r13
    *(bytes<0>*)<sym> = v23364;
    *(bytes<0>*)<sym> = v23355;
    *(bytes<0>*)<sym> = v23364;
    *(bytes<0>*)<sym> = v23364;
    *(bytes<0>*)<sym> = v23364;
    *(uint8_t*)0x4fbccfc5f9515097 = t702;
    *(uint8_t*)0x4fbccfc5f9515096 = t703;
    *(uint8_t*)0x4fbccfc5f9515095 = t704;
    *(uint8_t*)0x4fbccfc5f9515094 = t705;
    *(uint8_t*)0x4fbccfc5f9515093 = t706;
    *(uint8_t*)0x4fbccfc5f9515092 = t707;
    *(uint8_t*)0x4fbccfc5f9515091 = t708;
    *(uint64_t*)0x4fbccfc5f9515090 = v23355;

    // 0x1800d1b0f: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef77 = t709;
    *(uint8_t*)0x7fff001fef76 = t710;
    *(uint8_t*)0x7fff001fef75 = t711;
    *(uint8_t*)0x7fff001fef74 = t712;
    *(uint8_t*)0x7fff001fef73 = t713;
    *(uint8_t*)0x7fff001fef72 = t714;
    *(uint8_t*)0x7fff001fef71 = t715;
    *(uint64_t*)0x7fff001fef70 = v23073;

    // 0x1800d1b14: mov qword ptr [rsp + 0x48], r9
    *(uint8_t*)0x7fff001fef7f = t716;
    *(uint8_t*)0x7fff001fef7e = t717;
    *(uint8_t*)0x7fff001fef7d = t718;
    *(uint8_t*)0x7fff001fef7c = t719;
    *(uint8_t*)0x7fff001fef7b = t720;
    *(uint8_t*)0x7fff001fef7a = t721;
    *(uint8_t*)0x7fff001fef79 = t722;
    *(uint64_t*)0x7fff001fef78 = v23249;

    // 0x1800d1b19: mov dword ptr [rsp + 0x24], edx
    *(uint8_t*)0x7fff001fef57 = t723;
    *(uint8_t*)0x7fff001fef56 = t724;
    *(uint8_t*)0x7fff001fef55 = t725;
    *(uint8_t*)0x7fff001fef54 = t726;
    *(uint32_t*)0x7fff001fef54 = t727;

    // 0x1800d1b4c: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fef6f = t728;
    *(uint8_t*)0x7fff001fef6e = t729;
    *(uint8_t*)0x7fff001fef6d = t730;
    *(uint8_t*)0x7fff001fef6c = t731;
    *(uint8_t*)0x7fff001fef6b = t732;
    *(uint8_t*)0x7fff001fef6a = t733;
    *(uint8_t*)0x7fff001fef69 = t734;
    *(uint64_t*)0x7fff001fef68 = v23436;

    // 0x1800d1b51: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0xf5d8666fad3b8607 = 0x87;
    *(uint8_t*)0xf5d8666fad3b8606 = 0x5f;
    *(uint8_t*)0xf5d8666fad3b8605 = 0x16;
    *(uint8_t*)0xf5d8666fad3b8604 = 0x1d;
    *(uint8_t*)0xf5d8666fad3b8603 = 0x7b;
    *(uint8_t*)0xf5d8666fad3b8602 = 0x1;
    *(uint8_t*)0xf5d8666fad3b8601 = 0x6f;
    *(uint64_t*)0xf5d8666fad3b8600 = v23444;

    // 0x1800d1b72: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fef67 = t735;
    *(uint8_t*)0x7fff001fef66 = t736;
    *(uint8_t*)0x7fff001fef65 = t737;
    *(uint8_t*)0x7fff001fef64 = t738;
    *(uint8_t*)0x7fff001fef63 = t739;
    *(uint8_t*)0x7fff001fef62 = t740;
    *(uint8_t*)0x7fff001fef61 = t741;
    *(uint64_t*)0x7fff001fef60 = v23476;

    // 0x1800d1b77: call 0x1802925d0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x80;
    *(uint8_t*)0x7fff001fef2a = 0xd;
    *(uint8_t*)0x7fff001fef29 = 0x1b;
    *(uint64_t*)0x7fff001fef28 = 0x1800d1b7c;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t742;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t743;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t744;

    // 0x180292889: test byte ptr [rip + 0x77944], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t245;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint128_t*)0x7fff001fefd0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint128_t*)0x7fff001fefe0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint128_t*)0x7fff001feff0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint8_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint128_t*)0x7fff001ff000 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint8_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint128_t*)0x7fff001ff010 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t745;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;
```
