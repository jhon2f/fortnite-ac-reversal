# Devirtualized pseudocode — chain driver_140436e04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436e04` |
| seed | `0x15b7bca0f8168353` |
| insns_emulated | `4000` |
| expected_insns | `4058` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14187dd35` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3577 |
| raw mem_writes | 3384 |
| stmts after lifting | 6961 |
| constant-only writes before fold | 4372 |
| constant-only writes after fold  | 4372 |
| byte-stores coalesced | 357 |
| stmts killed by DCE | 3567 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1c39f1f71cb2cf3e
   rdx = 0x1
   r12 = 0x7fff001feec8
   r13 = 0x0
   rsp = 0x7fff001fed78
   rip = 0x14187dd38
```

## CSE common sub-expressions

```
    t1 = (v5128 - v5130)
    t2 = (v5182 - v5186)
    t3 = (v5321 + v5196)
    t4 = (v5327 - v5178)
    t5 = (v5417 - v5419)
    t6 = (v5435 - v5419)
    t7 = (v5437 - v5429)
    t8 = (v5459 - v5433)
    t9 = (v5184 - v5130)
   t10 = (v5479 + v5461)
   t11 = (v5429 + v5445)
   t12 = (v7340 ^ v7336)
   t13 = (v7342 * v7336)
   t14 = (v7353 >> 0x3c)
   t15 = (v7362 >> 0x20)
   t16 = (v7364 >> (zext<64>(extract<7:0>(v7355)) & 0x3f))
   t17 = (v7371 ^ v7349)
   t18 = (v7413 * v7336)
   t19 = (v7426 ^ v7424)
   t20 = (v7428 * v7424)
   t21 = (v7439 >> 0x3c)
   t22 = (v7448 >> 0x20)
   t23 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
   t24 = (v7457 ^ v7435)
   t25 = (v7464 * v7424)
   t26 = (v7471 ^ v7420)
   t27 = (v7482 ^ v7475)
   t28 = (v7493 ^ v7491)
   t29 = (v7495 * v7491)
   t30 = (v7506 >> 0x3c)
   t31 = (v7515 >> 0x20)
   t32 = (v7517 >> (zext<64>(extract<7:0>(v7508)) & 0x3f))
   t33 = (v7524 ^ v7502)
   t34 = (v7531 * v7491)
   t35 = (v7538 ^ v7420)
   t36 = (v7551 ^ v7549)
   t37 = (v7553 * v7549)
   t38 = (v7564 >> 0x3c)
   t39 = (v7573 >> 0x20)
   t40 = (v7575 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
   t41 = (v7589 ^ v7542)
   t42 = (v7591 | v7484)
   t43 = (v7582 ^ v7560)
   t44 = (v7605 * v7549)
   t45 = (v7612 ^ v7420)
   t46 = (v7623 ^ v7616)
   t47 = (v7625 | v7598)
   t48 = concat(0x0, ((v7674 == 1) ? 0x1 : 0x0))
   t49 = (v7697 ^ v7695)
   t50 = (v7699 * v7695)
   t51 = (v7710 >> 0x3c)
   t52 = (v7719 >> 0x20)
   t53 = (v7721 >> (zext<64>(extract<7:0>(v7712)) & 0x3f))
   t54 = (v7728 ^ v7706)
   t55 = (v7759 * v7695)
   t56 = (v7766 ^ v7420)
   t57 = (v7788 - v7073)
   t58 = (v7822 + v7814)
   t59 = (v7920 * v7338)
   t60 = (v7926 * v7338)
   t61 = (v7922 + v7945)
   t62 = (v7967 - v7961)
   t63 = (v7934 + v7961)
   t64 = (v7338 - v7983)
   t65 = (v7999 + v7941)
   t66 = (v7928 + v7945)
   t67 = (v8015 - v7961)
   t68 = (v8119 + v8111)
   t69 = zext<?>(v8176)
   t70 = zext<?>(v8179)
   t71 = zext<?>(v8189)
   t72 = zext<?>(v8192)
   t73 = zext<?>(v8200)
   t74 = zext<?>(v8209)
   t75 = zext<?>(v8218)
   t76 = zext<?>(v8226)
   t77 = zext<?>(v8235)
   t78 = zext<?>(v8244)
   t79 = zext<?>(v8253)
   t80 = (v8261 >> 0x16)
   t81 = zext<?>(v8270)
   t82 = zext<?>(v8273)
   t83 = (v8281 >> 0x15)
   t84 = zext<?>(v8290)
   t85 = concat(0x0, (((~(v8307) & ~(v8311)) == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v8323)
   t87 = zext<?>(v8334)
   t88 = zext<?>(v8343)
   t89 = (v8344 << 0x16)
   t90 = (v8254 | v8354)
   t91 = zext<?>(v8368)
   t92 = zext<?>(v8376)
   t93 = (v8384 >> 0x2c)
   t94 = (v8393 >> 0x2b)
   t95 = zext<?>(v8402)
   t96 = zext<?>(v8417)
   t97 = concat(0x0, ((v8423 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v8427)
   t99 = concat(0x0, (((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v8452)
  t101 = zext<?>(v8460)
  t102 = zext<?>(v8476)
  t103 = zext<?>(v8485)
  t104 = (v8494 & v8361)
  t105 = zext<?>(v8503)
  t106 = (v8504 << 0x2c)
  t107 = (v8496 | v8512)
  t108 = (v8526 - v8519)
  t109 = -(v8519)
  t110 = (v8540 + v8519)
  t111 = (v8546 - v8540)
  t112 = (v8538 - v8540)
  t113 = zext<?>(v9149)
  t114 = (v9254 - v9256)
  t115 = (v9266 + v9256)
  t116 = (v9147 + v9557)
  t117 = (v9559 + v9417)
  t118 = (v9726 - v9094)
  t119 = (v9998 + v7770)
  t120 = (v10036 + v10028)
  t121 = (v12685 - v12689)
  t122 = (v12824 + v12699)
  t123 = (v12830 - v12681)
  t124 = (v12877 + v12881)
  t125 = (v12869 - v12881)
  t126 = (v12920 - v12922)
  t127 = (v12938 - v12922)
  t128 = (v12940 - v12932)
  t129 = (v12932 + v12948)
  t130 = (v14843 ^ v14839)
  t131 = (v14845 * v14839)
  t132 = (v14856 >> 0x3c)
  t133 = (v14865 >> 0x20)
  t134 = (v14867 >> (zext<64>(extract<7:0>(v14858)) & 0x3f))
  t135 = (v14874 ^ v14852)
  t136 = (v14916 * v14839)
  t137 = (v14929 ^ v14927)
  t138 = (v14931 * v14927)
  t139 = (v14942 >> 0x3c)
  t140 = (v14951 >> 0x20)
  t141 = (v14953 >> (zext<64>(extract<7:0>(v14944)) & 0x3f))
  t142 = (v14960 ^ v14938)
  t143 = (v14967 * v14927)
  t144 = (v14974 ^ v14923)
  t145 = (v14985 ^ v14978)
  t146 = (v14996 ^ v14994)
  t147 = (v14998 * v14994)
  t148 = (v15009 >> 0x3c)
  t149 = (v15018 >> 0x20)
  t150 = (v15020 >> (zext<64>(extract<7:0>(v15011)) & 0x3f))
  t151 = (v15027 ^ v15005)
  t152 = (v15034 * v14994)
  t153 = (v15041 ^ v14923)
  t154 = (v15054 ^ v15052)
  t155 = (v15056 * v15052)
  t156 = (v15067 >> 0x3c)
  t157 = (v15076 >> 0x20)
  t158 = (v15078 >> (zext<64>(extract<7:0>(v15069)) & 0x3f))
  t159 = (v15092 ^ v15045)
  t160 = (v15094 | v14987)
  t161 = (v15085 ^ v15063)
  t162 = (v15108 * v15052)
  t163 = (v15115 ^ v14923)
  t164 = (v15126 ^ v15119)
  t165 = (v15128 | v15101)
  t166 = concat(0x0, ((v15177 == 1) ? 0x1 : 0x0))
  t167 = (v15200 ^ v15198)
  t168 = (v15202 * v15198)
  t169 = (v15213 >> 0x3c)
  t170 = (v15222 >> 0x20)
  t171 = (v15224 >> (zext<64>(extract<7:0>(v15215)) & 0x3f))
  t172 = (v15231 ^ v15209)
  t173 = (v15262 * v15198)
  t174 = (v15269 ^ v14923)
  t175 = (v15291 - v14576)
  t176 = (v15293 - v14594)
  t177 = (v15325 + v15317)
  t178 = (v15423 * v14841)
  t179 = (v15429 * v14841)
  t180 = (v15425 + v15448)
  t181 = (v15470 - v15464)
  t182 = (v15437 + v15464)
  t183 = (v14841 - v15486)
  t184 = (v15494 - v15482)
  t185 = (v15502 + v15444)
  t186 = (v15431 + v15448)
  t187 = (v15518 - v15464)
  t188 = (v15526 - v15482)
  t189 = (v15486 + v15482)
  t190 = (v15534 - v15552)
  t191 = (v15510 - v15552)
  t192 = (v15542 + v15552)
  t193 = (v15564 - v15602)
  t194 = (v15572 + v15602)
  t195 = (v15622 + v15614)
  t196 = zext<?>(v15679)
  t197 = zext<?>(v15682)
  t198 = zext<?>(v15692)
  t199 = zext<?>(v15695)
  t200 = zext<?>(v15703)
  t201 = zext<?>(v15712)
  t202 = zext<?>(v15721)
  t203 = zext<?>(v15729)
  t204 = zext<?>(v15738)
  t205 = zext<?>(v15747)
  t206 = zext<?>(v15756)
  t207 = (v15764 >> 0x16)
  t208 = zext<?>(v15773)
  t209 = zext<?>(v15776)
  t210 = (v15784 >> 0x15)
  t211 = zext<?>(v15793)
  t212 = concat(0x0, (((~(v15810) & ~(v15814)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v15826)
  t214 = zext<?>(v15837)
  t215 = zext<?>(v15846)
  t216 = (v15847 << 0x16)
  t217 = (v15757 | v15857)
  t218 = zext<?>(v15871)
  t219 = zext<?>(v15879)
  t220 = (v15887 >> 0x2c)
  t221 = (v15896 >> 0x2b)
  t222 = zext<?>(v15905)
  t223 = zext<?>(v15920)
  t224 = concat(0x0, ((v15926 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v15930)
  t226 = concat(0x0, (((~(v15947) & ~(v15951)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v15955)
  t228 = zext<?>(v15963)
  t229 = zext<?>(v15979)
  t230 = zext<?>(v15988)
  t231 = (v15997 & v15864)
  t232 = zext<?>(v16006)
  t233 = (v16007 << 0x2c)
  t234 = (v15999 | v16015)
  t235 = (v16029 - v16022)
  t236 = -(v16022)
  t237 = (v16043 + v16022)
  t238 = (v16049 - v16043)
  t239 = (v16041 - v16043)
  t240 = (v16057 + v16075)
  t241 = (v16067 - v16075)
  t242 = (v16151 + v16079)
  t243 = (v17228 - v16597)
  t244 = (v17236 + v17264)
  t245 = -(v17264)
  t246 = (v17284 + v17268)
  t247 = (v17500 + v15273)
  t248 = (v17538 + v17530)
  t249 = zext<?>(v17860)
  t250 = zext<?>(v18011)
  t251 = zext<?>(v18072)
  t252 = zext<?>(v18103)
  t253 = zext<?>(v18134)
  t254 = zext<?>(v18465)
  t255 = zext<?>(v18556)
  t256 = (v18697 - v18695)
  t257 = (v19154 - v18695)
  t258 = (v19156 - v19088)
  t259 = (v19088 + v18695)
  t260 = (v20284 - v20286)
  t261 = (v20421 - v20286)
  t262 = (v20464 - v20466)
  t263 = (v20480 - v20466)
  t264 = (v21343 ^ v21339)
  t265 = (v21345 * v21339)
  t266 = (v21356 >> 0x3c)
  t267 = (v21365 >> 0x20)
  t268 = (v21367 >> (zext<64>(extract<7:0>(v21358)) & 0x3f))
  t269 = (v21383 ^ v21381)
  t270 = (v21385 * v21381)
  t271 = (v21396 >> 0x3c)
  t272 = (v21405 >> 0x20)
  t273 = (v21407 >> (zext<64>(extract<7:0>(v21398)) & 0x3f))
  t274 = (v21374 ^ v21352)
  t275 = (v21421 * v21339)
  t276 = (v21414 ^ v21392)
  t277 = (v21432 * v21381)
  t278 = (v21428 ^ v21439)
  t279 = (v21450 ^ v21443)
  t280 = (v21461 ^ v21459)
  t281 = (v21463 * v21459)
  t282 = (v21474 >> 0x3c)
  t283 = (v21483 >> 0x20)
  t284 = (v21485 >> (zext<64>(extract<7:0>(v21476)) & 0x3f))
  t285 = (v21492 ^ v21470)
  t286 = (v21499 * v21459)
  t287 = (v21506 ^ v21439)
  t288 = (v21517 ^ v21510)
  t289 = (v21519 | v21452)
  t290 = concat(extract<63:8>(v21452), ((v21553 == 1) ? 0x1 : 0x0))
  t291 = (v21559 ^ v21557)
  t292 = (v21561 * v21557)
  t293 = (v21572 >> 0x3c)
  t294 = (v21581 >> 0x20)
  t295 = (v21583 >> (zext<64>(extract<7:0>(v21574)) & 0x3f))
  t296 = (v21590 ^ v21568)
  t297 = (v21608 * v21557)
  t298 = concat(0x0, (0x1 & ((v21553 == 1) ? 0x1 : 0x0)))
  t299 = (v21615 ^ v21439)
  t300 = concat(0x0, ((v21648 == 1) ? 0x1 : 0x0))
  t301 = (v21656 ^ v21654)
  t302 = (v21658 * v21654)
  t303 = (v21669 >> 0x3c)
  t304 = (v21678 >> 0x20)
  t305 = (v21680 >> (zext<64>(extract<7:0>(v21671)) & 0x3f))
  t306 = zext<?>(v21695)
  t307 = zext<?>(v21698)
  t308 = (v21687 ^ v21665)
  t309 = (v21708 * v21654)
  t310 = (v21715 ^ v21439)
  t311 = (v21719 - v21282)
  t312 = (v21746 ^ v21742)
  t313 = (v21748 * v21742)
  t314 = (v21759 >> 0x3c)
  t315 = (v21768 >> 0x20)
  t316 = (v21770 >> (zext<64>(extract<7:0>(v21761)) & 0x3f))
  t317 = (v21784 + v21734)
  t318 = (v21777 ^ v21755)
  t319 = (v21794 * v21742)
  t320 = (v21807 ^ v21805)
  t321 = (v21809 * v21805)
  t322 = (v21820 >> 0x3c)
  t323 = (v21829 >> 0x20)
  t324 = (v21831 >> (zext<64>(extract<7:0>(v21822)) & 0x3f))
  t325 = (v21838 ^ v21816)
  t326 = (v21845 * v21805)
  t327 = (v21801 ^ v21852)
  t328 = (v21863 ^ v21856)
  t329 = (v21874 ^ v21872)
  t330 = (v21876 * v21872)
  t331 = (v21887 >> 0x3c)
  t332 = (v21896 >> 0x20)
  t333 = (v21898 >> (zext<64>(extract<7:0>(v21889)) & 0x3f))
  t334 = (v21905 ^ v21883)
  t335 = (v21912 * v21872)
  t336 = (v21919 ^ v21852)
  t337 = (v21932 ^ v21930)
  t338 = (v21936 * v21930)
  t339 = (v21947 >> 0x3c)
  t340 = (v21956 >> 0x20)
  t341 = (v21958 >> (zext<64>(extract<7:0>(v21949)) & 0x3f))
  t342 = (v21972 ^ v21923)
  t343 = (v21974 | v21865)
  t344 = (v21965 ^ v21943)
  t345 = (v21988 * v21930)
  t346 = (v21995 ^ v21852)
  t347 = (v22006 ^ v21999)
  t348 = (v21786 * v21706)
  t349 = (v22030 + v21282)
  t350 = (v22040 - v22032)
  t351 = (v22008 | v21981)
  t352 = concat(0x0, ((v22061 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v22067)
  t354 = (v22075 ^ v22077)
  t355 = (v22079 * v22077)
  t356 = (v22090 >> 0x3c)
  t357 = (v22099 >> 0x20)
  t358 = (v22101 >> (zext<64>(extract<7:0>(v22092)) & 0x3f))
  t359 = (v22108 ^ v22086)
  t360 = (v22115 * v22077)
  t361 = (v22122 ^ v21852)
  t362 = (v22126 - v21282)
  t363 = (v22141 - v22015)
  t364 = (v22149 - v22052)
  t365 = (v22165 + v22157)
  t366 = (v22032 + v19197)
  t367 = (v22175 + v22052)
  t368 = (v22191 + v22183)
  t369 = (v22167 * v22068)
  t370 = (v22193 + v22201)
  t371 = (v22562 * v22558)
  t372 = (v22564 - v22551)
  t373 = (v22576 + v22551)
  t374 = (v22588 - v22580)
  t375 = (v22590 + 0xffffffffffffffa0)
  t376 = (v22606 + v22580)
  t377 = (v22871 | v22050)
  t378 = (v22867 - v22652)
  t379 = (v22560 - v22652)
  t380 = (v22918 | v21706)
  t381 = (v22910 * v22944)
  t382 = (v22951 + v22902)
  t383 = (v22989 & v22991)
  t384 = (v22993 + v22993)
  t385 = (v22991 + v23008)
  t386 = (v23010 - v23000)
  t387 = (v23012 & v23022)
  t388 = (v23031 >> 0x27)
  t389 = (v23040 >> 0x26)
  t390 = zext<?>(v23049)
  t391 = zext<?>(v23065)
  t392 = (v23014 & v23022)
  t393 = zext<?>(v23089)
  t394 = zext<?>(v23098)
  t395 = (v23099 << 0x27)
  t396 = (v23107 | v23074)
  t397 = (v23141 | v22873)
  t398 = -(v22991)
  t399 = (v23164 * v23155)
  t400 = (v23172 + v22991)
  t401 = (v23186 - v23114)
  t402 = (v23188 * v23155)
  t403 = (v23196 + v23114)
  t404 = (v23235 | v22944)
  t405 = (v23553 * v23155)
  t406 = (v23561 + v23549)
  t407 = -(v23584)
  t408 = (v23588 * v23596)
  t409 = (v23598 + v23584)
  t410 = -(v23623)
  t411 = (v23625 * v23155)
  t412 = (v23637 + v23623)
  t413 = extract<63:56>(v2048)
  t414 = extract<55:48>(v2048)
  t415 = extract<47:40>(v2048)
  t416 = extract<39:32>(v2048)
  t417 = extract<31:24>(v2048)
  t418 = extract<23:16>(v2048)
  t419 = extract<15:8>(v2048)
  t420 = extract<63:56>(v2050)
  t421 = extract<55:48>(v2050)
  t422 = extract<47:40>(v2050)
  t423 = extract<39:32>(v2050)
  t424 = extract<31:24>(v2050)
  t425 = extract<23:16>(v2050)
  t426 = extract<15:8>(v2050)
  t427 = extract<63:56>(v2054)
  t428 = extract<55:48>(v2054)
  t429 = extract<47:40>(v2054)
  t430 = extract<39:32>(v2054)
  t431 = extract<31:24>(v2054)
  t432 = extract<23:16>(v2054)
  t433 = extract<15:8>(v2054)
  t434 = extract<63:56>(v2058)
  t435 = extract<55:48>(v2058)
  t436 = extract<47:40>(v2058)
  t437 = extract<39:32>(v2058)
  t438 = extract<31:24>(v2058)
  t439 = extract<23:16>(v2058)
  t440 = extract<15:8>(v2058)
  t441 = extract<63:56>(v2056)
  t442 = extract<55:48>(v2056)
  t443 = extract<47:40>(v2056)
  t444 = extract<39:32>(v2056)
  t445 = extract<31:24>(v2056)
  t446 = extract<23:16>(v2056)
  t447 = extract<15:8>(v2056)
  t448 = extract<63:56>(v2051)
  t449 = extract<55:48>(v2051)
  t450 = extract<47:40>(v2051)
  t451 = extract<39:32>(v2051)
  t452 = extract<31:24>(v2051)
  t453 = extract<23:16>(v2051)
  t454 = extract<15:8>(v2051)
  t455 = extract<63:56>(v2053)
  t456 = extract<55:48>(v2053)
  t457 = extract<47:40>(v2053)
  t458 = extract<39:32>(v2053)
  t459 = extract<31:24>(v2053)
  t460 = extract<23:16>(v2053)
  t461 = extract<15:8>(v2053)
  t462 = extract<63:56>(v2055)
  t463 = extract<55:48>(v2055)
  t464 = extract<47:40>(v2055)
  t465 = extract<39:32>(v2055)
  t466 = extract<31:24>(v2055)
  t467 = extract<23:16>(v2055)
  t468 = extract<15:8>(v2055)
  t469 = extract<63:56>(v2057)
  t470 = extract<55:48>(v2057)
  t471 = extract<47:40>(v2057)
  t472 = extract<39:32>(v2057)
  t473 = extract<31:24>(v2057)
  t474 = extract<23:16>(v2057)
  t475 = extract<15:8>(v2057)
  t476 = extract<63:56>(v2403)
  t477 = extract<55:48>(v2403)
  t478 = extract<47:40>(v2403)
  t479 = extract<39:32>(v2403)
  t480 = extract<31:24>(v2403)
  t481 = extract<23:16>(v2403)
  t482 = extract<15:8>(v2403)
  t483 = extract<63:56>(v2059)
  t484 = extract<55:48>(v2059)
  t485 = extract<47:40>(v2059)
  t486 = extract<39:32>(v2059)
  t487 = extract<31:24>(v2059)
  t488 = extract<23:16>(v2059)
  t489 = extract<15:8>(v2059)
  t490 = extract<63:56>(v2049)
  t491 = extract<55:48>(v2049)
  t492 = extract<47:40>(v2049)
  t493 = extract<39:32>(v2049)
  t494 = extract<31:24>(v2049)
  t495 = extract<23:16>(v2049)
  t496 = extract<15:8>(v2049)
  t497 = extract<63:56>(v3775)
  t498 = extract<55:48>(v3775)
  t499 = extract<47:40>(v3775)
  t500 = extract<39:32>(v3775)
  t501 = extract<31:24>(v3775)
  t502 = extract<23:16>(v3775)
  t503 = extract<15:8>(v3775)
  t504 = extract<63:56>(v3788)
  t505 = extract<55:48>(v3788)
  t506 = extract<47:40>(v3788)
  t507 = extract<39:32>(v3788)
  t508 = extract<31:24>(v3788)
  t509 = extract<23:16>(v3788)
  t510 = extract<15:8>(v3788)
  t511 = extract<63:56>(v3801)
  t512 = extract<55:48>(v3801)
  t513 = extract<47:40>(v3801)
  t514 = extract<39:32>(v3801)
  t515 = extract<31:24>(v3801)
  t516 = extract<23:16>(v3801)
  t517 = extract<15:8>(v3801)
  t518 = extract<63:56>(v3814)
  t519 = extract<55:48>(v3814)
  t520 = extract<47:40>(v3814)
  t521 = extract<39:32>(v3814)
  t522 = extract<31:24>(v3814)
  t523 = extract<23:16>(v3814)
  t524 = extract<15:8>(v3814)
  t525 = extract<63:56>(v3840)
  t526 = extract<55:48>(v3840)
  t527 = extract<47:40>(v3840)
  t528 = extract<39:32>(v3840)
  t529 = extract<31:24>(v3840)
  t530 = extract<23:16>(v3840)
  t531 = extract<15:8>(v3840)
  t532 = extract<63:56>(v3853)
  t533 = extract<55:48>(v3853)
  t534 = extract<47:40>(v3853)
  t535 = extract<39:32>(v3853)
  t536 = extract<31:24>(v3853)
  t537 = extract<23:16>(v3853)
  t538 = extract<15:8>(v3853)
  t539 = extract<63:56>(v3866)
  t540 = extract<55:48>(v3866)
  t541 = extract<47:40>(v3866)
  t542 = extract<39:32>(v3866)
  t543 = extract<31:24>(v3866)
  t544 = extract<23:16>(v3866)
  t545 = extract<15:8>(v3866)
  t546 = extract<63:56>(v3879)
  t547 = extract<55:48>(v3879)
  t548 = extract<47:40>(v3879)
  t549 = extract<39:32>(v3879)
  t550 = extract<31:24>(v3879)
  t551 = extract<23:16>(v3879)
  t552 = extract<15:8>(v3879)
  t553 = extract<63:56>(v3892)
  t554 = extract<55:48>(v3892)
  t555 = extract<47:40>(v3892)
  t556 = extract<39:32>(v3892)
  t557 = extract<31:24>(v3892)
  t558 = extract<23:16>(v3892)
  t559 = extract<15:8>(v3892)
  t560 = extract<63:56>(v5196)
  t561 = extract<55:48>(v5196)
  t562 = extract<47:40>(v5196)
  t563 = extract<39:32>(v5196)
  t564 = extract<31:24>(v5196)
  t565 = extract<23:16>(v5196)
  t566 = extract<15:8>(v5196)
  t567 = extract<63:56>(v7770)
  t568 = extract<55:48>(v7770)
  t569 = extract<47:40>(v7770)
  t570 = extract<39:32>(v7770)
  t571 = extract<31:24>(v7770)
  t572 = extract<23:16>(v7770)
  t573 = extract<15:8>(v7770)
  t574 = extract<63:56>(v8153)
  t575 = extract<55:48>(v8153)
  t576 = extract<47:40>(v8153)
  t577 = extract<39:32>(v8153)
  t578 = extract<31:24>(v8153)
  t579 = extract<23:16>(v8153)
  t580 = extract<15:8>(v8153)
  t581 = extract<31:0>(v8174)
  t582 = (v8176 & 0x3fffff)
  t583 = (v8189 & 0x55d2)
  t584 = (v8192 + v8192)
  t585 = (0x55d2 + extract<31:0>(v8174))
  t586 = (v8209 & 0x3fffff)
  t587 = -(v8200)
  t588 = (v8226 + extract<31:0>(v8174))
  t589 = (v8235 + 0x55d2)
  t590 = (v8244 & 0x3fffff)
  t591 = extract<31:0>(v8263)
  t592 = (v8270 & 0x3fffff)
  t593 = (extract<31:0>(v8283) & 0xa1c40)
  t594 = (v8253 - v8218)
  t595 = (v8218 - v8179)
  t596 = ((extract<31:0>(v8263) + 0x50e20) + zext<?>(v8317))
  t597 = (v8323 - v8290)
  t598 = (v8334 - extract<31:0>(v8313))
  t599 = (v8343 & 0x3fffff)
  t600 = (v8323 & 0x3fffff)
  t601 = (extract<31:0>(v8395) & 0x859a4)
  t602 = (v8290 | extract<31:0>(v8313))
  t603 = (extract<31:0>(v8425) & extract<31:0>(v8313))
  t604 = (v8368 - v8376)
  t605 = (extract<31:0>(v8450) | v8427)
  t606 = (v8452 | v8402)
  t607 = (v8376 - v8273)
  t608 = (extract<31:0>(v8386) + zext<?>(v8470))
  t609 = (v8476 - v8460)
  t610 = (v8485 + 0x42cd2)
  t611 = extract<63:56>(v8831)
  t612 = extract<55:48>(v8831)
  t613 = extract<47:40>(v8831)
  t614 = extract<39:32>(v8831)
  t615 = extract<31:24>(v8831)
  t616 = extract<23:16>(v8831)
  t617 = extract<15:8>(v8831)
  t618 = extract<63:56>(v8660)
  t619 = extract<55:48>(v8660)
  t620 = extract<47:40>(v8660)
  t621 = extract<39:32>(v8660)
  t622 = extract<31:24>(v8660)
  t623 = extract<23:16>(v8660)
  t624 = extract<15:8>(v8660)
  t625 = extract<63:56>(v8740)
  t626 = extract<55:48>(v8740)
  t627 = extract<47:40>(v8740)
  t628 = extract<39:32>(v8740)
  t629 = extract<31:24>(v8740)
  t630 = extract<23:16>(v8740)
  t631 = extract<15:8>(v8740)
  t632 = extract<63:56>(v8764)
  t633 = extract<55:48>(v8764)
  t634 = extract<47:40>(v8764)
  t635 = extract<39:32>(v8764)
  t636 = extract<31:24>(v8764)
  t637 = extract<23:16>(v8764)
  t638 = extract<15:8>(v8764)
  t639 = extract<63:56>(v9042)
  t640 = extract<55:48>(v9042)
  t641 = extract<47:40>(v9042)
  t642 = extract<39:32>(v9042)
  t643 = extract<31:24>(v9042)
  t644 = extract<23:16>(v9042)
  t645 = extract<15:8>(v9042)
  t646 = extract<63:56>(v9075)
  t647 = extract<55:48>(v9075)
  t648 = extract<47:40>(v9075)
  t649 = extract<39:32>(v9075)
  t650 = extract<31:24>(v9075)
  t651 = extract<23:16>(v9075)
  t652 = extract<15:8>(v9075)
  t653 = (extract<31:0>(v9147) * 0x7ec08395)
  t654 = extract<63:56>(v9235)
  t655 = extract<55:48>(v9235)
  t656 = extract<47:40>(v9235)
  t657 = extract<39:32>(v9235)
  t658 = extract<31:24>(v9235)
  t659 = extract<23:16>(v9235)
  t660 = extract<15:8>(v9235)
  t661 = extract<63:56>(v9278)
  t662 = extract<55:48>(v9278)
  t663 = extract<47:40>(v9278)
  t664 = extract<39:32>(v9278)
  t665 = extract<31:24>(v9278)
  t666 = extract<23:16>(v9278)
  t667 = extract<15:8>(v9278)
  t668 = extract<63:56>(v9786)
  t669 = extract<55:48>(v9786)
  t670 = extract<47:40>(v9786)
  t671 = extract<39:32>(v9786)
  t672 = extract<31:24>(v9786)
  t673 = extract<23:16>(v9786)
  t674 = extract<15:8>(v9786)
  t675 = extract<63:56>(v10268)
  t676 = extract<55:48>(v10268)
  t677 = extract<47:40>(v10268)
  t678 = extract<39:32>(v10268)
  t679 = extract<31:24>(v10268)
  t680 = extract<23:16>(v10268)
  t681 = extract<15:8>(v10268)
  t682 = extract<63:56>(v11278)
  t683 = extract<55:48>(v11278)
  t684 = extract<47:40>(v11278)
  t685 = extract<39:32>(v11278)
  t686 = extract<31:24>(v11278)
  t687 = extract<23:16>(v11278)
  t688 = extract<15:8>(v11278)
  t689 = extract<63:56>(v11291)
  t690 = extract<55:48>(v11291)
  t691 = extract<47:40>(v11291)
  t692 = extract<39:32>(v11291)
  t693 = extract<31:24>(v11291)
  t694 = extract<23:16>(v11291)
  t695 = extract<15:8>(v11291)
  t696 = extract<63:56>(v11304)
  t697 = extract<55:48>(v11304)
  t698 = extract<47:40>(v11304)
  t699 = extract<39:32>(v11304)
  t700 = extract<31:24>(v11304)
  t701 = extract<23:16>(v11304)
  t702 = extract<15:8>(v11304)
  t703 = extract<63:56>(v11317)
  t704 = extract<55:48>(v11317)
  t705 = extract<47:40>(v11317)
  t706 = extract<39:32>(v11317)
  t707 = extract<31:24>(v11317)
  t708 = extract<23:16>(v11317)
  t709 = extract<15:8>(v11317)
  t710 = extract<63:56>(v11343)
  t711 = extract<55:48>(v11343)
  t712 = extract<47:40>(v11343)
  t713 = extract<39:32>(v11343)
  t714 = extract<31:24>(v11343)
  t715 = extract<23:16>(v11343)
  t716 = extract<15:8>(v11343)
  t717 = extract<63:56>(v11356)
  t718 = extract<55:48>(v11356)
  t719 = extract<47:40>(v11356)
  t720 = extract<39:32>(v11356)
  t721 = extract<31:24>(v11356)
  t722 = extract<23:16>(v11356)
  t723 = extract<15:8>(v11356)
  t724 = extract<63:56>(v11369)
  t725 = extract<55:48>(v11369)
  t726 = extract<47:40>(v11369)
  t727 = extract<39:32>(v11369)
  t728 = extract<31:24>(v11369)
  t729 = extract<23:16>(v11369)
  t730 = extract<15:8>(v11369)
  t731 = extract<63:56>(v11395)
  t732 = extract<55:48>(v11395)
  t733 = extract<47:40>(v11395)
  t734 = extract<39:32>(v11395)
  t735 = extract<31:24>(v11395)
  t736 = extract<23:16>(v11395)
  t737 = extract<15:8>(v11395)
  t738 = extract<63:56>(v12699)
  t739 = extract<55:48>(v12699)
  t740 = extract<47:40>(v12699)
  t741 = extract<39:32>(v12699)
  t742 = extract<31:24>(v12699)
  t743 = extract<23:16>(v12699)
  t744 = extract<15:8>(v12699)
  t745 = extract<63:56>(v15273)
  t746 = extract<55:48>(v15273)
  t747 = extract<47:40>(v15273)
  t748 = extract<39:32>(v15273)
  t749 = extract<31:24>(v15273)
  t750 = extract<23:16>(v15273)
  t751 = extract<15:8>(v15273)
  t752 = extract<63:56>(v15656)
  t753 = extract<55:48>(v15656)
  t754 = extract<47:40>(v15656)
  t755 = extract<39:32>(v15656)
  t756 = extract<31:24>(v15656)
  t757 = extract<23:16>(v15656)
  t758 = extract<15:8>(v15656)
  t759 = extract<31:0>(v15677)
  t760 = (v15679 & 0x3fffff)
  t761 = (v15692 & 0x55d2)
  t762 = (v15695 + v15695)
  t763 = (0x55d2 + extract<31:0>(v15677))
  t764 = (v15712 & 0x3fffff)
  t765 = -(v15703)
  t766 = (v15729 + extract<31:0>(v15677))
  t767 = (v15738 + 0x55d2)
  t768 = (v15747 & 0x3fffff)
  t769 = extract<31:0>(v15766)
  t770 = (v15773 & 0x3fffff)
  t771 = (extract<31:0>(v15786) & 0xa1c40)
  t772 = (v15756 - v15721)
  t773 = (v15721 - v15682)
  t774 = ((extract<31:0>(v15766) + 0x50e20) + zext<?>(v15820))
  t775 = (v15826 - v15793)
  t776 = (v15837 - extract<31:0>(v15816))
  t777 = (v15846 & 0x3fffff)
  t778 = (v15826 & 0x3fffff)
  t779 = (extract<31:0>(v15898) & 0x859a4)
  t780 = (v15793 | extract<31:0>(v15816))
  t781 = (extract<31:0>(v15928) & extract<31:0>(v15816))
  t782 = (v15871 - v15879)
  t783 = (extract<31:0>(v15953) | v15930)
  t784 = (v15955 | v15905)
  t785 = (v15879 - v15776)
  t786 = (extract<31:0>(v15889) + zext<?>(v15973))
  t787 = (v15979 - v15963)
  t788 = (v15988 + 0x42cd2)
  t789 = extract<63:56>(v16334)
  t790 = extract<55:48>(v16334)
  t791 = extract<47:40>(v16334)
  t792 = extract<39:32>(v16334)
  t793 = extract<31:24>(v16334)
  t794 = extract<23:16>(v16334)
  t795 = extract<15:8>(v16334)
  t796 = extract<63:56>(v16163)
  t797 = extract<55:48>(v16163)
  t798 = extract<47:40>(v16163)
  t799 = extract<39:32>(v16163)
  t800 = extract<31:24>(v16163)
  t801 = extract<23:16>(v16163)
  t802 = extract<15:8>(v16163)
  t803 = extract<63:56>(v16545)
  t804 = extract<55:48>(v16545)
  t805 = extract<47:40>(v16545)
  t806 = extract<39:32>(v16545)
  t807 = extract<31:24>(v16545)
  t808 = extract<23:16>(v16545)
  t809 = extract<15:8>(v16545)
  t810 = extract<63:56>(v16578)
  t811 = extract<55:48>(v16578)
  t812 = extract<47:40>(v16578)
  t813 = extract<39:32>(v16578)
  t814 = extract<31:24>(v16578)
  t815 = extract<23:16>(v16578)
  t816 = extract<15:8>(v16578)
  t817 = extract<63:56>(v16737)
  t818 = extract<55:48>(v16737)
  t819 = extract<47:40>(v16737)
  t820 = extract<39:32>(v16737)
  t821 = extract<31:24>(v16737)
  t822 = extract<23:16>(v16737)
  t823 = extract<15:8>(v16737)
  t824 = extract<63:56>(v17288)
  t825 = extract<55:48>(v17288)
  t826 = extract<47:40>(v17288)
  t827 = extract<39:32>(v17288)
  t828 = extract<31:24>(v17288)
  t829 = extract<23:16>(v17288)
  t830 = extract<15:8>(v17288)
  t831 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v17297, v17298, v17299, v17300, v17301, v17302, v17303, v17304)
  t832 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t833 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v16746, v16747, v16748, v16749, v16750, v16751, v16752, v16753)
  t834 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v16723, v16724, v16725, v16726, v16727, v16728, v16729, v16730)
  t835 = concat(v16554, v16555, v16556, v16557, v16558, v16559, v16560, v16561, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t836 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v16348, v16349, v16350, v16351, v16352, v16353, v16354, v16355)
  t837 = concat(v16337, v16338, v16339, v16340, v16341, v16342, v16343, v16344, v16324, v16325, v16326, v16327, v16328, v16329, v16330, v16331)
  t838 = extract<63:56>(v17770)
  t839 = extract<55:48>(v17770)
  t840 = extract<47:40>(v17770)
  t841 = extract<39:32>(v17770)
  t842 = extract<31:24>(v17770)
  t843 = extract<23:16>(v17770)
  t844 = extract<15:8>(v17770)
  t845 = extract<63:56>(v18695)
  t846 = extract<55:48>(v18695)
  t847 = extract<47:40>(v18695)
  t848 = extract<39:32>(v18695)
  t849 = extract<31:24>(v18695)
  t850 = extract<23:16>(v18695)
  t851 = extract<15:8>(v18695)
  t852 = extract<63:56>(v19210)
  t853 = extract<55:48>(v19210)
  t854 = extract<47:40>(v19210)
  t855 = extract<39:32>(v19210)
  t856 = extract<31:24>(v19210)
  t857 = extract<23:16>(v19210)
  t858 = extract<15:8>(v19210)
  t859 = extract<63:56>(v19223)
  t860 = extract<55:48>(v19223)
  t861 = extract<47:40>(v19223)
  t862 = extract<39:32>(v19223)
  t863 = extract<31:24>(v19223)
  t864 = extract<23:16>(v19223)
  t865 = extract<15:8>(v19223)
  t866 = extract<63:56>(v19288)
  t867 = extract<55:48>(v19288)
  t868 = extract<47:40>(v19288)
  t869 = extract<39:32>(v19288)
  t870 = extract<31:24>(v19288)
  t871 = extract<23:16>(v19288)
  t872 = extract<15:8>(v19288)
  t873 = extract<63:56>(v19327)
  t874 = extract<55:48>(v19327)
  t875 = extract<47:40>(v19327)
  t876 = extract<39:32>(v19327)
  t877 = extract<31:24>(v19327)
  t878 = extract<23:16>(v19327)
  t879 = extract<15:8>(v19327)
  t880 = extract<63:56>(v19180)
  t881 = extract<55:48>(v19180)
  t882 = extract<47:40>(v19180)
  t883 = extract<39:32>(v19180)
  t884 = extract<31:24>(v19180)
  t885 = extract<23:16>(v19180)
  t886 = extract<15:8>(v19180)
  t887 = extract<63:56>(v20500)
  t888 = extract<55:48>(v20500)
  t889 = extract<47:40>(v20500)
  t890 = extract<39:32>(v20500)
  t891 = extract<31:24>(v20500)
  t892 = extract<23:16>(v20500)
  t893 = extract<15:8>(v20500)
  t894 = extract<63:56>(v20921)
  t895 = extract<55:48>(v20921)
  t896 = extract<47:40>(v20921)
  t897 = extract<39:32>(v20921)
  t898 = extract<31:24>(v20921)
  t899 = extract<23:16>(v20921)
  t900 = extract<15:8>(v20921)
  t901 = (v21626 - v21633)
  t902 = (0x1 & ((v21553 == 1) ? 0x1 : 0x0))
  t903 = zext<?>(v21694)
  t904 = (extract<31:0>(v21652) & v21695)
  t905 = (extract<31:0>(v22065) & 0x1)
  t906 = extract<63:56>(v22205)
  t907 = extract<55:48>(v22205)
  t908 = extract<47:40>(v22205)
  t909 = extract<39:32>(v22205)
  t910 = extract<31:24>(v22205)
  t911 = extract<23:16>(v22205)
  t912 = extract<15:8>(v22205)
  t913 = extract<63:56>(v22873)
  t914 = extract<55:48>(v22873)
  t915 = extract<47:40>(v22873)
  t916 = extract<39:32>(v22873)
  t917 = extract<31:24>(v22873)
  t918 = extract<23:16>(v22873)
  t919 = extract<15:8>(v22873)
  t920 = extract<63:56>(v21706)
  t921 = extract<55:48>(v21706)
  t922 = extract<47:40>(v21706)
  t923 = extract<39:32>(v21706)
  t924 = extract<31:24>(v21698)
  t925 = extract<23:16>(v21698)
  t926 = extract<15:8>(v21698)
  t927 = extract<63:56>(v22965)
  t928 = extract<55:48>(v22965)
  t929 = extract<47:40>(v22965)
  t930 = extract<39:32>(v22965)
  t931 = extract<31:24>(v22965)
  t932 = extract<23:16>(v22965)
  t933 = extract<15:8>(v22965)
  t934 = extract<63:56>(v22955)
  t935 = extract<55:48>(v22955)
  t936 = extract<47:40>(v22955)
  t937 = extract<39:32>(v22955)
  t938 = extract<31:24>(v22955)
  t939 = extract<23:16>(v22955)
  t940 = extract<15:8>(v22955)
  t941 = (extract<31:0>(v23042) & 0xc9c3cd)
  t942 = (v23024 - v23008)
  t943 = (extract<31:0>(v23033) + zext<?>(v23059))
  t944 = (v23024 - v23074)
  t945 = (v23065 - (v23049 + zext<?>(v23083)))
  t946 = (v23089 + 0x164e1e6)
  t947 = extract<63:56>(v23200)
  t948 = extract<55:48>(v23200)
  t949 = extract<47:40>(v23200)
  t950 = extract<39:32>(v23200)
  t951 = extract<31:24>(v23200)
  t952 = extract<23:16>(v23200)
  t953 = extract<15:8>(v23200)
  t954 = extract<63:56>(v23184)
  t955 = extract<55:48>(v23184)
  t956 = extract<47:40>(v23184)
  t957 = extract<39:32>(v23184)
  t958 = extract<31:24>(v23184)
  t959 = extract<23:16>(v23184)
  t960 = extract<15:8>(v23184)
  t961 = extract<63:56>(v23565)
  t962 = extract<55:48>(v23565)
  t963 = extract<47:40>(v23565)
  t964 = extract<39:32>(v23565)
  t965 = extract<31:24>(v23565)
  t966 = extract<23:16>(v23565)
  t967 = extract<15:8>(v23565)
  t968 = extract<63:56>(v23602)
  t969 = extract<55:48>(v23602)
  t970 = extract<47:40>(v23602)
  t971 = extract<39:32>(v23602)
  t972 = extract<31:24>(v23602)
  t973 = extract<23:16>(v23602)
  t974 = extract<15:8>(v23602)
  t975 = extract<63:56>(v23679)
  t976 = extract<55:48>(v23679)
  t977 = extract<47:40>(v23679)
  t978 = extract<39:32>(v23679)
  t979 = extract<31:24>(v23679)
  t980 = extract<23:16>(v23679)
  t981 = extract<15:8>(v23679)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414f1895: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14238142a: mov rbp, rsp
    rbp = v2770;

    // 0x142381434: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142381452: mov rcx, rax
    rcx = v2807;

    // 0x142381455: mov r9, rax
    r9 = v2807;

    // 0x14238145a: mov rdi, rax
    rdi = v2807;

    // 0x142381473: mov rdx, rcx
    rdx = v2846;

    // 0x14238148e: mov r15, rdx
    r15 = v2855;

    // 0x142381495: mov rdx, rcx
    rdx = v2892;

    // 0x1423814d7: mov r8, rdi
    r8 = v2819;

    // 0x1423814fb: btr r10, 0x3f
    r10 = v3019;

    // 0x142381500: or r10, rax
    r10 = v3090;

    // 0x142381503: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14238151d: mov rdx, rcx
    rdx = v3118;

    // 0x14238157a: mov r13, r12
    r13 = v2673;

    // 0x142381584: mov rdx, rcx
    rdx = v3229;

    // 0x142381587: mov r12, rcx
    r12 = v3229;

    // 0x142381590: imul rdx, rax
    rdx = v3248;

    // 0x1423815ed: btr rsi, 0x3f
    rsi = v3363;

    // 0x1423815f2: or rsi, rcx
    rsi = v3404;

    // 0x1423815f5: mov r8, r12
    r8 = v3246;

    // 0x1423815fb: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x142381616: mov rdi, rcx
    rdi = v3436;

    // 0x142381619: mov r9, rcx
    r9 = v3436;

    // 0x14238161c: xor rdi, rdx
    rdi = v3438;

    // 0x142381623: mov rcx, rdi
    rcx = v3451;

    // 0x14238162a: mov r11, rdi
    r11 = v3451;

    // 0x142381634: imul r8, rax
    r8 = v3415;

    // 0x142381649: mov rdx, r9
    rdx = v3442;

    // 0x14238164c: xor rdx, rax
    rdx = v3495;

    // 0x142381653: mov rcx, rdx
    rcx = v3506;

    // 0x14238165a: mov rbx, rdx
    rbx = v3506;

    // 0x142381685: mov rdx, r9
    rdx = v3442;

    // 0x14238168f: xor rdx, rax
    rdx = v3562;

    // 0x142381696: mov rcx, rdx
    rcx = v3584;

    // 0x14238169d: mov rbx, rdx
    rbx = v3584;

    // 0x1423816cf: mov r13, qword ptr [rbp - 0x58]
    r13 = v3099;

    // 0x1423816f7: or rax, rdi
    rax = v3555;

    // 0x14238170e: mov rax, r9
    rax = v3442;

    // 0x142381711: xor rax, rdi
    rax = v3720;

    // 0x142381718: mov rcx, rax
    rcx = v3731;

    // 0x14238171f: mov r14, rax
    r14 = v3731;

    // 0x142381729: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x142381730: mov r9, qword ptr [rcx]
    r9 = v2710;

    // 0x14238173a: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x142381745: mov r9, qword ptr [rcx + 0x30]
    r9 = v2050;

    // 0x142381750: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x14238175b: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x142381769: mov r9, qword ptr [rcx + 0xc0]
    r9 = v2390;

    // 0x142381777: mov r9, qword ptr [rcx + 0xe8]
    r9 = v2051;

    // 0x142381785: mov r9, qword ptr [rcx + 0x100]
    r9 = v2055;

    // 0x142381793: mov r9, qword ptr [rcx + 0x150]
    r9 = v2403;

    // 0x1423817a1: mov r9, qword ptr [rcx + 0x158]
    r9 = v2059;

    // 0x1423817af: mov r9, qword ptr [rcx + 0x170]
    r9 = v2049;

    // 0x1423817bd: mov rcx, qword ptr [rbp - 8]
    rcx = v3201;

    // 0x1423817c1: mov r9, qword ptr [rbp - 0x18]
    r9 = v3258;

    // 0x1423817c9: mov rcx, qword ptr [r8 + rsi]
    rcx = v3905;

    // 0x142381800: imul rcx, rax
    rcx = v3982;

    // 0x142381804: mov rsi, rax
    rsi = v3975;

    // 0x14238182b: mov r8, rdi
    r8 = v4021;

    // 0x142381836: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x142381854: mov r10, rdi
    r10 = v4077;

    // 0x14238185b: mov r14, qword ptr [rbp - 0x28]
    r14 = v2819;

    // 0x142381873: mov rax, qword ptr [rbp - 0x40]
    rax = v2855;

    // 0x142381889: mov rax, qword ptr [rbp - 0x68]
    rax = v2929;

    // 0x1423818b3: btr r8, 0x3f
    r8 = v4183;

    // 0x1423818b8: mov r9, r12
    r9 = v4038;

    // 0x1423818c1: mov r12, qword ptr [rbp - 0x60]
    r12 = v3039;

    // 0x1423818cf: add r15, rax
    r15 = v4222;

    // 0x1423818d2: sub r15, r10
    r15 = v4248;

    // 0x1423818de: sub rdi, r10
    rdi = v4077;

    // 0x1423818e1: add rdx, r10
    rdx = v4280;

    // 0x1423818e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v3150;

    // 0x1423818ec: sub rdi, r15
    rdi = v4288;

    // 0x1423818ef: add rdx, r15
    rdx = v4296;

    // 0x1423818f2: mov r9, qword ptr [rbp - 0x70]
    r9 = v3118;

    // 0x1423818fa: add rdx, rdi
    rdx = v4318;

    // 0x142381919: sub rax, rcx
    rax = v4355;

    // 0x142381920: imul rax, rsi
    rax = v4357;

    // 0x142381924: add rax, rcx
    rax = v4376;

    // 0x14238192e: mov rdx, rcx
    rdx = v4390;

    // 0x142381946: mov r14, qword ptr [rbp - 0x40]
    r14 = v2855;

    // 0x142381961: mov r15, qword ptr [rbp - 0x68]
    r15 = v2929;

    // 0x14238199d: btr rdi, 0x3f
    rdi = v4496;

    // 0x1423819a5: add rdi, r8
    rdi = v4541;

    // 0x1423819a8: sub rdi, rdx
    rdi = v4549;

    // 0x1423819ab: sub rcx, rdx
    rcx = v4390;

    // 0x1423819ae: add rdx, rax
    rdx = v4380;

    // 0x1423819b5: sub rcx, rdi
    rcx = v4565;

    // 0x1423819b8: add rdx, rdi
    rdx = v4573;

    // 0x1423819d3: mov rdi, r8
    rdi = v4610;

    // 0x1423819d9: mov r10, qword ptr [rbp - 0x88]
    r10 = v3664;

    // 0x1423819e4: imul r12, rsi
    r12 = v4624;

    // 0x1423819e8: mov r10, qword ptr [rbp - 0x38]
    r10 = v4040;

    // 0x1423819f9: mov rbx, r10
    rbx = v4648;

    // 0x142381a01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2819;

    // 0x142381a66: btr r8, 0x3f
    r8 = v4758;

    // 0x142381a6b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x142381a7f: add rdi, rcx
    rdi = v4808;

    // 0x142381a82: sub rdi, rbx
    rdi = v4832;

    // 0x142381a8e: sub r10, rbx
    r10 = v4648;

    // 0x142381a91: add rax, rbx
    rax = v4864;

    // 0x142381a94: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3150;

    // 0x142381a9c: sub r10, rdi
    r10 = v4872;

    // 0x142381a9f: add rax, rdi
    rax = v4880;

    // 0x142381aa6: add rax, r10
    rax = v4902;

    // 0x142381ab3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3423;

    // 0x142381aba: mov r8, rsi
    r8 = v4924;

    // 0x142381abd: xor r8, rdi
    r8 = v4922;

    // 0x142381ac4: mov rcx, r8
    rcx = v4935;

    // 0x142381acb: mov rdx, r8
    rdx = v4935;

    // 0x142381af4: mov r8, rsi
    r8 = v4924;

    // 0x142381af7: xor r8, rdi
    r8 = v4979;

    // 0x142381afe: mov rcx, r8
    rcx = v4990;

    // 0x142381b05: mov rax, r8
    rax = v4990;

    // 0x142381b23: mov r8, rsi
    r8 = v4924;

    // 0x142381b26: mov r14, rsi
    r14 = v4924;

    // 0x142381b29: xor r8, rdi
    r8 = v5037;

    // 0x142381b30: mov rcx, r8
    rcx = v5050;

    // 0x142381b37: mov r10, r8
    r10 = v5050;

    // 0x142381b58: mov r9, rdx
    r9 = v4975;

    // 0x142381b73: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3879;

    // 0x142381b7a: sub r8, rsi
    r8 = t1;

    // 0x142381b89: imul r8, rax
    r8 = v5132;

    // 0x142381b94: mov r10, rdx
    r10 = v5166;

    // 0x142381b97: sub r10, r12
    r10 = v5168;

    // 0x142381b9a: imul r10, qword ptr [rbp - 8]
    r10 = v5170;

    // 0x142381b9f: mov rax, rdx
    rax = v5166;

    // 0x142381ba2: mov r13, rdx
    r13 = v5166;

    // 0x142381ba5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3853;

    // 0x142381bac: sub rax, rdi
    rax = t2;

    // 0x142381baf: sub rdi, r12
    rdi = v5186;

    // 0x142381bbb: or r11, rcx
    r11 = v5081;

    // 0x142381bcb: mov rdx, r14
    rdx = v5041;

    // 0x142381bce: xor r14, r11
    r14 = v5231;

    // 0x142381bd5: mov rcx, r14
    rcx = v5242;

    // 0x142381bdc: mov r15, r14
    r15 = v5242;

    // 0x142381c0b: imul rax, rcx
    rax = v5188;

    // 0x142381c0f: mov r9, rcx
    r9 = v5314;

    // 0x142381c12: add rax, rdi
    rax = t3;

    // 0x142381c15: sub rax, r10
    rax = t4;

    // 0x142381c1c: mov rcx, rdx
    rcx = v5343;

    // 0x142381c23: sub rcx, r12
    rcx = v5345;

    // 0x142381c29: lea r8, [r10 + r12]
    r8 = v5178;

    // 0x142381c2d: mov r12, qword ptr [rbp - 0x18]
    r12 = v4021;

    // 0x142381c35: add r8, rax
    r8 = v5374;

    // 0x142381c38: sub rcx, rax
    rcx = v5366;

    // 0x142381c3b: mov r14, qword ptr [rbp - 0x20]
    r14 = v3150;

    // 0x142381c4b: mov rax, r13
    rax = v5184;

    // 0x142381c4e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3866;

    // 0x142381c55: sub rax, rcx
    rax = t5;

    // 0x142381c58: imul rax, r9
    rax = v5421;

    // 0x142381c5c: mov r8, rdx
    r8 = v5343;

    // 0x142381c5f: mov r15, rdx
    r15 = v5343;

    // 0x142381c62: sub r15, rcx
    r15 = t6;

    // 0x142381c65: mov rdx, rcx
    rdx = v5419;

    // 0x142381c68: sub r15, rax
    r15 = t7;

    // 0x142381c6b: imul r15, qword ptr [rbp - 0x30]
    r15 = v5447;

    // 0x142381c70: mov rcx, rsi
    rcx = v5130;

    // 0x142381c73: sub rcx, r8
    rcx = t8;

    // 0x142381c76: sub r13, rsi
    r13 = t9;

    // 0x142381c79: mov rdi, r13
    rdi = v5469;

    // 0x142381c7c: imul rdi, r9
    rdi = v5477;

    // 0x142381c80: mov rsi, r9
    rsi = v5325;

    // 0x142381c87: add rdi, rcx
    rdi = t10;

    // 0x142381c8a: mov r9, rdi
    r9 = v5496;

    // 0x142381c92: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2819;

    // 0x142381ca0: add rax, rdx
    rax = t11;

    // 0x142381cae: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2855;

    // 0x142381cb4: mov rdi, rdx
    rdi = v5552;

    // 0x142381cf5: btr rbx, 0x3f
    rbx = v5630;

    // 0x142381d04: add rbx, rcx
    rbx = v5663;

    // 0x142381d07: sub rbx, r9
    rbx = v5680;

    // 0x142381d0a: mov rdx, r14
    rdx = v5398;

    // 0x142381d11: add rbx, r9
    rbx = v5529;

    // 0x142381d1e: mov r14, qword ptr [rbp - 0x58]
    r14 = v3099;

    // 0x142381d3f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3664;

    // 0x142381d4d: mov r10, r9
    r10 = v5744;

    // 0x142381d5d: imul r9, rsi
    r9 = v5756;

    // 0x142381d6e: imul r8, qword ptr [rbp - 8]
    r8 = v5742;

    // 0x142381d83: mov r13, r12
    r13 = v5376;

    // 0x142381d8a: sub rcx, r10
    rcx = v5814;

    // 0x142381d91: add r11, r10
    r11 = v5836;

    // 0x142381d98: add r11, rcx
    r11 = v5844;

    // 0x142381ddd: mov r10, rdx
    r10 = v5921;

    // 0x142381dee: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3442;

    // 0x142381df5: xor r9, rdi
    r9 = v5935;

    // 0x142381dfc: mov rcx, r9
    rcx = v5946;

    // 0x142381e03: mov rdx, r9
    rdx = v5946;

    // 0x142381e0d: add r10, r8
    r10 = v5929;

    // 0x142381e33: mov r14, qword ptr [rbp - 0x90]
    r14 = v3423;

    // 0x142381e3a: mov r9, r14
    r9 = v6025;

    // 0x142381e3d: xor r9, r8
    r9 = v6023;

    // 0x142381e44: mov rcx, r9
    rcx = v6036;

    // 0x142381e4b: mov rdi, r9
    rdi = v6036;

    // 0x142381e5f: mov r11, r14
    r11 = v6025;

    // 0x142381e62: xor r11, r10
    r11 = v6065;

    // 0x142381e69: mov rcx, r11
    rcx = v6076;

    // 0x142381e70: mov r12, r11
    r12 = v6076;

    // 0x142381ea2: mov r10, r14
    r10 = v6025;

    // 0x142381ea5: xor r10, r8
    r10 = v6143;

    // 0x142381eac: mov rcx, r10
    rcx = v6154;

    // 0x142381eb3: mov r11, r10
    r11 = v6154;

    // 0x142381ed4: lea rsi, [rbx + rbp]
    rsi = v2782;

    // 0x142381f13: mov r10, r14
    r10 = v6025;

    // 0x142381f16: xor r10, r9
    r10 = v6280;

    // 0x142381f1d: mov rcx, r10
    rcx = v6291;

    // 0x142381f24: mov r11, r10
    r11 = v6291;

    // 0x142381f2e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5404;

    // 0x142381f63: mov r10, rcx
    r10 = v6320;

    // 0x142381f66: mov r9, rcx
    r9 = v6320;

    // 0x142381f69: xor r9, rax
    r9 = v6376;

    // 0x142381f70: mov rcx, r9
    rcx = v6389;

    // 0x142381f77: mov rdi, r9
    rdi = v6389;

    // 0x142381f9c: mov r8, r10
    r8 = v6378;

    // 0x142381f9f: xor r8, rsi
    r8 = v6454;

    // 0x142381fa6: mov rcx, r8
    rcx = v6465;

    // 0x142381fad: mov rax, r8
    rax = v6465;

    // 0x142381fcb: mov r8, r10
    r8 = v6378;

    // 0x142381fce: xor r8, rsi
    r8 = v6512;

    // 0x142381fd5: mov rcx, r8
    rcx = v6523;

    // 0x142381fdc: mov r9, r8
    r9 = v6523;

    // 0x142382017: mov r8, r10
    r8 = v6378;

    // 0x14238201a: xor r8, rdi
    r8 = v6595;

    // 0x142382021: mov rcx, r8
    rcx = v6606;

    // 0x142382028: mov r9, r8
    r9 = v6606;

    // 0x142382049: imul r12, rdx
    r12 = v6245;

    // 0x14238205f: mov rsi, r14
    rsi = v6025;

    // 0x142382062: xor rsi, rax
    rsi = v6682;

    // 0x142382069: mov rcx, rsi
    rcx = v6693;

    // 0x142382070: mov rdi, rsi
    rdi = v6693;

    // 0x142382081: mov r9, qword ptr [rbp - 0x10]
    r9 = v5325;

    // 0x1423820bd: lea r11, [r12 + rax]
    r11 = v6662;

    // 0x1423820c1: mov rdx, rdi
    rdx = v6771;

    // 0x1423820d1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3920;

    // 0x1423820d8: mov rdi, r8
    rdi = v6839;

    // 0x1423820e2: mov rcx, rdi
    rcx = v6850;

    // 0x1423820e9: mov rax, rdi
    rax = v6850;

    // 0x142382111: mov rsi, r8
    rsi = v6839;

    // 0x142382114: mov r10, r8
    r10 = v6839;

    // 0x14238211e: mov rcx, rsi
    rcx = v6913;

    // 0x142382125: mov rdi, rsi
    rdi = v6913;

    // 0x142382150: mov rdi, r8
    rdi = v6839;

    // 0x14238215a: mov rcx, rdi
    rcx = v6980;

    // 0x142382161: mov r8, rdi
    r8 = v6980;

    // 0x14238218d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3150;

    // 0x14238219a: add r11, r14
    r11 = v6825;

    // 0x1423821c7: mov rdi, r10
    rdi = v6904;

    // 0x1423821d1: mov rcx, rdi
    rcx = v7133;

    // 0x1423821d8: mov r12, rdi
    r12 = v7133;

    // 0x14238220e: mov rdi, rsi
    rdi = v7206;

    // 0x14238221f: mov rsi, r10
    rsi = v6904;

    // 0x142382229: mov rcx, rsi
    rcx = v7237;

    // 0x142382230: mov r8, rsi
    r8 = v7237;

    // 0x14238224b: mov rax, r8
    rax = v7277;

    // 0x14238224e: mov rdx, r11
    rdx = v7073;

    // 0x14238225b: sub rax, r14
    rax = v7310;

    // 0x142382275: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3775;

    // 0x14238227c: mov rsi, r11
    rsi = v7338;

    // 0x14238227f: xor rsi, rax
    rsi = t12;

    // 0x142382282: imul rsi, rax
    rsi = t13;

    // 0x142382286: mov rcx, rsi
    rcx = v7349;

    // 0x142382289: shr rcx, 0x3c
    rcx = t14;

    // 0x14238228d: mov r8, rsi
    r8 = v7349;

    // 0x142382290: shr r8, 0x20
    r8 = t15;

    // 0x142382294: shr r8, cl
    r8 = t16;

    // 0x1423822a6: add rcx, rdx
    rcx = v7297;

    // 0x1423822b6: xor r8, rsi
    r8 = t17;

    // 0x1423822b9: imul r8, rax
    r8 = t18;

    // 0x1423822c7: mov rdi, r11
    rdi = v7338;

    // 0x1423822ca: xor rdi, rax
    rdi = t19;

    // 0x1423822cd: imul rdi, rax
    rdi = t20;

    // 0x1423822d1: mov rcx, rdi
    rcx = v7435;

    // 0x1423822d4: shr rcx, 0x3c
    rcx = t21;

    // 0x1423822d8: mov rsi, rdi
    rsi = v7435;

    // 0x1423822db: shr rsi, 0x20
    rsi = t22;

    // 0x1423822df: shr rsi, cl
    rsi = t23;

    // 0x1423822e2: xor rsi, rdi
    rsi = t24;

    // 0x1423822e5: imul rsi, rax
    rsi = t25;

    // 0x1423822e9: xor rsi, r8
    rsi = t26;

    // 0x1423822f6: xor rdi, rsi
    rdi = t27;

    // 0x142382303: mov rdx, r11
    rdx = v7338;

    // 0x142382306: xor rdx, rsi
    rdx = t28;

    // 0x142382309: imul rdx, rsi
    rdx = t29;

    // 0x14238230d: mov rcx, rdx
    rcx = v7502;

    // 0x142382310: shr rcx, 0x3c
    rcx = t30;

    // 0x142382314: mov rax, rdx
    rax = v7502;

    // 0x142382317: shr rax, 0x20
    rax = t31;

    // 0x14238231b: shr rax, cl
    rax = t32;

    // 0x14238231e: xor rax, rdx
    rax = t33;

    // 0x142382321: imul rax, rsi
    rax = t34;

    // 0x142382325: xor rax, r8
    rax = t35;

    // 0x142382332: mov rdx, r11
    rdx = v7338;

    // 0x142382335: xor rdx, r9
    rdx = t36;

    // 0x142382338: imul rdx, r9
    rdx = t37;

    // 0x14238233c: mov rcx, rdx
    rcx = v7560;

    // 0x14238233f: shr rcx, 0x3c
    rcx = t38;

    // 0x142382343: mov rsi, rdx
    rsi = v7560;

    // 0x142382346: shr rsi, 0x20
    rsi = t39;

    // 0x14238234a: shr rsi, cl
    rsi = t40;

    // 0x142382357: xor rcx, rax
    rcx = t41;

    // 0x14238235a: or rcx, rdi
    rcx = t42;

    // 0x14238235d: xor rsi, rdx
    rsi = t43;

    // 0x142382360: imul rsi, r9
    rsi = t44;

    // 0x142382364: xor rsi, r8
    rsi = t45;

    // 0x142382371: xor rax, rsi
    rax = t46;

    // 0x142382374: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3118;

    // 0x14238237a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3099;

    // 0x14238238e: or rax, rcx
    rax = t47;

    // 0x142382391: mov rax, qword ptr [rbp - 0x98]
    rax = v6212;

    // 0x1423823a0: sete dl
    rdx = t48;

    // 0x1423823a3: mov rdi, rdx
    rdi = v7691;

    // 0x1423823b0: mov rdx, r11
    rdx = v7338;

    // 0x1423823b3: xor rdx, rax
    rdx = t49;

    // 0x1423823b6: imul rdx, rax
    rdx = t50;

    // 0x1423823ba: mov rcx, rdx
    rcx = v7706;

    // 0x1423823bd: shr rcx, 0x3c
    rcx = t51;

    // 0x1423823c1: mov rbx, rdx
    rbx = v7706;

    // 0x1423823c4: shr rbx, 0x20
    rbx = t52;

    // 0x1423823c8: shr rbx, cl
    rbx = t53;

    // 0x1423823d5: mov r12, qword ptr [rbp - 0x38]
    r12 = v5856;

    // 0x1423823d9: mov r15, qword ptr [rbp - 0x30]
    r15 = v5975;

    // 0x1423823e3: xor rbx, rdx
    rbx = t54;

    // 0x1423823e6: imul rbx, rax
    rbx = t55;

    // 0x1423823ea: xor rbx, r8
    rbx = t56;

    // 0x1423823f1: mov rax, rbx
    rax = v7770;

    // 0x1423823f4: sub rax, qword ptr [rbp - 0x120]
    rax = t57;

    // 0x1423823fb: sub rax, r14
    rax = v7790;

    // 0x1423823fe: sub rax, r13
    rax = v7798;

    // 0x142382401: sub rax, r10
    rax = v7806;

    // 0x14238240e: add rcx, rax
    rcx = t58;

    // 0x142382411: mov rax, qword ptr [rbp - 8]
    rax = v6662;

    // 0x14238241c: add rax, qword ptr [rbp - 0x138]
    rax = v7834;

    // 0x142382423: add rax, qword ptr [rbp - 0x130]
    rax = v7842;

    // 0x14238242a: add rax, qword ptr [rbp - 0x128]
    rax = v7850;

    // 0x142382431: add rax, r10
    rax = v7858;

    // 0x142382438: mov r14, rdi
    r14 = v7752;

    // 0x14238244c: add rax, rcx
    rax = v7893;

    // 0x14238245d: imul rsi, r11
    rsi = t59;

    // 0x14238246b: imul rdx, r11
    rdx = t60;

    // 0x142382486: mov r9, r8
    r9 = v7941;

    // 0x14238248c: add rsi, r9
    rsi = t61;

    // 0x14238248f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7953;

    // 0x142382494: mov rax, qword ptr [rbp - 0x18]
    rax = v7678;

    // 0x142382498: lea r10, [r9 + rax]
    r10 = v7945;

    // 0x14238249c: sub r10, rsi
    r10 = t62;

    // 0x14238249f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6722;

    // 0x1423824a7: add rdi, rsi
    rdi = t63;

    // 0x1423824aa: sub r11, rdi
    r11 = t64;

    // 0x1423824ad: sub r11, r10
    r11 = v7991;

    // 0x1423824b0: add r11, r8
    r11 = t65;

    // 0x1423824b3: add rdx, r9
    rdx = t66;

    // 0x1423824b6: sub rdx, rsi
    rdx = t67;

    // 0x1423824b9: sub rdx, r10
    rdx = v8023;

    // 0x1423824bc: add rdi, r10
    rdi = v7983;

    // 0x1423824bf: mov rsi, r11
    rsi = v8007;

    // 0x1423824c7: sub rdx, rsi
    rdx = v8031;

    // 0x1423824ca: sub r11, rsi
    r11 = v8007;

    // 0x1423824cd: add rdi, rsi
    rdi = v8039;

    // 0x1423824d0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7206;

    // 0x1423824d4: mov rax, rsi
    rax = v8077;

    // 0x1423824d7: or rax, qword ptr [rbp - 0x28]
    rax = v7055;

    // 0x1423824e6: sub r11, rdx
    r11 = v8061;

    // 0x1423824e9: add rdi, rdx
    rdi = v8069;

    // 0x1423824f6: add r8, rdi
    r8 = t68;

    // 0x1423824f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7645;

    // 0x1423824fd: or r14, rdx
    r14 = v8129;

    // 0x142382508: add r8, r11
    r8 = v8121;

    // 0x142382518: mov r12, qword ptr [rbp - 0x168]
    r12 = v3814;

    // 0x14238251f: mov r8d, r12d
    r8 = t69;

    // 0x142382522: and r8d, r10d
    r8 = t70;

    // 0x14238252b: mov ecx, r12d
    rcx = t71;

    // 0x14238252e: and ecx, r15d
    rcx = t72;

    // 0x142382531: add ecx, ecx
    rcx = t73;

    // 0x142382533: add r15d, r12d
    r15 = t74;

    // 0x142382536: and r15d, r10d
    r15 = t75;

    // 0x142382539: neg ecx
    rcx = t76;

    // 0x14238253b: add ecx, r12d
    rcx = t77;

    // 0x14238253e: add ecx, 0x55d2
    rcx = t78;

    // 0x142382544: and ecx, r10d
    rcx = t79;

    // 0x142382547: mov rdi, r12
    rdi = v8174;

    // 0x14238254a: shr rdi, 0x16
    rdi = t80;

    // 0x14238254e: mov r9d, edi
    r9 = t81;

    // 0x142382551: and r9d, r10d
    r9 = t82;

    // 0x142382554: mov r14, r12
    r14 = v8174;

    // 0x142382557: shr r14, 0x15
    r14 = t83;

    // 0x14238255b: and r14d, 0xa1c40
    r14 = t84;

    // 0x142382568: seta r13b
    r13 = t85;

    // 0x14238256f: adc edi, 0x50e20
    rdi = t86;

    // 0x142382575: mov r8d, edi
    r8 = t86;

    // 0x142382578: sub r8d, r14d
    r8 = t87;

    // 0x14238257b: sub r8d, r13d
    r8 = t88;

    // 0x14238257e: mov r15d, r8d
    r15 = t88;

    // 0x142382581: shl r8, 0x16
    r8 = t89;

    // 0x142382585: or rcx, r8
    rcx = t90;

    // 0x142382588: and r15d, r10d
    r15 = t91;

    // 0x14238258b: and edi, r10d
    rdi = t92;

    // 0x14238258e: mov r10, r12
    r10 = v8174;

    // 0x142382591: shr r10, 0x2c
    r10 = t93;

    // 0x142382595: mov r8, r12
    r8 = v8174;

    // 0x142382598: shr r8, 0x2b
    r8 = t94;

    // 0x14238259c: and r8d, 0x859a4
    r8 = t95;

    // 0x1423825a6: or r14d, r13d
    r14 = t96;

    // 0x1423825a9: sete r11b
    r11 = t97;

    // 0x1423825ad: and r11d, r13d
    r11 = t98;

    // 0x1423825b6: seta r14b
    r14 = t99;

    // 0x1423825ba: or r14d, r11d
    r14 = t100;

    // 0x1423825bd: or r14d, r8d
    r14 = t101;

    // 0x1423825c3: adc r10d, 0
    r10 = t102;

    // 0x1423825c7: sub r10d, r14d
    r10 = t103;

    // 0x1423825d4: and rdi, rcx
    rdi = t104;

    // 0x1423825d7: add r10d, 0x42cd2
    r10 = t105;

    // 0x1423825de: shl r10, 0x2c
    r10 = t106;

    // 0x1423825e2: or rdi, r10
    rdi = t107;

    // 0x1423825e5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3788;

    // 0x1423825ec: sub rax, rdi
    rax = t108;

    // 0x1423825ef: mov r8, rax
    r8 = v8528;

    // 0x1423825f2: mov r11, rax
    r11 = v8528;

    // 0x1423825f5: imul r8, qword ptr [rbp - 0x40]
    r8 = v8536;

    // 0x1423825fa: mov r9, qword ptr [rbp - 0x48]
    r9 = v5404;

    // 0x1423825fe: sub r9, rdi
    r9 = t109;

    // 0x142382601: lea rcx, [r8 + rdi]
    rcx = t110;

    // 0x142382605: sub r9, r8
    r9 = t111;

    // 0x142382608: sub r11, r8
    r11 = t112;

    // 0x14238260f: add rcx, r9
    rcx = v8554;

    // 0x142382612: sub r11, r9
    r11 = v8564;

    // 0x142382615: mov rax, qword ptr [rbp - 0x28]
    rax = v7055;

    // 0x142382619: or rax, rdx
    rax = v8129;

    // 0x14238261c: or rax, qword ptr [rbp - 0x70]
    rax = v7752;

    // 0x142382620: mov r13, qword ptr [rbp - 0x10]
    r13 = v6742;

    // 0x142382624: or rax, r13
    rax = v8608;

    // 0x14238262b: mov rdx, rax
    rdx = v8610;

    // 0x14238262e: or rdx, rsi
    rdx = v8077;

    // 0x14238263c: add r11, rcx
    r11 = v8576;

    // 0x14238263f: mov rdx, r11
    rdx = v8652;

    // 0x142382642: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x14238264a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3801;

    // 0x142382651: mov rax, qword ptr [rbp - 0x78]
    rax = v4966;

    // 0x142382655: sub rdi, rax
    rdi = v8668;

    // 0x142382662: mov r8, qword ptr [rbp - 0x140]
    r8 = v7182;

    // 0x14238267e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8131;

    // 0x142382682: or r8, rcx
    r8 = v8714;

    // 0x14238268c: imul rdi, r8
    rdi = v8672;

    // 0x142382690: add rdi, rax
    rdi = v8736;

    // 0x142382693: mov rsi, r12
    rsi = v8174;

    // 0x142382696: mov rax, qword ptr [rbp - 0x160]
    rax = v4780;

    // 0x14238269d: sub rsi, rax
    rsi = v8748;

    // 0x1423826a0: imul rsi, r8
    rsi = v8752;

    // 0x1423826a4: add rsi, rax
    rsi = v8760;

    // 0x1423826b5: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x1423826c0: mov r14, qword ptr [rbp - 0x150]
    r14 = v6356;

    // 0x1423826d5: mov r14, qword ptr [rbp - 0x178]
    r14 = v3953;

    // 0x1423826dc: or r14, qword ptr [rbp - 0x180]
    r14 = v3700;

    // 0x1423826e3: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1423826ea: mov r14, qword ptr [rbp - 8]
    r14 = v7901;

    // 0x1423826f2: mov r14, qword ptr [rbp - 0x98]
    r14 = v8153;

    // 0x14238271a: mov rdi, r15
    rdi = v8886;

    // 0x14238271d: or rdi, r13
    rdi = v8608;

    // 0x142382720: mov r14, r13
    r14 = v8608;

    // 0x142382731: mov rdx, rdi
    rdx = v8904;

    // 0x142382738: add rdx, r10
    rdx = v8778;

    // 0x142382751: add r9, rdi
    r9 = v8930;

    // 0x142382754: add r11, rdi
    r11 = v8934;

    // 0x142382757: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8081;

    // 0x142382762: add rdx, r9
    rdx = v8916;

    // 0x142382765: mov rdi, r11
    rdi = v8946;

    // 0x142382768: sub rdi, r9
    rdi = v8968;

    // 0x14238276f: mov r11, rcx
    r11 = v8716;

    // 0x142382772: add rdi, rdx
    rdi = v8960;

    // 0x14238277d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3840;

    // 0x142382784: sub rdx, rax
    rdx = v9003;

    // 0x142382787: mov r8, qword ptr [rbp - 0x40]
    r8 = v6425;

    // 0x14238278b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8610;

    // 0x14238278f: or rcx, r8
    rcx = v9013;

    // 0x142382792: or rcx, qword ptr [rbp - 0x20]
    rcx = v9017;

    // 0x142382796: or rcx, rbx
    rcx = v9024;

    // 0x142382799: imul rdx, rcx
    rdx = v9005;

    // 0x14238279d: add rdx, rax
    rdx = v9038;

    // 0x1423827a8: mov r13, qword ptr [rbp - 0x90]
    r13 = v3423;

    // 0x1423827af: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4342;

    // 0x1423827b6: sub r13, rsi
    r13 = v9061;

    // 0x1423827b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3892;

    // 0x1423827c0: sub rdx, qword ptr [rbp - 0x48]
    rdx = v9073;

    // 0x1423827cb: imul rdx, r8
    rdx = v9075;

    // 0x1423827df: imul rax, r8
    rax = v9100;

    // 0x1423827f1: imul rdi, r8
    rdi = v9123;

    // 0x1423827f5: or r8, r14
    r8 = v9013;

    // 0x1423827f8: or r8, rbx
    r8 = v9129;

    // 0x1423827ff: mov rax, qword ptr [rbp - 0xe0]
    rax = v3879;

    // 0x142382806: imul r9d, eax, 0x7ec08395
    r9 = t113;

    // 0x14238280d: sub r9, rsi
    r9 = v9150;

    // 0x142382810: sub r9, r8
    r9 = v9154;

    // 0x142382813: sub r13, r8
    r13 = v9065;

    // 0x142382816: add r8, rsi
    r8 = v9063;

    // 0x142382819: mov rbx, r10
    rbx = v8954;

    // 0x142382820: add r8, r9
    r8 = v9188;

    // 0x142382823: sub r13, r9
    r13 = v9170;

    // 0x14238282a: add r13, r8
    r13 = v9192;

    // 0x142382835: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v5196;

    // 0x14238283d: add rcx, qword ptr [rbp - 0x78]
    rcx = v9231;

    // 0x142382849: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3866;

    // 0x142382850: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3920;

    // 0x142382857: sub r8, r9
    r8 = t114;

    // 0x14238285a: imul r8, qword ptr [rbp - 0xc0]
    r8 = v9258;

    // 0x142382862: add r8, r9
    r8 = t115;

    // 0x142382865: mov r11, r8
    r11 = v9270;

    // 0x142382872: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3442;

    // 0x142382879: mov r9, r13
    r9 = v9282;

    // 0x14238287c: xor r9, r8
    r9 = v9280;

    // 0x142382883: mov rcx, r9
    rcx = v9293;

    // 0x14238288a: mov r10, r9
    r10 = v9293;

    // 0x1423828a6: xor r13, r11
    r13 = v9333;

    // 0x1423828ad: mov rcx, r13
    rcx = v9342;

    // 0x1423828b4: mov r14, r13
    r14 = v9342;

    // 0x142382902: mov r13, qword ptr [rbp - 0x90]
    r13 = v3423;

    // 0x142382909: mov r11, r13
    r11 = v9423;

    // 0x14238290c: xor r11, r10
    r11 = v9421;

    // 0x142382913: mov rcx, r11
    rcx = v9434;

    // 0x14238291a: mov r14, r11
    r14 = v9434;

    // 0x142382935: mov r11, r13
    r11 = v9423;

    // 0x142382938: xor r11, r10
    r11 = v9474;

    // 0x14238293f: mov rcx, r11
    rcx = v9485;

    // 0x142382942: mov r13, r11
    r13 = v9485;

    // 0x14238294d: shr r11, cl
    r11 = v9500;

    // 0x14238298c: add rax, r10
    rax = t116;

    // 0x14238298f: add rax, r9
    rax = t117;

    // 0x142382996: mov r11, r9
    r11 = v9417;

    // 0x142382999: sub r11, r15
    r11 = v9579;

    // 0x14238299f: mov r13, qword ptr [rbp - 0x10]
    r13 = v6742;

    // 0x1423829a7: sub rsi, rcx
    rsi = v9063;

    // 0x1423829aa: add rsi, r9
    rsi = v9417;

    // 0x1423829ad: sub rsi, r15
    rsi = v9611;

    // 0x1423829b3: sub rax, rcx
    rax = v9567;

    // 0x1423829b6: sub rax, r15
    rax = v9635;

    // 0x1423829b9: add r15, r8
    r15 = v9411;

    // 0x1423829bc: add r15, rcx
    r15 = v9651;

    // 0x1423829c3: sub rax, rsi
    rax = v9643;

    // 0x1423829c6: add r15, rsi
    r15 = v9659;

    // 0x1423829d6: mov r14, qword ptr [rbp - 0x38]
    r14 = v8131;

    // 0x1423829de: add rcx, rax
    rcx = v9699;

    // 0x1423829e9: mov r8, qword ptr [rbp - 0x100]
    r8 = v3801;

    // 0x1423829f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5404;

    // 0x1423829f4: sub r8, rcx
    r8 = v9722;

    // 0x1423829f7: add rcx, rdx
    rcx = v9094;

    // 0x1423829fa: sub r8, rdx
    r8 = t118;

    // 0x1423829fd: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9075;

    // 0x142382a07: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6722;

    // 0x142382a0f: add rcx, r8
    rcx = v9734;

    // 0x142382a12: sub r9, r8
    r9 = v9752;

    // 0x142382a1d: add r9, rcx
    r9 = v9766;

    // 0x142382a28: mov r11, qword ptr [rbp - 0x88]
    r11 = v6005;

    // 0x142382a2f: mov rax, qword ptr [rbp - 0xb0]
    rax = v6771;

    // 0x142382a4a: mov r10, qword ptr [rbp - 0x108]
    r10 = v3762;

    // 0x142382a54: mov rax, qword ptr [rbp - 0x18]
    rax = v7678;

    // 0x142382a5b: sub rax, rcx
    rax = v9843;

    // 0x142382a79: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x142382a83: sub r8, rcx
    r8 = v9884;

    // 0x142382a86: sub r8, rdx
    r8 = v9892;

    // 0x142382a96: add r11, rcx
    r11 = v9833;

    // 0x142382a99: add r11, rdx
    r11 = v9918;

    // 0x142382aad: add rcx, r9
    rcx = v9936;

    // 0x142382ac5: mov r11, qword ptr [rbp - 0x110]
    r11 = v3827;

    // 0x142382acc: mov r8, r10
    r8 = v9831;

    // 0x142382af4: add r8, qword ptr [rbp - 0x30]
    r8 = t119;

    // 0x142382af8: sub r8, r9
    r8 = v10020;

    // 0x142382b05: add r10, r8
    r10 = t120;

    // 0x142382b0d: add r9, rcx
    r9 = v9969;

    // 0x142382b1d: add rcx, r10
    rcx = v10060;

    // 0x142382b3e: add rdx, rcx
    rdx = v9990;

    // 0x142382b5a: sub rdi, rcx
    rdi = v9125;

    // 0x142382b6e: sub rdi, rdx
    rdi = v10134;

    // 0x142382b82: sub rdi, r8
    rdi = v10156;

    // 0x142382b96: mov rax, qword ptr [rbp - 0x50]
    rax = v9108;

    // 0x142382b9d: add rax, rcx
    rax = v10202;

    // 0x142382ba0: add rax, rdx
    rax = v10210;

    // 0x142382ba3: add rax, r8
    rax = v10218;

    // 0x142382ba6: add rax, r9
    rax = v10226;

    // 0x142382bc1: pop rbp
    rbp = v2057;

    // 0x14238142a: mov rbp, rsp
    rbp = v10273;

    // 0x142381434: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v8984;

    // 0x142381452: mov rcx, rax
    rcx = v10310;

    // 0x142381455: mov r9, rax
    r9 = v10310;

    // 0x14238145a: mov rdi, rax
    rdi = v10310;

    // 0x142381473: mov rdx, rcx
    rdx = v10349;

    // 0x14238148e: mov r15, rdx
    r15 = v10358;

    // 0x142381495: mov rdx, rcx
    rdx = v10395;

    // 0x1423814d7: mov r8, rdi
    r8 = v10322;

    // 0x1423814fb: btr r10, 0x3f
    r10 = v10522;

    // 0x142381500: or r10, rax
    r10 = v10593;

    // 0x142381503: mov rsi, qword ptr [r12 + 0x198]
    rsi = v9948;

    // 0x14238151d: mov rdx, rcx
    rdx = v10621;

    // 0x14238157a: mov r13, r12
    r13 = v8816;

    // 0x142381584: mov rdx, rcx
    rdx = v10732;

    // 0x142381587: mov r12, rcx
    r12 = v10732;

    // 0x1423815ed: btr rsi, 0x3f
    rsi = v10866;

    // 0x1423815f2: or rsi, rcx
    rsi = v10907;

    // 0x1423815f5: mov r8, r12
    r8 = v10749;

    // 0x1423815fb: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v9212;

    // 0x142381616: mov rdi, rcx
    rdi = v10939;

    // 0x142381619: mov r9, rcx
    r9 = v10939;

    // 0x14238161c: xor rdi, rdx
    rdi = v10941;

    // 0x142381623: mov rcx, rdi
    rcx = v10954;

    // 0x14238162a: mov r11, rdi
    r11 = v10954;

    // 0x142381649: mov rdx, r9
    rdx = v10945;

    // 0x14238164c: xor rdx, rax
    rdx = v10998;

    // 0x142381653: mov rcx, rdx
    rcx = v11009;

    // 0x14238165a: mov rbx, rdx
    rbx = v11009;

    // 0x142381685: mov rdx, r9
    rdx = v10945;

    // 0x14238168f: xor rdx, rax
    rdx = v11065;

    // 0x142381696: mov rcx, rdx
    rcx = v11087;

    // 0x14238169d: mov rbx, rdx
    rbx = v11087;

    // 0x1423816cf: mov r13, qword ptr [rbp - 0x58]
    r13 = v10602;

    // 0x1423816f7: or rax, rdi
    rax = v11058;

    // 0x14238170e: mov rax, r9
    rax = v10945;

    // 0x142381711: xor rax, rdi
    rax = v11223;

    // 0x142381718: mov rcx, rax
    rcx = v11234;

    // 0x14238171f: mov r14, rax
    r14 = v11234;

    // 0x142381729: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8816;

    // 0x142381730: mov r9, qword ptr [rcx]
    r9 = v8818;

    // 0x14238173a: mov r9, qword ptr [rcx + 8]
    r9 = v8831;

    // 0x142381745: mov r9, qword ptr [rcx + 0x30]
    r9 = v8660;

    // 0x142381750: mov r9, qword ptr [rcx + 0x50]
    r9 = v8740;

    // 0x14238175b: mov r9, qword ptr [rcx + 0x88]
    r9 = v8764;

    // 0x142381769: mov r9, qword ptr [rcx + 0xc0]
    r9 = v2390;

    // 0x142381777: mov r9, qword ptr [rcx + 0xe8]
    r9 = v9042;

    // 0x142381785: mov r9, qword ptr [rcx + 0x100]
    r9 = v9235;

    // 0x142381793: mov r9, qword ptr [rcx + 0x150]
    r9 = v9278;

    // 0x1423817a1: mov r9, qword ptr [rcx + 0x158]
    r9 = v9703;

    // 0x1423817af: mov r9, qword ptr [rcx + 0x170]
    r9 = v9786;

    // 0x1423817bd: mov rcx, qword ptr [rbp - 8]
    rcx = v10704;

    // 0x1423817c1: mov r9, qword ptr [rbp - 0x18]
    r9 = v10761;

    // 0x142381800: imul rcx, rax
    rcx = v11485;

    // 0x142381804: mov rsi, rax
    rsi = v11478;

    // 0x14238182b: mov r8, rdi
    r8 = v11524;

    // 0x142381836: mov r12, qword ptr [rbp - 0x50]
    r12 = v10295;

    // 0x142381854: mov r10, rdi
    r10 = v11580;

    // 0x142381857: imul r10, r8
    r10 = v11588;

    // 0x14238185b: mov r14, qword ptr [rbp - 0x28]
    r14 = v10322;

    // 0x142381873: mov rax, qword ptr [rbp - 0x40]
    rax = v10358;

    // 0x142381889: mov rax, qword ptr [rbp - 0x68]
    rax = v10432;

    // 0x1423818b3: btr r8, 0x3f
    r8 = v11686;

    // 0x1423818b8: mov r9, r12
    r9 = v11541;

    // 0x1423818c1: mov r12, qword ptr [rbp - 0x60]
    r12 = v10542;

    // 0x1423818cf: add r15, rax
    r15 = v11725;

    // 0x1423818e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v10653;

    // 0x1423818e8: imul r15, r10
    r15 = v11767;

    // 0x1423818f2: mov r9, qword ptr [rbp - 0x70]
    r9 = v10621;

    // 0x1423818fa: add rdx, rdi
    rdx = v11821;

    // 0x142381919: sub rax, rcx
    rax = v11858;

    // 0x142381920: imul rax, rsi
    rax = v11860;

    // 0x142381924: add rax, rcx
    rax = v11879;

    // 0x14238192e: mov rdx, rcx
    rdx = v11893;

    // 0x142381931: imul rdx, qword ptr [rbp - 0x18]
    rdx = v11901;

    // 0x142381946: mov r14, qword ptr [rbp - 0x40]
    r14 = v10358;

    // 0x142381961: mov r15, qword ptr [rbp - 0x68]
    r15 = v10432;

    // 0x14238199d: btr rdi, 0x3f
    rdi = v11999;

    // 0x1423819a5: add rdi, r8
    rdi = v12044;

    // 0x1423819b1: imul rdi, r10
    rdi = v12060;

    // 0x1423819d3: mov rdi, r8
    rdi = v12113;

    // 0x1423819d9: mov r10, qword ptr [rbp - 0x88]
    r10 = v11167;

    // 0x1423819e4: imul r12, rsi
    r12 = v12127;

    // 0x1423819e8: mov r10, qword ptr [rbp - 0x38]
    r10 = v11543;

    // 0x1423819f9: mov rbx, r10
    rbx = v12151;

    // 0x1423819fc: imul rbx, qword ptr [rbp - 0x18]
    rbx = v12163;

    // 0x142381a01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10322;

    // 0x142381a66: btr r8, 0x3f
    r8 = v12261;

    // 0x142381a6b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10295;

    // 0x142381a7f: add rdi, rcx
    rdi = v12311;

    // 0x142381a94: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10653;

    // 0x142381a98: imul rdi, rbx
    rdi = v12351;

    // 0x142381aa6: add rax, r10
    rax = v12405;

    // 0x142381ab3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10926;

    // 0x142381aba: mov r8, rsi
    r8 = v12427;

    // 0x142381abd: xor r8, rdi
    r8 = v12425;

    // 0x142381ac4: mov rcx, r8
    rcx = v12438;

    // 0x142381acb: mov rdx, r8
    rdx = v12438;

    // 0x142381af4: mov r8, rsi
    r8 = v12427;

    // 0x142381af7: xor r8, rdi
    r8 = v12482;

    // 0x142381afe: mov rcx, r8
    rcx = v12493;

    // 0x142381b05: mov rax, r8
    rax = v12493;

    // 0x142381b23: mov r8, rsi
    r8 = v12427;

    // 0x142381b26: mov r14, rsi
    r14 = v12427;

    // 0x142381b29: xor r8, rdi
    r8 = v12540;

    // 0x142381b30: mov rcx, r8
    rcx = v12553;

    // 0x142381b37: mov r10, r8
    r10 = v12553;

    // 0x142381b58: mov r9, rdx
    r9 = v12478;

    // 0x142381b73: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11382;

    // 0x142381b7a: sub r8, rsi
    r8 = v12631;

    // 0x142381b89: imul r8, rax
    r8 = v12635;

    // 0x142381b94: mov r10, rdx
    r10 = v12669;

    // 0x142381b97: sub r10, r12
    r10 = v12671;

    // 0x142381b9a: imul r10, qword ptr [rbp - 8]
    r10 = v12673;

    // 0x142381b9f: mov rax, rdx
    rax = v12669;

    // 0x142381ba2: mov r13, rdx
    r13 = v12669;

    // 0x142381ba5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11356;

    // 0x142381bac: sub rax, rdi
    rax = t121;

    // 0x142381baf: sub rdi, r12
    rdi = v12689;

    // 0x142381bbb: or r11, rcx
    r11 = v12584;

    // 0x142381bcb: mov rdx, r14
    rdx = v12544;

    // 0x142381bce: xor r14, r11
    r14 = v12734;

    // 0x142381bd5: mov rcx, r14
    rcx = v12745;

    // 0x142381bdc: mov r15, r14
    r15 = v12745;

    // 0x142381c0b: imul rax, rcx
    rax = v12691;

    // 0x142381c0f: mov r9, rcx
    r9 = v12817;

    // 0x142381c12: add rax, rdi
    rax = t122;

    // 0x142381c15: sub rax, r10
    rax = t123;

    // 0x142381c1c: mov rcx, rdx
    rcx = v12846;

    // 0x142381c23: sub rcx, r12
    rcx = v12848;

    // 0x142381c29: lea r8, [r10 + r12]
    r8 = v12681;

    // 0x142381c2d: mov r12, qword ptr [rbp - 0x18]
    r12 = v11524;

    // 0x142381c31: imul rax, r12
    rax = v12838;

    // 0x142381c35: add r8, rax
    r8 = t124;

    // 0x142381c38: sub rcx, rax
    rcx = t125;

    // 0x142381c3b: mov r14, qword ptr [rbp - 0x20]
    r14 = v10653;

    // 0x142381c3f: imul rcx, r14
    rcx = v12893;

    // 0x142381c4b: mov rax, r13
    rax = v12687;

    // 0x142381c4e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v11369;

    // 0x142381c55: sub rax, rcx
    rax = t126;

    // 0x142381c58: imul rax, r9
    rax = v12924;

    // 0x142381c5c: mov r8, rdx
    r8 = v12846;

    // 0x142381c5f: mov r15, rdx
    r15 = v12846;

    // 0x142381c62: sub r15, rcx
    r15 = t127;

    // 0x142381c65: mov rdx, rcx
    rdx = v12922;

    // 0x142381c68: sub r15, rax
    r15 = t128;

    // 0x142381c6b: imul r15, qword ptr [rbp - 0x30]
    r15 = v12950;

    // 0x142381c70: mov rcx, rsi
    rcx = v12633;

    // 0x142381c76: sub r13, rsi
    r13 = v12687;

    // 0x142381c79: mov rdi, r13
    rdi = v12972;

    // 0x142381c7c: imul rdi, r9
    rdi = v12980;

    // 0x142381c80: mov rsi, r9
    rsi = v12828;

    // 0x142381c8a: mov r9, rdi
    r9 = v12999;

    // 0x142381c92: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10322;

    // 0x142381ca0: add rax, rdx
    rax = t129;

    // 0x142381ca3: imul r9, r12
    r9 = v13007;

    // 0x142381cae: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10358;

    // 0x142381cb4: mov rdi, rdx
    rdi = v13055;

    // 0x142381cf5: btr rbx, 0x3f
    rbx = v13133;

    // 0x142381d04: add rbx, rcx
    rbx = v13166;

    // 0x142381d0a: mov rdx, r14
    rdx = v12901;

    // 0x142381d0d: imul rbx, r14
    rbx = v13191;

    // 0x142381d1e: mov r14, qword ptr [rbp - 0x58]
    r14 = v10602;

    // 0x142381d3f: mov r9, qword ptr [rbp - 0x88]
    r9 = v11167;

    // 0x142381d4d: mov r10, r9
    r10 = v13247;

    // 0x142381d5d: imul r9, rsi
    r9 = v13259;

    // 0x142381d6e: imul r8, qword ptr [rbp - 8]
    r8 = v13245;

    // 0x142381d83: mov r13, r12
    r13 = v12879;

    // 0x142381d8a: sub rcx, r10
    rcx = v13317;

    // 0x142381d91: add r11, r10
    r11 = v13339;

    // 0x142381d94: imul rcx, rdx
    rcx = v13331;

    // 0x142381ddd: mov r10, rdx
    r10 = v13424;

    // 0x142381de0: imul r8, r12
    r8 = v13406;

    // 0x142381dee: mov r9, qword ptr [rbp - 0xf8]
    r9 = v10945;

    // 0x142381df5: xor r9, rdi
    r9 = v13438;

    // 0x142381dfc: mov rcx, r9
    rcx = v13449;

    // 0x142381e03: mov rdx, r9
    rdx = v13449;

    // 0x142381e33: mov r14, qword ptr [rbp - 0x90]
    r14 = v10926;

    // 0x142381e3a: mov r9, r14
    r9 = v13528;

    // 0x142381e3d: xor r9, r8
    r9 = v13526;

    // 0x142381e44: mov rcx, r9
    rcx = v13539;

    // 0x142381e4b: mov rdi, r9
    rdi = v13539;

    // 0x142381e5f: mov r11, r14
    r11 = v13528;

    // 0x142381e62: xor r11, r10
    r11 = v13568;

    // 0x142381e69: mov rcx, r11
    rcx = v13579;

    // 0x142381e70: mov r12, r11
    r12 = v13579;

    // 0x142381ea2: mov r10, r14
    r10 = v13528;

    // 0x142381ea5: xor r10, r8
    r10 = v13646;

    // 0x142381eac: mov rcx, r10
    rcx = v13657;

    // 0x142381eb3: mov r11, r10
    r11 = v13657;

    // 0x142381f13: mov r10, r14
    r10 = v13528;

    // 0x142381f16: xor r10, r9
    r10 = v13783;

    // 0x142381f1d: mov rcx, r10
    rcx = v13794;

    // 0x142381f24: mov r11, r10
    r11 = v13794;

    // 0x142381f2e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12907;

    // 0x142381f63: mov r10, rcx
    r10 = v13823;

    // 0x142381f66: mov r9, rcx
    r9 = v13823;

    // 0x142381f69: xor r9, rax
    r9 = v13879;

    // 0x142381f70: mov rcx, r9
    rcx = v13892;

    // 0x142381f77: mov rdi, r9
    rdi = v13892;

    // 0x142381f9c: mov r8, r10
    r8 = v13881;

    // 0x142381f9f: xor r8, rsi
    r8 = v13957;

    // 0x142381fa6: mov rcx, r8
    rcx = v13968;

    // 0x142381fad: mov rax, r8
    rax = v13968;

    // 0x142381fcb: mov r8, r10
    r8 = v13881;

    // 0x142381fce: xor r8, rsi
    r8 = v14015;

    // 0x142381fd5: mov rcx, r8
    rcx = v14026;

    // 0x142381fdc: mov r9, r8
    r9 = v14026;

    // 0x142382017: mov r8, r10
    r8 = v13881;

    // 0x14238201a: xor r8, rdi
    r8 = v14098;

    // 0x142382021: mov rcx, r8
    rcx = v14109;

    // 0x142382028: mov r9, r8
    r9 = v14109;

    // 0x142382049: imul r12, rdx
    r12 = v13748;

    // 0x14238205f: mov rsi, r14
    rsi = v13528;

    // 0x142382062: xor rsi, rax
    rsi = v14185;

    // 0x142382069: mov rcx, rsi
    rcx = v14196;

    // 0x142382070: mov rdi, rsi
    rdi = v14196;

    // 0x142382081: mov r9, qword ptr [rbp - 0x10]
    r9 = v12828;

    // 0x1423820b2: imul rax, rdx
    rax = v14305;

    // 0x1423820c1: mov rdx, rdi
    rdx = v14274;

    // 0x1423820d1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v11423;

    // 0x1423820d8: mov rdi, r8
    rdi = v14342;

    // 0x1423820db: xor rdi, rsi
    rdi = v14340;

    // 0x1423820e2: mov rcx, rdi
    rcx = v14353;

    // 0x1423820e9: mov rax, rdi
    rax = v14353;

    // 0x142382111: mov rsi, r8
    rsi = v14342;

    // 0x142382114: mov r10, r8
    r10 = v14342;

    // 0x142382117: xor rsi, rdx
    rsi = v14403;

    // 0x14238211e: mov rcx, rsi
    rcx = v14416;

    // 0x142382125: mov rdi, rsi
    rdi = v14416;

    // 0x142382150: mov rdi, r8
    rdi = v14342;

    // 0x142382153: xor rdi, rsi
    rdi = v14472;

    // 0x14238215a: mov rcx, rdi
    rcx = v14483;

    // 0x142382161: mov r8, rdi
    r8 = v14483;

    // 0x142382182: imul r14, r9
    r14 = v14384;

    // 0x14238218d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10653;

    // 0x1423821aa: imul r14, rdi
    r14 = v14586;

    // 0x1423821c7: mov rdi, r10
    rdi = v14407;

    // 0x1423821ca: xor rdi, rsi
    rdi = v14625;

    // 0x1423821d1: mov rcx, rdi
    rcx = v14636;

    // 0x1423821d8: mov r12, rdi
    r12 = v14636;

    // 0x14238220e: mov rdi, rsi
    rdi = v14709;

    // 0x14238221f: mov rsi, r10
    rsi = v14407;

    // 0x142382222: xor rsi, rdx
    rsi = v14729;

    // 0x142382229: mov rcx, rsi
    rcx = v14740;

    // 0x142382230: mov r8, rsi
    r8 = v14740;

    // 0x14238224b: mov rax, r8
    rax = v14780;

    // 0x14238224e: mov rdx, r11
    rdx = v14576;

    // 0x142382275: mov r11, qword ptr [rbp - 0xa8]
    r11 = v11278;

    // 0x14238227c: mov rsi, r11
    rsi = v14841;

    // 0x14238227f: xor rsi, rax
    rsi = t130;

    // 0x142382282: imul rsi, rax
    rsi = t131;

    // 0x142382286: mov rcx, rsi
    rcx = v14852;

    // 0x142382289: shr rcx, 0x3c
    rcx = t132;

    // 0x14238228d: mov r8, rsi
    r8 = v14852;

    // 0x142382290: shr r8, 0x20
    r8 = t133;

    // 0x142382294: shr r8, cl
    r8 = t134;

    // 0x14238229b: lea rcx, [r14 + r13]
    rcx = v14594;

    // 0x1423822b6: xor r8, rsi
    r8 = t135;

    // 0x1423822b9: imul r8, rax
    r8 = t136;

    // 0x1423822c7: mov rdi, r11
    rdi = v14841;

    // 0x1423822ca: xor rdi, rax
    rdi = t137;

    // 0x1423822cd: imul rdi, rax
    rdi = t138;

    // 0x1423822d1: mov rcx, rdi
    rcx = v14938;

    // 0x1423822d4: shr rcx, 0x3c
    rcx = t139;

    // 0x1423822d8: mov rsi, rdi
    rsi = v14938;

    // 0x1423822db: shr rsi, 0x20
    rsi = t140;

    // 0x1423822df: shr rsi, cl
    rsi = t141;

    // 0x1423822e2: xor rsi, rdi
    rsi = t142;

    // 0x1423822e5: imul rsi, rax
    rsi = t143;

    // 0x1423822e9: xor rsi, r8
    rsi = t144;

    // 0x1423822f6: xor rdi, rsi
    rdi = t145;

    // 0x142382303: mov rdx, r11
    rdx = v14841;

    // 0x142382306: xor rdx, rsi
    rdx = t146;

    // 0x142382309: imul rdx, rsi
    rdx = t147;

    // 0x14238230d: mov rcx, rdx
    rcx = v15005;

    // 0x142382310: shr rcx, 0x3c
    rcx = t148;

    // 0x142382314: mov rax, rdx
    rax = v15005;

    // 0x142382317: shr rax, 0x20
    rax = t149;

    // 0x14238231b: shr rax, cl
    rax = t150;

    // 0x14238231e: xor rax, rdx
    rax = t151;

    // 0x142382321: imul rax, rsi
    rax = t152;

    // 0x142382325: xor rax, r8
    rax = t153;

    // 0x142382332: mov rdx, r11
    rdx = v14841;

    // 0x142382335: xor rdx, r9
    rdx = t154;

    // 0x142382338: imul rdx, r9
    rdx = t155;

    // 0x14238233c: mov rcx, rdx
    rcx = v15063;

    // 0x14238233f: shr rcx, 0x3c
    rcx = t156;

    // 0x142382343: mov rsi, rdx
    rsi = v15063;

    // 0x142382346: shr rsi, 0x20
    rsi = t157;

    // 0x14238234a: shr rsi, cl
    rsi = t158;

    // 0x142382357: xor rcx, rax
    rcx = t159;

    // 0x14238235a: or rcx, rdi
    rcx = t160;

    // 0x14238235d: xor rsi, rdx
    rsi = t161;

    // 0x142382360: imul rsi, r9
    rsi = t162;

    // 0x142382364: xor rsi, r8
    rsi = t163;

    // 0x142382371: xor rax, rsi
    rax = t164;

    // 0x142382374: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10621;

    // 0x14238237a: mov r9, qword ptr [rbp - 0x58]
    r9 = v10602;

    // 0x14238238e: or rax, rcx
    rax = t165;

    // 0x142382391: mov rax, qword ptr [rbp - 0x98]
    rax = v13715;

    // 0x1423823a0: sete dl
    rdx = t166;

    // 0x1423823a3: mov rdi, rdx
    rdi = v15194;

    // 0x1423823b0: mov rdx, r11
    rdx = v14841;

    // 0x1423823b3: xor rdx, rax
    rdx = t167;

    // 0x1423823b6: imul rdx, rax
    rdx = t168;

    // 0x1423823ba: mov rcx, rdx
    rcx = v15209;

    // 0x1423823bd: shr rcx, 0x3c
    rcx = t169;

    // 0x1423823c1: mov rbx, rdx
    rbx = v15209;

    // 0x1423823c4: shr rbx, 0x20
    rbx = t170;

    // 0x1423823c8: shr rbx, cl
    rbx = t171;

    // 0x1423823d5: mov r12, qword ptr [rbp - 0x38]
    r12 = v13359;

    // 0x1423823d9: mov r15, qword ptr [rbp - 0x30]
    r15 = v13478;

    // 0x1423823e3: xor rbx, rdx
    rbx = t172;

    // 0x1423823e6: imul rbx, rax
    rbx = t173;

    // 0x1423823ea: xor rbx, r8
    rbx = t174;

    // 0x1423823f1: mov rax, rbx
    rax = v15273;

    // 0x1423823f4: sub rax, qword ptr [rbp - 0x120]
    rax = t175;

    // 0x1423823fb: sub rax, r14
    rax = t176;

    // 0x1423823fe: sub rax, r13
    rax = v15301;

    // 0x142382401: sub rax, r10
    rax = v15309;

    // 0x14238240e: add rcx, rax
    rcx = t177;

    // 0x142382411: mov rax, qword ptr [rbp - 8]
    rax = v14165;

    // 0x142382431: add rax, r10
    rax = v15361;

    // 0x142382438: mov r14, rdi
    r14 = v15255;

    // 0x14238244c: add rax, rcx
    rax = v15396;

    // 0x14238245d: imul rsi, r11
    rsi = t178;

    // 0x14238246b: imul rdx, r11
    rdx = t179;

    // 0x142382486: mov r9, r8
    r9 = v15444;

    // 0x14238248c: add rsi, r9
    rsi = t180;

    // 0x14238248f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v15456;

    // 0x142382494: mov rax, qword ptr [rbp - 0x18]
    rax = v15181;

    // 0x142382498: lea r10, [r9 + rax]
    r10 = v15448;

    // 0x14238249c: sub r10, rsi
    r10 = t181;

    // 0x14238249f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v14225;

    // 0x1423824a3: imul r10, rbx
    r10 = v15472;

    // 0x1423824a7: add rdi, rsi
    rdi = t182;

    // 0x1423824aa: sub r11, rdi
    r11 = t183;

    // 0x1423824ad: sub r11, r10
    r11 = t184;

    // 0x1423824b0: add r11, r8
    r11 = t185;

    // 0x1423824b3: add rdx, r9
    rdx = t186;

    // 0x1423824b6: sub rdx, rsi
    rdx = t187;

    // 0x1423824b9: sub rdx, r10
    rdx = t188;

    // 0x1423824bc: add rdi, r10
    rdi = t189;

    // 0x1423824bf: mov rsi, r11
    rsi = v15510;

    // 0x1423824c2: imul rsi, qword ptr [rbp - 0x10]
    rsi = v15550;

    // 0x1423824c7: sub rdx, rsi
    rdx = t190;

    // 0x1423824ca: sub r11, rsi
    r11 = t191;

    // 0x1423824cd: add rdi, rsi
    rdi = t192;

    // 0x1423824d0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v14709;

    // 0x1423824d4: mov rax, rsi
    rax = v15580;

    // 0x1423824d7: or rax, qword ptr [rbp - 0x28]
    rax = v14558;

    // 0x1423824e2: imul rdx, rax
    rdx = v15556;

    // 0x1423824e6: sub r11, rdx
    r11 = t193;

    // 0x1423824e9: add rdi, rdx
    rdi = t194;

    // 0x1423824f6: add r8, rdi
    r8 = t195;

    // 0x1423824f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15148;

    // 0x1423824fd: or r14, rdx
    r14 = v15632;

    // 0x142382508: add r8, r11
    r8 = v15624;

    // 0x142382518: mov r12, qword ptr [rbp - 0x168]
    r12 = v11317;

    // 0x14238251f: mov r8d, r12d
    r8 = t196;

    // 0x142382522: and r8d, r10d
    r8 = t197;

    // 0x14238252b: mov ecx, r12d
    rcx = t198;

    // 0x14238252e: and ecx, r15d
    rcx = t199;

    // 0x142382531: add ecx, ecx
    rcx = t200;

    // 0x142382533: add r15d, r12d
    r15 = t201;

    // 0x142382536: and r15d, r10d
    r15 = t202;

    // 0x142382539: neg ecx
    rcx = t203;

    // 0x14238253b: add ecx, r12d
    rcx = t204;

    // 0x14238253e: add ecx, 0x55d2
    rcx = t205;

    // 0x142382544: and ecx, r10d
    rcx = t206;

    // 0x142382547: mov rdi, r12
    rdi = v15677;

    // 0x14238254a: shr rdi, 0x16
    rdi = t207;

    // 0x14238254e: mov r9d, edi
    r9 = t208;

    // 0x142382551: and r9d, r10d
    r9 = t209;

    // 0x142382554: mov r14, r12
    r14 = v15677;

    // 0x142382557: shr r14, 0x15
    r14 = t210;

    // 0x14238255b: and r14d, 0xa1c40
    r14 = t211;

    // 0x142382568: seta r13b
    r13 = t212;

    // 0x14238256f: adc edi, 0x50e20
    rdi = t213;

    // 0x142382575: mov r8d, edi
    r8 = t213;

    // 0x142382578: sub r8d, r14d
    r8 = t214;

    // 0x14238257b: sub r8d, r13d
    r8 = t215;

    // 0x14238257e: mov r15d, r8d
    r15 = t215;

    // 0x142382581: shl r8, 0x16
    r8 = t216;

    // 0x142382585: or rcx, r8
    rcx = t217;

    // 0x142382588: and r15d, r10d
    r15 = t218;

    // 0x14238258b: and edi, r10d
    rdi = t219;

    // 0x14238258e: mov r10, r12
    r10 = v15677;

    // 0x142382591: shr r10, 0x2c
    r10 = t220;

    // 0x142382595: mov r8, r12
    r8 = v15677;

    // 0x142382598: shr r8, 0x2b
    r8 = t221;

    // 0x14238259c: and r8d, 0x859a4
    r8 = t222;

    // 0x1423825a6: or r14d, r13d
    r14 = t223;

    // 0x1423825a9: sete r11b
    r11 = t224;

    // 0x1423825ad: and r11d, r13d
    r11 = t225;

    // 0x1423825b6: seta r14b
    r14 = t226;

    // 0x1423825ba: or r14d, r11d
    r14 = t227;

    // 0x1423825bd: or r14d, r8d
    r14 = t228;

    // 0x1423825c3: adc r10d, 0
    r10 = t229;

    // 0x1423825c7: sub r10d, r14d
    r10 = t230;

    // 0x1423825d4: and rdi, rcx
    rdi = t231;

    // 0x1423825d7: add r10d, 0x42cd2
    r10 = t232;

    // 0x1423825de: shl r10, 0x2c
    r10 = t233;

    // 0x1423825e2: or rdi, r10
    rdi = t234;

    // 0x1423825e5: mov rax, qword ptr [rbp - 0xb8]
    rax = v11291;

    // 0x1423825ec: sub rax, rdi
    rax = t235;

    // 0x1423825ef: mov r8, rax
    r8 = v16031;

    // 0x1423825f2: mov r11, rax
    r11 = v16031;

    // 0x1423825f5: imul r8, qword ptr [rbp - 0x40]
    r8 = v16039;

    // 0x1423825fa: mov r9, qword ptr [rbp - 0x48]
    r9 = v12907;

    // 0x1423825fe: sub r9, rdi
    r9 = t236;

    // 0x142382601: lea rcx, [r8 + rdi]
    rcx = t237;

    // 0x142382605: sub r9, r8
    r9 = t238;

    // 0x142382608: sub r11, r8
    r11 = t239;

    // 0x14238260b: imul r9, rbx
    r9 = v16059;

    // 0x14238260f: add rcx, r9
    rcx = t240;

    // 0x142382612: sub r11, r9
    r11 = t241;

    // 0x142382615: mov rax, qword ptr [rbp - 0x28]
    rax = v14558;

    // 0x142382619: or rax, rdx
    rax = v16095;

    // 0x14238261c: or rax, qword ptr [rbp - 0x70]
    rax = v16097;

    // 0x142382620: mov r13, qword ptr [rbp - 0x10]
    r13 = v14245;

    // 0x14238262b: mov rdx, rax
    rdx = v16113;

    // 0x14238262e: or rdx, rsi
    rdx = v16131;

    // 0x142382638: imul r11, rdx
    r11 = v16087;

    // 0x14238263c: add r11, rcx
    r11 = t242;

    // 0x14238263f: mov rdx, r11
    rdx = v16155;

    // 0x142382642: mov rax, qword ptr [rbp - 0x58]
    rax = v10602;

    // 0x14238264a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11304;

    // 0x142382651: mov rax, qword ptr [rbp - 0x78]
    rax = v12469;

    // 0x142382655: sub rdi, rax
    rdi = v16171;

    // 0x142382662: mov r8, qword ptr [rbp - 0x140]
    r8 = v14685;

    // 0x14238267e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15634;

    // 0x142382682: or r8, rcx
    r8 = v16219;

    // 0x142382690: add rdi, rax
    rdi = v16173;

    // 0x142382693: mov rsi, r12
    rsi = v15677;

    // 0x142382696: mov rax, qword ptr [rbp - 0x160]
    rax = v12283;

    // 0x14238269d: sub rsi, rax
    rsi = v16251;

    // 0x1423826a4: add rsi, rax
    rsi = v16253;

    // 0x1423826b5: mov r11, qword ptr [rbp - 0x50]
    r11 = v10295;

    // 0x1423826c0: mov r14, qword ptr [rbp - 0x150]
    r14 = v13859;

    // 0x1423826d5: mov r14, qword ptr [rbp - 0x178]
    r14 = v11456;

    // 0x1423826dc: or r14, qword ptr [rbp - 0x180]
    r14 = v11203;

    // 0x1423826e3: mov r12, qword ptr [rbp - 0xf0]
    r12 = v8816;

    // 0x1423826ea: mov r14, qword ptr [rbp - 8]
    r14 = v15404;

    // 0x1423826f2: mov r14, qword ptr [rbp - 0x98]
    r14 = v15656;

    // 0x14238271a: mov rdi, r15
    rdi = v16389;

    // 0x14238271d: or rdi, r13
    rdi = v16396;

    // 0x142382720: mov r14, r13
    r14 = v16111;

    // 0x142382723: imul rdi, r11
    rdi = v16279;

    // 0x142382731: mov rdx, rdi
    rdx = v16407;

    // 0x142382757: mov r10, qword ptr [rbp - 0xa8]
    r10 = v15584;

    // 0x14238275e: imul r9, r10
    r9 = v16441;

    // 0x142382765: mov rdi, r11
    rdi = v16449;

    // 0x14238276f: mov r11, rcx
    r11 = v16219;

    // 0x142382772: add rdi, rdx
    rdi = v16463;

    // 0x14238277d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v11343;

    // 0x142382784: sub rdx, rax
    rdx = v16506;

    // 0x142382787: mov r8, qword ptr [rbp - 0x40]
    r8 = v13928;

    // 0x14238278b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16113;

    // 0x14238278f: or rcx, r8
    rcx = v16518;

    // 0x142382792: or rcx, qword ptr [rbp - 0x20]
    rcx = v16520;

    // 0x142382799: imul rdx, rcx
    rdx = v16508;

    // 0x14238279d: add rdx, rax
    rdx = v16541;

    // 0x1423827a8: mov r13, qword ptr [rbp - 0x90]
    r13 = v10926;

    // 0x1423827af: mov rsi, qword ptr [rbp - 0x170]
    rsi = v11845;

    // 0x1423827b6: sub r13, rsi
    r13 = v16564;

    // 0x1423827b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11395;

    // 0x1423827c0: sub rdx, qword ptr [rbp - 0x48]
    rdx = v16576;

    // 0x1423827cb: imul rdx, r8
    rdx = v16578;

    // 0x1423827df: imul rax, r8
    rax = v16603;

    // 0x1423827f1: imul rdi, r8
    rdi = v16626;

    // 0x1423827ff: mov rax, qword ptr [rbp - 0xe0]
    rax = v11382;

    // 0x14238280d: sub r9, rsi
    r9 = v16652;

    // 0x142382810: sub r9, r8
    r9 = v16656;

    // 0x142382813: sub r13, r8
    r13 = v16568;

    // 0x142382816: add r8, rsi
    r8 = v16566;

    // 0x142382819: mov rbx, r10
    rbx = v16457;

    // 0x142382820: add r8, r9
    r8 = v16690;

    // 0x142382823: sub r13, r9
    r13 = v16672;

    // 0x14238282a: add r13, r8
    r13 = v16694;

    // 0x142382835: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v12699;

    // 0x14238283d: add rcx, qword ptr [rbp - 0x78]
    rcx = v16733;

    // 0x142382849: mov r8, qword ptr [rbp - 0xe8]
    r8 = v11369;

    // 0x142382850: mov r9, qword ptr [rbp - 0xd8]
    r9 = v11423;

    // 0x142382857: sub r8, r9
    r8 = v16756;

    // 0x142382862: add r8, r9
    r8 = v16758;

    // 0x142382865: mov r11, r8
    r11 = v16772;

    // 0x142382872: mov r13, qword ptr [rbp - 0xf8]
    r13 = v10945;

    // 0x142382879: mov r9, r13
    r9 = v16784;

    // 0x14238287c: xor r9, r8
    r9 = v16782;

    // 0x142382883: mov rcx, r9
    rcx = v16795;

    // 0x14238288a: mov r10, r9
    r10 = v16795;

    // 0x1423828a6: xor r13, r11
    r13 = v16835;

    // 0x1423828ad: mov rcx, r13
    rcx = v16844;

    // 0x1423828b4: mov r14, r13
    r14 = v16844;

    // 0x142382902: mov r13, qword ptr [rbp - 0x90]
    r13 = v10926;

    // 0x142382909: mov r11, r13
    r11 = v16925;

    // 0x14238290c: xor r11, r10
    r11 = v16923;

    // 0x142382913: mov rcx, r11
    rcx = v16936;

    // 0x14238291a: mov r14, r11
    r14 = v16936;

    // 0x142382935: mov r11, r13
    r11 = v16925;

    // 0x142382938: xor r11, r10
    r11 = v16976;

    // 0x14238293f: mov rcx, r11
    rcx = v16987;

    // 0x142382942: mov r13, r11
    r13 = v16987;

    // 0x14238294d: shr r11, cl
    r11 = v17002;

    // 0x14238298c: add rax, r10
    rax = v17059;

    // 0x142382996: mov r11, r9
    r11 = v16919;

    // 0x142382999: sub r11, r15
    r11 = v17081;

    // 0x14238299f: mov r13, qword ptr [rbp - 0x10]
    r13 = v14245;

    // 0x1423829a7: sub rsi, rcx
    rsi = v16566;

    // 0x1423829aa: add rsi, r9
    rsi = v16919;

    // 0x1423829ad: sub rsi, r15
    rsi = v17113;

    // 0x1423829b3: sub rax, rcx
    rax = v17069;

    // 0x1423829b6: sub rax, r15
    rax = v17137;

    // 0x1423829b9: add r15, r8
    r15 = v16913;

    // 0x1423829bc: add r15, rcx
    r15 = v17153;

    // 0x1423829c3: sub rax, rsi
    rax = v17145;

    // 0x1423829c6: add r15, rsi
    r15 = v17161;

    // 0x1423829d6: mov r14, qword ptr [rbp - 0x38]
    r14 = v15634;

    // 0x1423829de: add rcx, rax
    rcx = v17201;

    // 0x1423829e9: mov r8, qword ptr [rbp - 0x100]
    r8 = v11304;

    // 0x1423829f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12907;

    // 0x1423829f4: sub r8, rcx
    r8 = v17224;

    // 0x1423829f7: add rcx, rdx
    rcx = v16597;

    // 0x1423829fa: sub r8, rdx
    r8 = t243;

    // 0x1423829fd: mov r9, qword ptr [rbp - 0xd0]
    r9 = v16578;

    // 0x142382a07: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14225;

    // 0x142382a0b: imul r8, rsi
    r8 = v17244;

    // 0x142382a0f: add rcx, r8
    rcx = t244;

    // 0x142382a12: sub r9, r8
    r9 = t245;

    // 0x142382a15: imul r9, qword ptr [rbp - 0xb8]
    r9 = v17276;

    // 0x142382a1d: add r9, rcx
    r9 = t246;

    // 0x142382a28: mov r11, qword ptr [rbp - 0x88]
    r11 = v13508;

    // 0x142382a2f: mov rax, qword ptr [rbp - 0xb0]
    rax = v14274;

    // 0x142382a46: imul rcx, r13
    rcx = v17321;

    // 0x142382a4a: mov r10, qword ptr [rbp - 0x108]
    r10 = v11265;

    // 0x142382a54: mov rax, qword ptr [rbp - 0x18]
    rax = v15181;

    // 0x142382a6b: imul rdx, rbx
    rdx = v17363;

    // 0x142382a79: mov rax, qword ptr [rbp - 0x58]
    rax = v10602;

    // 0x142382aad: add rcx, r9
    rcx = v17446;

    // 0x142382ac5: mov r11, qword ptr [rbp - 0x110]
    r11 = v11330;

    // 0x142382acc: mov r8, r10
    r8 = v17333;

    // 0x142382af4: add r8, qword ptr [rbp - 0x30]
    r8 = t247;

    // 0x142382af8: sub r8, r9
    r8 = v17522;

    // 0x142382b05: add r10, r8
    r10 = t248;

    // 0x142382b0d: add r9, rcx
    r9 = v17471;

    // 0x142382b1d: add rcx, r10
    rcx = v17562;

    // 0x142382b3e: add rdx, rcx
    rdx = v17492;

    // 0x142382b56: imul rcx, rsi
    rcx = v17624;

    // 0x142382b6a: imul rdx, r13
    rdx = v17646;

    // 0x142382b7e: imul r8, rbx
    r8 = v17668;

    // 0x142382b96: mov rax, qword ptr [rbp - 0x50]
    rax = v16611;

    // 0x142382ba6: add rax, r9
    rax = v17728;

    // 0x142382bc1: pop rbp
    rbp = v10268;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v17570;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v17603;

    // 0x14038d65a: mov rsp, r12
    rsp = v16319;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t249;
    zmm0 = t250;
    zmm0 = t251;
    zmm0 = t252;
    zmm0 = t253;
    zmm0 = t254;
    zmm0 = t255;

    // 0x14038d691: mov r12, rsp
    r12 = v18579;

    // 0x14187ccde: mov rbp, rsp
    rbp = v18671;

    // 0x14187cce1: sub rsp, 0x138
    rsp = 0x7fff001fed78;

    // 0x14187ccf0: mov r10, qword ptr [r12 + 0x100]
    r10 = v16737;

    // 0x14187ccff: sub rax, r10
    rax = t256;

    // 0x14187cd0c: mov rdx, rcx
    rdx = v18693;

    // 0x14187cd0f: mov r9, rcx
    r9 = v18693;

    // 0x14187cd12: xor rdx, rdi
    rdx = v18707;

    // 0x14187cd19: mov rcx, rdx
    rcx = v18720;

    // 0x14187cd20: mov rsi, rdx
    rsi = v18720;

    // 0x14187cd37: mov rdx, r9
    rdx = v18711;

    // 0x14187cd3a: xor r9, r8
    r9 = v18756;

    // 0x14187cd41: mov rcx, r9
    rcx = v18767;

    // 0x14187cd48: mov r11, r9
    r11 = v18767;

    // 0x14187cd83: mov rsi, rdx
    rsi = v18758;

    // 0x14187cd86: mov r9, rdx
    r9 = v18758;

    // 0x14187cd8d: xor rsi, rcx
    rsi = v18847;

    // 0x14187cd94: mov rdx, rcx
    rdx = v18847;

    // 0x14187cd97: mov rcx, rsi
    rcx = v18871;

    // 0x14187cd9e: mov r8, rsi
    r8 = v18871;

    // 0x14187cdd2: or rcx, rdi
    rcx = v18827;

    // 0x14187cde3: mov r8, r9
    r8 = v18851;

    // 0x14187cde6: xor r8, rdi
    r8 = v18976;

    // 0x14187cded: mov rcx, r8
    rcx = v18987;

    // 0x14187cdf4: mov r9, r8
    r9 = v18987;

    // 0x14187ce17: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v18632;

    // 0x14187ce38: imul rax, rcx
    rax = v18699;

    // 0x14187ce72: mov rcx, rdx
    rcx = v19152;

    // 0x14187ce75: sub rcx, r10
    rcx = t257;

    // 0x14187ce78: sub rcx, rax
    rcx = t258;

    // 0x14187ce7b: add rax, r10
    rax = t259;

    // 0x14187ce7e: mov r11, r10
    r11 = v18695;

    // 0x14187ce88: imul rcx, rsi
    rcx = v19164;

    // 0x14187ce8c: mov rsi, qword ptr [r12]
    rsi = v18611;

    // 0x14187ce94: mov rsi, qword ptr [r12 + 8]
    rsi = v16334;

    // 0x14187ce9d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v16163;

    // 0x14187ced9: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v16545;

    // 0x14187cf06: mov rsi, qword ptr [r12 + 0x170]
    rsi = v17288;

    // 0x14187cf4b: mov r12, rsi
    r12 = v19392;

    // 0x14187cf52: mov rdi, rdx
    rdi = v19152;

    // 0x14187cf55: mov rdx, r8
    rdx = v19273;

    // 0x14187cf5b: mov rcx, rdi
    rcx = v19411;

    // 0x14187cf6e: mov rsi, r9
    rsi = v19109;

    // 0x14187cf71: or rsi, r12
    rsi = v19394;

    // 0x14187cf74: imul r8, rsi
    r8 = v19431;

    // 0x14187cf99: mov rcx, rdi
    rcx = v19411;

    // 0x14187cfac: imul r8, rsi
    r8 = v19502;

    // 0x14187cfd1: mov rcx, rdi
    rcx = v19411;

    // 0x14187cfe4: imul r8, rsi
    r8 = v19564;

    // 0x14187d009: mov rcx, rdi
    rcx = v19411;

    // 0x14187d01c: imul r8, rsi
    r8 = v19626;

    // 0x14187d041: mov rcx, rdi
    rcx = v19411;

    // 0x14187d054: imul r8, rsi
    r8 = v19688;

    // 0x14187d07d: mov rax, rdi
    rax = v19411;

    // 0x14187d0ba: imul r8, rsi
    r8 = v19761;

    // 0x14187d0d3: mov r10, qword ptr [rbp - 0x48]
    r10 = v19275;

    // 0x14187d0da: mov r9, r8
    r9 = v19834;

    // 0x14187d0ed: imul r11, rsi
    r11 = v19854;

    // 0x14187d122: imul rcx, rsi
    rcx = v19914;

    // 0x14187d158: mov r9, rax
    r9 = v19982;

    // 0x14187d171: add rax, r8
    rax = v20009;

    // 0x14187d188: lea rax, [r8 + rax*8]
    rax = v20039;

    // 0x14187d1a9: mov r9, rcx
    r9 = v20082;

    // 0x14187d1ac: mov rdx, rcx
    rdx = v20082;

    // 0x14187d1b6: mov rcx, r9
    rcx = v20097;

    // 0x14187d1bd: mov r8, r9
    r8 = v20097;

    // 0x14187d1d8: mov r11, rdx
    r11 = v20088;

    // 0x14187d1e2: mov rcx, r11
    rcx = v20148;

    // 0x14187d1e9: mov r10, r11
    r10 = v20148;

    // 0x14187d207: mov r11, rdx
    r11 = v20088;

    // 0x14187d215: mov rcx, r11
    rcx = v20217;

    // 0x14187d21c: mov rbx, r11
    rbx = v20217;

    // 0x14187d251: mov r8, r14
    r8 = v20282;

    // 0x14187d254: mov rax, qword ptr [rbp - 0x30]
    rax = v19210;

    // 0x14187d258: sub r8, rax
    r8 = t260;

    // 0x14187d26d: mov r11, rdx
    r11 = v20088;

    // 0x14187d277: mov rcx, r11
    rcx = v20323;

    // 0x14187d27e: mov r13, r11
    r13 = v20323;

    // 0x14187d285: shr r13, cl
    r13 = v20338;

    // 0x14187d2cb: mov rcx, rdx
    rcx = v20419;

    // 0x14187d2ce: sub rcx, rax
    rcx = t261;

    // 0x14187d2d1: sub rcx, r8
    rcx = v20423;

    // 0x14187d2d4: add r8, rax
    r8 = v20286;

    // 0x14187d2d7: imul rcx, rsi
    rcx = v20431;

    // 0x14187d2df: mov r8, r14
    r8 = v20282;

    // 0x14187d2e2: mov r9, r14
    r9 = v20282;

    // 0x14187d2e5: mov rax, qword ptr [rbp - 0x40]
    rax = v19327;

    // 0x14187d2e9: sub r9, rax
    r9 = t262;

    // 0x14187d2f0: mov rcx, rdx
    rcx = v20419;

    // 0x14187d2f3: sub rcx, rax
    rcx = t263;

    // 0x14187d2f6: sub rcx, r9
    rcx = v20482;

    // 0x14187d2f9: mov r14, r9
    r14 = v20476;

    // 0x14187d2fc: imul rcx, rsi
    rcx = v20490;

    // 0x14187d314: mov rax, qword ptr [rbp - 0x38]
    rax = v19409;

    // 0x14187d32c: imul rsi, qword ptr [rbp - 8]
    rsi = v20544;

    // 0x14187d339: mov r9, r8
    r9 = v20558;

    // 0x14187d33c: mov r8, rcx
    r8 = v20536;

    // 0x14187d342: add r8, r9
    r8 = v20566;

    // 0x14187d355: mov rax, qword ptr [rbp - 0x20]
    rax = v19139;

    // 0x14187d359: imul r8, rax
    r8 = v20582;

    // 0x14187d363: imul rcx, qword ptr [rbp - 0x10]
    rcx = v20628;

    // 0x14187d3ad: mov r9, rdx
    r9 = v20713;

    // 0x14187d3b0: imul rdi, rax
    rdi = v20695;

    // 0x14187d3be: mov rbx, qword ptr [rbp - 0x58]
    rbx = v18758;

    // 0x14187d3c2: mov r8, rbx
    r8 = v20729;

    // 0x14187d3c5: xor r8, rsi
    r8 = v20727;

    // 0x14187d3cc: mov rcx, r8
    rcx = v20740;

    // 0x14187d3d3: mov rdx, r8
    rdx = v20740;

    // 0x14187d3f2: mov r9, rdx
    r9 = v20799;

    // 0x14187d406: mov rdi, rbx
    rdi = v20729;

    // 0x14187d409: xor rdi, rsi
    rdi = v20819;

    // 0x14187d410: mov rcx, rdi
    rcx = v20830;

    // 0x14187d417: mov rdx, rdi
    rdx = v20830;

    // 0x14187d42b: mov r11, rbx
    r11 = v20729;

    // 0x14187d42e: xor r11, r8
    r11 = v20859;

    // 0x14187d435: mov rcx, r11
    rcx = v20870;

    // 0x14187d43c: mov r13, r11
    r13 = v20870;

    // 0x14187d454: add r14, qword ptr [rbp - 0x40]
    r14 = v19327;

    // 0x14187d45f: mov rdi, r15
    rdi = v19051;

    // 0x14187d4a3: mov r11, rbx
    r11 = v20729;

    // 0x14187d4a6: xor r11, r8
    r11 = v21005;

    // 0x14187d4ad: mov rcx, r11
    rcx = v21016;

    // 0x14187d4b4: mov r13, r11
    r13 = v21016;

    // 0x14187d4df: xor rbx, r11
    rbx = v21072;

    // 0x14187d4e6: mov rcx, rbx
    rcx = v21081;

    // 0x14187d4ed: mov r13, rbx
    r13 = v21081;

    // 0x14187d527: imul rsi, rax
    rsi = v20961;

    // 0x14187d52d: mov r15, rdi
    r15 = v20942;

    // 0x14187d537: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19139;

    // 0x14187d54e: imul r8, rax
    r8 = v21230;

    // 0x14187d55c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20088;

    // 0x14187d567: mov rcx, rdx
    rcx = v21253;

    // 0x14187d56e: mov r9, rdx
    r9 = v21253;

    // 0x14187d58c: mov rax, r9
    rax = v21301;

    // 0x14187d5a9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v19288;

    // 0x14187d5b0: mov r11, rdi
    r11 = v21341;

    // 0x14187d5b3: xor r11, r13
    r11 = t264;

    // 0x14187d5b6: imul r11, r13
    r11 = t265;

    // 0x14187d5ba: mov rcx, r11
    rcx = v21352;

    // 0x14187d5bd: shr rcx, 0x3c
    rcx = t266;

    // 0x14187d5c1: mov rdx, r11
    rdx = v21352;

    // 0x14187d5c4: shr rdx, 0x20
    rdx = t267;

    // 0x14187d5c8: shr rdx, cl
    rdx = t268;

    // 0x14187d5d5: mov rax, rdi
    rax = v21341;

    // 0x14187d5d8: xor rax, r10
    rax = t269;

    // 0x14187d5db: imul rax, r10
    rax = t270;

    // 0x14187d5df: mov rcx, rax
    rcx = v21392;

    // 0x14187d5e2: shr rcx, 0x3c
    rcx = t271;

    // 0x14187d5e6: mov rsi, rax
    rsi = v21392;

    // 0x14187d5e9: shr rsi, 0x20
    rsi = t272;

    // 0x14187d5ed: shr rsi, cl
    rsi = t273;

    // 0x14187d5f0: xor rdx, r11
    rdx = t274;

    // 0x14187d5f3: imul rdx, r13
    rdx = t275;

    // 0x14187d5f7: xor rsi, rax
    rsi = t276;

    // 0x14187d5fa: imul rsi, r10
    rsi = t277;

    // 0x14187d5fe: xor rdx, rsi
    rdx = t278;

    // 0x14187d60b: xor rax, rdx
    rax = t279;

    // 0x14187d618: mov r10, rdi
    r10 = v21341;

    // 0x14187d61b: xor r10, rdx
    r10 = t280;

    // 0x14187d61e: imul r10, rdx
    r10 = t281;

    // 0x14187d622: mov rcx, r10
    rcx = v21470;

    // 0x14187d625: shr rcx, 0x3c
    rcx = t282;

    // 0x14187d629: mov r11, r10
    r11 = v21470;

    // 0x14187d62c: shr r11, 0x20
    r11 = t283;

    // 0x14187d630: shr r11, cl
    r11 = t284;

    // 0x14187d633: xor r11, r10
    r11 = t285;

    // 0x14187d636: imul r11, rdx
    r11 = t286;

    // 0x14187d63a: xor r11, rsi
    r11 = t287;

    // 0x14187d647: xor rcx, r11
    rcx = t288;

    // 0x14187d655: or rcx, rax
    rcx = t289;

    // 0x14187d658: sete al
    rax = t290;

    // 0x14187d665: mov r10, rdi
    r10 = v21341;

    // 0x14187d668: xor r10, rdx
    r10 = t291;

    // 0x14187d66b: imul r10, rdx
    r10 = t292;

    // 0x14187d66f: mov rcx, r10
    rcx = v21568;

    // 0x14187d672: shr rcx, 0x3c
    rcx = t293;

    // 0x14187d676: mov r11, r10
    r11 = v21568;

    // 0x14187d679: shr r11, 0x20
    r11 = t294;

    // 0x14187d67d: shr r11, cl
    r11 = t295;

    // 0x14187d680: mov rcx, qword ptr [rbp - 0x90]
    rcx = v20500;

    // 0x14187d687: mov r12, qword ptr [rbp - 0x80]
    r12 = v20921;

    // 0x14187d68f: xor r11, r10
    r11 = t296;

    // 0x14187d692: imul r11, rdx
    r11 = t297;

    // 0x14187d696: and bl, al
    rbx = t298;

    // 0x14187d698: xor r11, rsi
    r11 = t299;

    // 0x14187d6aa: sete cl
    rcx = t300;

    // 0x14187d6ad: mov rdx, rcx
    rdx = v21650;

    // 0x14187d6ba: mov r10, rdi
    r10 = v21341;

    // 0x14187d6bd: xor r10, rax
    r10 = t301;

    // 0x14187d6c0: imul r10, rax
    r10 = t302;

    // 0x14187d6c4: mov rcx, r10
    rcx = v21665;

    // 0x14187d6c7: shr rcx, 0x3c
    rcx = t303;

    // 0x14187d6cb: mov rdi, r10
    rdi = v21665;

    // 0x14187d6ce: shr rdi, 0x20
    rdi = t304;

    // 0x14187d6d2: shr rdi, cl
    rdi = t305;

    // 0x14187d6d5: movzx ecx, bl
    rcx = t306;

    // 0x14187d6d8: and edx, ecx
    rdx = t307;

    // 0x14187d6da: mov r12, rdx
    r12 = v21699;

    // 0x14187d6dd: xor rdi, r10
    rdi = t308;

    // 0x14187d6e0: imul rdi, rax
    rdi = t309;

    // 0x14187d6e4: xor rdi, rsi
    rdi = t310;

    // 0x14187d6e7: sub rdi, r8
    rdi = t311;

    // 0x14187d6ea: sub rdi, r9
    rdi = v21726;

    // 0x14187d6f7: mov r10, qword ptr [rbp - 0x60]
    r10 = v19223;

    // 0x14187d6fb: mov rsi, r10
    rsi = v21744;

    // 0x14187d6fe: xor rsi, rax
    rsi = t312;

    // 0x14187d701: imul rsi, rax
    rsi = t313;

    // 0x14187d705: mov rcx, rsi
    rcx = v21755;

    // 0x14187d708: shr rcx, 0x3c
    rcx = t314;

    // 0x14187d70c: mov rdx, rsi
    rdx = v21755;

    // 0x14187d70f: shr rdx, 0x20
    rdx = t315;

    // 0x14187d713: shr rdx, cl
    rdx = t316;

    // 0x14187d720: add r11, rdi
    r11 = t317;

    // 0x14187d723: xor rdx, rsi
    rdx = t318;

    // 0x14187d726: imul rdx, rax
    rdx = t319;

    // 0x14187d734: mov rsi, r10
    rsi = v21744;

    // 0x14187d737: xor rsi, rax
    rsi = t320;

    // 0x14187d73a: imul rsi, rax
    rsi = t321;

    // 0x14187d73e: mov rcx, rsi
    rcx = v21816;

    // 0x14187d741: shr rcx, 0x3c
    rcx = t322;

    // 0x14187d745: mov rbx, rsi
    rbx = v21816;

    // 0x14187d748: shr rbx, 0x20
    rbx = t323;

    // 0x14187d74c: shr rbx, cl
    rbx = t324;

    // 0x14187d74f: xor rbx, rsi
    rbx = t325;

    // 0x14187d752: imul rbx, rax
    rbx = t326;

    // 0x14187d756: xor rdx, rbx
    rdx = t327;

    // 0x14187d763: xor rax, rdx
    rax = t328;

    // 0x14187d770: mov rdi, r10
    rdi = v21744;

    // 0x14187d773: xor rdi, rsi
    rdi = t329;

    // 0x14187d776: imul rdi, rsi
    rdi = t330;

    // 0x14187d77a: mov rcx, rdi
    rcx = v21883;

    // 0x14187d77d: shr rcx, 0x3c
    rcx = t331;

    // 0x14187d781: mov rdx, rdi
    rdx = v21883;

    // 0x14187d784: shr rdx, 0x20
    rdx = t332;

    // 0x14187d788: shr rdx, cl
    rdx = t333;

    // 0x14187d78b: xor rdx, rdi
    rdx = t334;

    // 0x14187d78e: imul rdx, rsi
    rdx = t335;

    // 0x14187d792: xor rdx, rbx
    rdx = t336;

    // 0x14187d79f: mov rdi, r10
    rdi = v21744;

    // 0x14187d7a2: mov r14, r10
    r14 = v21744;

    // 0x14187d7a5: xor rdi, rsi
    rdi = t337;

    // 0x14187d7a8: imul rdi, rsi
    rdi = t338;

    // 0x14187d7ac: mov rcx, rdi
    rcx = v21943;

    // 0x14187d7af: shr rcx, 0x3c
    rcx = t339;

    // 0x14187d7b3: mov r10, rdi
    r10 = v21943;

    // 0x14187d7b6: shr r10, 0x20
    r10 = t340;

    // 0x14187d7ba: shr r10, cl
    r10 = t341;

    // 0x14187d7c7: xor rcx, rdx
    rcx = t342;

    // 0x14187d7ca: or rcx, rax
    rcx = t343;

    // 0x14187d7cd: xor r10, rdi
    r10 = t344;

    // 0x14187d7d0: imul r10, rsi
    r10 = t345;

    // 0x14187d7d4: xor r10, rbx
    r10 = t346;

    // 0x14187d7e1: xor rsi, r10
    rsi = t347;

    // 0x14187d7e4: imul r11, r12
    r11 = t348;

    // 0x14187d7e8: mov r10, qword ptr [rbp - 0x10]
    r10 = v19392;

    // 0x14187d7f2: lea rax, [r9 + r11]
    rax = v22015;

    // 0x14187d7f6: add rax, r8
    rax = t349;

    // 0x14187d803: sub rdx, rax
    rdx = t350;

    // 0x14187d80a: imul rdx, r15
    rdx = v22042;

    // 0x14187d80e: or rsi, rcx
    rsi = t351;

    // 0x14187d816: sete dil
    rdi = t352;

    // 0x14187d81a: and edi, r10d
    rdi = t353;

    // 0x14187d81d: mov rsi, r14
    rsi = v21934;

    // 0x14187d82a: xor rsi, r10
    rsi = t354;

    // 0x14187d82d: imul rsi, r10
    rsi = t355;

    // 0x14187d831: mov rcx, rsi
    rcx = v22086;

    // 0x14187d834: shr rcx, 0x3c
    rcx = t356;

    // 0x14187d838: mov r13, rsi
    r13 = v22086;

    // 0x14187d83b: shr r13, 0x20
    r13 = t357;

    // 0x14187d83f: shr r13, cl
    r13 = t358;

    // 0x14187d842: xor r13, rsi
    r13 = t359;

    // 0x14187d845: imul r13, r10
    r13 = t360;

    // 0x14187d849: xor r13, rbx
    r13 = t361;

    // 0x14187d84c: sub r13, r8
    r13 = t362;

    // 0x14187d84f: sub r13, r9
    r13 = v22133;

    // 0x14187d852: sub r13, r11
    r13 = t363;

    // 0x14187d855: sub r13, rdx
    r13 = t364;

    // 0x14187d862: add rcx, r13
    rcx = t365;

    // 0x14187d865: add rax, qword ptr [rbp - 0x70]
    rax = t366;

    // 0x14187d869: add rax, rdx
    rax = t367;

    // 0x14187d876: add rdx, rax
    rdx = t368;

    // 0x14187d879: imul rcx, rdi
    rcx = t369;

    // 0x14187d87d: add rdx, rcx
    rdx = t370;

    // 0x14187d889: mov r10, qword ptr [rbp - 0x68]
    r10 = v19249;

    // 0x14187d8b5: mov rdx, r10
    rdx = v22226;

    // 0x14187d8c0: mov rax, r10
    rax = v22226;

    // 0x14187d8f7: mov rbx, r10
    rbx = v22226;

    // 0x14187d8fa: mov r8, r10
    r8 = v22226;

    // 0x14187d919: mov r10, qword ptr [rbp - 0xa0]
    r10 = v20648;

    // 0x14187d920: mov r14, qword ptr [rbp - 0x98]
    r14 = v20769;

    // 0x14187d971: mov r11, qword ptr [rbp - 0x30]
    r11 = v19210;

    // 0x14187d975: mov rdx, r11
    rdx = v22560;

    // 0x14187d978: imul rdx, r14
    rdx = t371;

    // 0x14187d97c: sub rdx, rax
    rdx = t372;

    // 0x14187d97f: imul rdx, qword ptr [rbp - 0x18]
    rdx = v22568;

    // 0x14187d984: add rdx, rax
    rdx = t373;

    // 0x14187d987: mov rsi, qword ptr [rbp - 0x38]
    rsi = v19409;

    // 0x14187d98b: sub rsi, rdx
    rsi = t374;

    // 0x14187d98e: add rsi, -0x60
    rsi = t375;

    // 0x14187d992: imul rsi, qword ptr [rbp - 8]
    rsi = v22598;

    // 0x14187d9a1: mov r10, qword ptr [rbp - 0x28]
    r10 = v20088;

    // 0x14187d9a5: mov r9, r10
    r9 = v22612;

    // 0x14187d9af: mov rcx, r9
    rcx = v22623;

    // 0x14187d9b6: mov r8, r9
    r8 = v22623;

    // 0x14187d9c0: add rsi, rdx
    rsi = t376;

    // 0x14187d9cd: mov rdx, r10
    rdx = v22612;

    // 0x14187d9d7: mov rcx, rdx
    rcx = v22671;

    // 0x14187d9de: mov r10, rdx
    r10 = v22671;

    // 0x14187d9f6: xor r10, r8
    r10 = 0x959341b9885769c8;

    // 0x14187da01: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v19944;

    // 0x14187da50: mov r14, rdi
    r14 = v22068;

    // 0x14187da53: or r14, r15
    r14 = t377;

    // 0x14187da56: sub rax, rsi
    rax = t378;

    // 0x14187da59: mov r13, qword ptr [rbp - 0x50]
    r13 = v21526;

    // 0x14187da61: sub r11, rsi
    r11 = t379;

    // 0x14187da64: add rsi, rax
    rsi = v22652;

    // 0x14187da67: sub r11, rax
    r11 = v22894;

    // 0x14187da6a: mov r15, r14
    r15 = v22873;

    // 0x14187da71: mov rbx, r12
    rbx = v21706;

    // 0x14187da78: or r15, r12
    r15 = t380;

    // 0x14187da7b: imul r11, r15
    r11 = t381;

    // 0x14187da7f: add r11, rsi
    r11 = t382;

    // 0x14187da82: mov r12, qword ptr [rbp - 0xd8]
    r12 = v18588;

    // 0x14187da89: mov rax, qword ptr [rbp - 0x10]
    rax = v22205;

    // 0x14187daa0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v19223;

    // 0x14187daa4: and rcx, rdi
    rcx = t383;

    // 0x14187daa7: add rcx, rcx
    rcx = t384;

    // 0x14187dab4: lea rax, [rdi + r9]
    rax = t385;

    // 0x14187dab8: mov r11, rax
    r11 = v23010;

    // 0x14187dabb: sub rax, rcx
    rax = t386;

    // 0x14187dac8: and r11, rsi
    r11 = t387;

    // 0x14187dacb: mov r8, rdi
    r8 = v22991;

    // 0x14187dace: shr r8, 0x27
    r8 = t388;

    // 0x14187dad2: mov rcx, rdi
    rcx = v22991;

    // 0x14187dad5: shr rcx, 0x26
    rcx = t389;

    // 0x14187dad9: and ecx, 0xc9c3cd
    rcx = t390;

    // 0x14187dae2: adc r8d, 0
    r8 = t391;

    // 0x14187dae6: and rax, rsi
    rax = t392;

    // 0x14187daec: sbb r8d, ecx
    r8 = t393;

    // 0x14187daef: add r8d, 0x164e1e6
    r8 = t394;

    // 0x14187daf6: shl r8, 0x27
    r8 = t395;

    // 0x14187dafa: or r8, rax
    r8 = t396;

    // 0x14187dafd: mov rax, qword ptr [rbp - 0x88]
    rax = v20942;

    // 0x14187db0c: or rdx, qword ptr [rbp - 0xe8]
    rdx = v19109;

    // 0x14187db13: or rdx, rbx
    rdx = v22931;

    // 0x14187db16: or rdx, r14
    rdx = t397;

    // 0x14187db19: or rdx, r13
    rdx = v23148;

    // 0x14187db1c: mov rax, qword ptr [rbp - 0x68]
    rax = v19249;

    // 0x14187db20: sub rax, rdi
    rax = t398;

    // 0x14187db23: imul rax, rdx
    rax = t399;

    // 0x14187db27: add rax, rdi
    rax = t400;

    // 0x14187db2a: mov rcx, rax
    rcx = v23176;

    // 0x14187db2d: mov rax, rdi
    rax = v22991;

    // 0x14187db30: sub rax, r8
    rax = t401;

    // 0x14187db33: imul rax, rdx
    rax = t402;

    // 0x14187db37: add rax, r8
    rax = t403;

    // 0x14187db3f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v18758;

    // 0x14187db43: mov r8, qword ptr [rbp - 0xf0]
    r8 = v19236;

    // 0x14187db4a: sub r8, rdi
    r8 = v23221;

    // 0x14187db4d: mov r9, qword ptr [rbp - 8]
    r9 = v21210;

    // 0x14187db51: mov rax, r9
    rax = v23231;

    // 0x14187db58: or rax, r15
    rax = t404;

    // 0x14187db5b: or rax, r13
    rax = v23242;

    // 0x14187db62: add rax, rdi
    rax = v23219;

    // 0x14187db72: mov rcx, qword ptr [rbp - 0x100]
    rcx = v19053;

    // 0x14187db79: or rcx, qword ptr [rbp - 0x118]
    rcx = v18947;

    // 0x14187db80: mov rax, qword ptr [rbp - 0x128]
    rax = v18834;

    // 0x14187db87: or rax, r9
    rax = v23231;

    // 0x14187db8a: or rcx, rax
    rcx = v23301;

    // 0x14187db8d: mov r9, rcx
    r9 = v23308;

    // 0x14187db9a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v19409;

    // 0x14187db9e: mov rbx, rcx
    rbx = v23319;

    // 0x14187dbb2: mov r11, qword ptr [rbp - 0xb8]
    r11 = v20992;

    // 0x14187dbbc: or r11, r9
    r11 = v23315;

    // 0x14187dbbf: imul r11, rcx
    r11 = v23319;

    // 0x14187dbc3: mov rax, r11
    rax = v23360;

    // 0x14187dbf9: mov r13, rcx
    r13 = v23319;

    // 0x14187dc06: mov rsi, rcx
    rsi = v23319;

    // 0x14187dc2c: mov r14, rcx
    r14 = v23319;

    // 0x14187dc32: mov r13, qword ptr [rbp - 0x50]
    r13 = v21526;

    // 0x14187dc3a: add rax, rbx
    rax = v23378;

    // 0x14187dc3d: sub r11, rbx
    r11 = v23496;

    // 0x14187dc44: add r11, rax
    r11 = v23510;

    // 0x14187dc55: mov rsi, rdi
    rsi = v23219;

    // 0x14187dc5b: imul rsi, rdx
    rsi = t405;

    // 0x14187dc5f: add rsi, rax
    rsi = t406;

    // 0x14187dc6a: mov rax, qword ptr [rbp - 0x108]
    rax = v18695;

    // 0x14187dc71: mov rsi, qword ptr [rbp - 0x120]
    rsi = v19340;

    // 0x14187dc78: sub rsi, rax
    rsi = t407;

    // 0x14187dc7b: mov rbx, qword ptr [rbp - 0x28]
    rbx = v22873;

    // 0x14187dc7f: imul rsi, rbx
    rsi = t408;

    // 0x14187dc83: add rsi, rax
    rsi = t409;

    // 0x14187dc8e: mov rax, qword ptr [rbp - 0xf8]
    rax = v19301;

    // 0x14187dc95: mov r11, qword ptr [rbp - 0x40]
    r11 = v19327;

    // 0x14187dc99: sub rax, r11
    rax = t410;

    // 0x14187dc9c: imul rax, rdx
    rax = t411;

    // 0x14187dca0: mov r9, rax
    r9 = v23633;

    // 0x14187dcad: mov r8, rdi
    r8 = v23219;

    // 0x14187dcb0: xor r8, rsi
    r8 = v23639;

    // 0x14187dcb7: mov rcx, r8
    rcx = v23650;

    // 0x14187dcbe: mov rax, r8
    rax = v23650;

    // 0x14187dcc8: add r9, r11
    r9 = t412;

    // 0x14187dce4: xor rdi, rsi
    rdi = v23709;

    // 0x14187dceb: mov rcx, rdi
    rcx = v23718;

    // 0x14187dcf2: mov r8, rdi
    r8 = v23718;

    // 0x14187dd03: xor r8, rax
    r8 = 0x6b8c88738f163e5;

    // 0x14187dd13: movabs rsi, 0x2ce335134f3cafbd
    rsi = 0x2ce335134f3cafbd;

    // 0x14187dd21: mov rdi, qword ptr [rbp - 0x110]
    rdi = v19314;

    // 0x14187dd28: sub rcx, rdi
    rcx = v23776;

    // 0x14187dd35: add rax, rcx
    rax = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t427;
    *(uint8_t*)0x7fff001fee96 = t428;
    *(uint8_t*)0x7fff001fee95 = t429;
    *(uint8_t*)0x7fff001fee94 = t430;
    *(uint8_t*)0x7fff001fee93 = t431;
    *(uint8_t*)0x7fff001fee92 = t432;
    *(uint8_t*)0x7fff001fee91 = t433;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint8_t*)0x7fff001feecf = t434;
    *(uint8_t*)0x7fff001feece = t435;
    *(uint8_t*)0x7fff001feecd = t436;
    *(uint8_t*)0x7fff001feecc = t437;
    *(uint8_t*)0x7fff001feecb = t438;
    *(uint8_t*)0x7fff001feeca = t439;
    *(uint8_t*)0x7fff001feec9 = t440;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t441;
    *(uint8_t*)0x7fff001fee26 = t442;
    *(uint8_t*)0x7fff001fee25 = t443;
    *(uint8_t*)0x7fff001fee24 = t444;
    *(uint8_t*)0x7fff001fee23 = t445;
    *(uint8_t*)0x7fff001fee22 = t446;
    *(uint8_t*)0x7fff001fee21 = t447;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t455;
    *(uint8_t*)0x7fff001fef3e = t456;
    *(uint8_t*)0x7fff001fef3d = t457;
    *(uint8_t*)0x7fff001fef3c = t458;
    *(uint8_t*)0x7fff001fef3b = t459;
    *(uint8_t*)0x7fff001fef3a = t460;
    *(uint8_t*)0x7fff001fef39 = t461;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t462;
    *(uint8_t*)0x7fff001fef46 = t463;
    *(uint8_t*)0x7fff001fef45 = t464;
    *(uint8_t*)0x7fff001fef44 = t465;
    *(uint8_t*)0x7fff001fef43 = t466;
    *(uint8_t*)0x7fff001fef42 = t467;
    *(uint8_t*)0x7fff001fef41 = t468;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t476;
    *(uint8_t*)0x7fff001fef96 = t477;
    *(uint8_t*)0x7fff001fef95 = t478;
    *(uint8_t*)0x7fff001fef94 = t479;
    *(uint8_t*)0x7fff001fef93 = t480;
    *(uint8_t*)0x7fff001fef92 = t481;
    *(uint8_t*)0x7fff001fef91 = t482;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140436e1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414f18a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414f18b7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142381429: push rbp
    *(uint8_t*)0x7fff001fee37 = t469;
    *(uint8_t*)0x7fff001fee36 = t470;
    *(uint8_t*)0x7fff001fee35 = t471;
    *(uint8_t*)0x7fff001fee34 = t472;
    *(uint8_t*)0x7fff001fee33 = t473;
    *(uint8_t*)0x7fff001fee32 = t474;
    *(uint8_t*)0x7fff001fee31 = t475;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14238143c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x142381485: cmp r10d, 0x58
    *(bytes<0>*)<sym> = 0xcb000;

    // 0x142381491: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2855;

    // 0x1423814af: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17ca49;

    // 0x1423814bd: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2929;

    // 0x1423814da: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2819;

    // 0x1423814e2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fced9;

    // 0x1423814f0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3039;

    // 0x142381517: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7c56cc77bfa2c034;

    // 0x142381520: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3118;

    // 0x142381530: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc9082382b57090a8;

    // 0x142381536: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x142381544: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc9082382b57090a7;

    // 0x142381547: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3099;

    // 0x14238156e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3201;

    // 0x14238157d: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x142381594: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3258;

    // 0x1423815a2: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x60;

    // 0x1423815bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423815de: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381602: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3423;

    // 0x142381688: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3442;

    // 0x1423816b1: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3491;

    // 0x1423816e1: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3664;

    // 0x1423816fa: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3700;

    // 0x142381733: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3762;

    // 0x14238173e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t497;
    *(uint8_t*)0x7fff001fed8e = t498;
    *(uint8_t*)0x7fff001fed8d = t499;
    *(uint8_t*)0x7fff001fed8c = t500;
    *(uint8_t*)0x7fff001fed8b = t501;
    *(uint8_t*)0x7fff001fed8a = t502;
    *(uint8_t*)0x7fff001fed89 = t503;
    *(uint64_t*)0x7fff001fed88 = v3775;

    // 0x142381749: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t504;
    *(uint8_t*)0x7fff001fed7e = t505;
    *(uint8_t*)0x7fff001fed7d = t506;
    *(uint8_t*)0x7fff001fed7c = t507;
    *(uint8_t*)0x7fff001fed7b = t508;
    *(uint8_t*)0x7fff001fed7a = t509;
    *(uint8_t*)0x7fff001fed79 = t510;
    *(uint64_t*)0x7fff001fed78 = v3788;

    // 0x142381754: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t511;
    *(uint8_t*)0x7fff001fed36 = t512;
    *(uint8_t*)0x7fff001fed35 = t513;
    *(uint8_t*)0x7fff001fed34 = t514;
    *(uint8_t*)0x7fff001fed33 = t515;
    *(uint8_t*)0x7fff001fed32 = t516;
    *(uint8_t*)0x7fff001fed31 = t517;
    *(uint64_t*)0x7fff001fed30 = v3801;

    // 0x142381762: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t518;
    *(uint8_t*)0x7fff001fecce = t519;
    *(uint8_t*)0x7fff001feccd = t520;
    *(uint8_t*)0x7fff001feccc = t521;
    *(uint8_t*)0x7fff001feccb = t522;
    *(uint8_t*)0x7fff001fecca = t523;
    *(uint8_t*)0x7fff001fecc9 = t524;
    *(uint64_t*)0x7fff001fecc8 = v3814;

    // 0x142381770: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v3827;

    // 0x14238177e: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t525;
    *(uint8_t*)0x7fff001fecae = t526;
    *(uint8_t*)0x7fff001fecad = t527;
    *(uint8_t*)0x7fff001fecac = t528;
    *(uint8_t*)0x7fff001fecab = t529;
    *(uint8_t*)0x7fff001fecaa = t530;
    *(uint8_t*)0x7fff001feca9 = t531;
    *(uint64_t*)0x7fff001feca8 = v3840;

    // 0x14238178c: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t532;
    *(uint8_t*)0x7fff001fed6e = t533;
    *(uint8_t*)0x7fff001fed6d = t534;
    *(uint8_t*)0x7fff001fed6c = t535;
    *(uint8_t*)0x7fff001fed6b = t536;
    *(uint8_t*)0x7fff001fed6a = t537;
    *(uint8_t*)0x7fff001fed69 = t538;
    *(uint64_t*)0x7fff001fed68 = v3853;

    // 0x14238179a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t539;
    *(uint8_t*)0x7fff001fed4e = t540;
    *(uint8_t*)0x7fff001fed4d = t541;
    *(uint8_t*)0x7fff001fed4c = t542;
    *(uint8_t*)0x7fff001fed4b = t543;
    *(uint8_t*)0x7fff001fed4a = t544;
    *(uint8_t*)0x7fff001fed49 = t545;
    *(uint64_t*)0x7fff001fed48 = v3866;

    // 0x1423817a8: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t546;
    *(uint8_t*)0x7fff001fed56 = t547;
    *(uint8_t*)0x7fff001fed55 = t548;
    *(uint8_t*)0x7fff001fed54 = t549;
    *(uint8_t*)0x7fff001fed53 = t550;
    *(uint8_t*)0x7fff001fed52 = t551;
    *(uint8_t*)0x7fff001fed51 = t552;
    *(uint64_t*)0x7fff001fed50 = v3879;

    // 0x1423817b6: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t553;
    *(uint8_t*)0x7fff001fed66 = t554;
    *(uint8_t*)0x7fff001fed65 = t555;
    *(uint8_t*)0x7fff001fed64 = t556;
    *(uint8_t*)0x7fff001fed63 = t557;
    *(uint8_t*)0x7fff001fed62 = t558;
    *(uint8_t*)0x7fff001fed61 = t559;
    *(uint64_t*)0x7fff001fed60 = v3892;

    // 0x1423817c5: mov qword ptr [r9 + r10], rcx
    *(uint64_t*)0x7fff001fedb0 = v3905;

    // 0x1423817cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3920;

    // 0x1423817eb: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v3953;

    // 0x142381811: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa7557ecd2d3aa7d;

    // 0x142381824: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfa7557ecd2d3aa7e;

    // 0x14238182e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4021;

    // 0x14238183d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4040;

    // 0x142381870: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x68;

    // 0x142381886: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423818ad: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238190b: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4342;

    // 0x14238191c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3988;

    // 0x142381943: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x70;

    // 0x14238195e: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238198c: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a11: cmp r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x78;

    // 0x142381a2f: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a54: cmp dword ptr [rbp - 0x48], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a5c: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v4780;

    // 0x142381b5b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4975;

    // 0x142381b85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5149;

    // 0x142381bb2: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t560;
    *(uint8_t*)0x7fff001fed6e = t561;
    *(uint8_t*)0x7fff001fed6d = t562;
    *(uint8_t*)0x7fff001fed6c = t563;
    *(uint8_t*)0x7fff001fed6b = t564;
    *(uint8_t*)0x7fff001fed6a = t565;
    *(uint8_t*)0x7fff001fed69 = t566;
    *(uint64_t*)0x7fff001fed68 = v5196;

    // 0x142381bfa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381bfd: mov qword ptr [r8 + rsi], rdx
    *(uint64_t*)0x7fff001fedb0 = v5233;

    // 0x142381c1f: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4966;

    // 0x142381c47: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5404;

    // 0x142381c83: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5325;

    // 0x142381ca9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xcb000;

    // 0x142381cc0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17ca49;

    // 0x142381ce5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fced9;

    // 0x142381d9b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5856;

    // 0x142381e10: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5975;

    // 0x142381e22: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6005;

    // 0x142381edc: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6212;

    // 0x142381efe: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v6260;

    // 0x142381f4f: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v6356;

    // 0x142381f87: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6425;

    // 0x14238207d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6722;

    // 0x142382088: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6742;

    // 0x14238209a: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6771;

    // 0x1423820ab: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v6662;

    // 0x1423820b6: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v6810;

    // 0x142382186: mov qword ptr [rbp - 0x130], r14
    *(uint64_t*)0x7fff001fed00 = v7036;

    // 0x142382196: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7055;

    // 0x1423821b1: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v7095;

    // 0x1423821f9: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v7182;

    // 0x142382211: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7206;

    // 0x142382244: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7277;

    // 0x142382251: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v7073;

    // 0x14238229f: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v7382;

    // 0x142382384: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7645;

    // 0x14238239c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7678;

    // 0x1423823dd: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x19;
    *(uint8_t*)0x7fff001fed19 = 0x8c;
    *(uint64_t*)0x7fff001fed18 = v7739;

    // 0x1423823ed: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t567;
    *(uint8_t*)0x7fff001fee06 = t568;
    *(uint8_t*)0x7fff001fee05 = t569;
    *(uint8_t*)0x7fff001fee04 = t570;
    *(uint8_t*)0x7fff001fee03 = t571;
    *(uint8_t*)0x7fff001fee02 = t572;
    *(uint8_t*)0x7fff001fee01 = t573;
    *(uint64_t*)0x7fff001fee00 = v7770;

    // 0x14238243b: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7752;

    // 0x14238244f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7901;

    // 0x1423824db: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8081;

    // 0x142382500: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v8131;

    // 0x14238250b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t574;
    *(uint8_t*)0x7fff001fed9e = t575;
    *(uint8_t*)0x7fff001fed9d = t576;
    *(uint8_t*)0x7fff001fed9c = t577;
    *(uint8_t*)0x7fff001fed9b = t578;
    *(uint8_t*)0x7fff001fed9a = t579;
    *(uint8_t*)0x7fff001fed99 = t580;
    *(uint64_t*)0x7fff001fed98 = v8153;

    // 0x14238251f: mov r8d, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x142382522: and r8d, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x14238252b: mov ecx, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x14238252e: and ecx, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x142382531: add ecx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x142382533: add r15d, r12d
    *(bytes<0>*)<sym> = t585;

    // 0x142382536: and r15d, r10d
    *(bytes<0>*)<sym> = t586;

    // 0x142382539: neg ecx
    *(bytes<0>*)<sym> = t587;

    // 0x14238253b: add ecx, r12d
    *(bytes<0>*)<sym> = t588;

    // 0x14238253e: add ecx, 0x55d2
    *(bytes<0>*)<sym> = t589;

    // 0x142382544: and ecx, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x14238254e: mov r9d, edi
    *(bytes<0>*)<sym> = t591;

    // 0x142382551: and r9d, r10d
    *(bytes<0>*)<sym> = t592;

    // 0x14238255b: and r14d, 0xa1c40
    *(bytes<0>*)<sym> = t593;

    // 0x142382565: cmp ecx, r15d
    *(bytes<0>*)<sym> = t594;

    // 0x14238256c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t595;

    // 0x14238256f: adc edi, 0x50e20
    *(bytes<0>*)<sym> = t596;

    // 0x142382578: sub r8d, r14d
    *(bytes<0>*)<sym> = t597;

    // 0x14238257b: sub r8d, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x142382588: and r15d, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x14238258b: and edi, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x14238259c: and r8d, 0x859a4
    *(bytes<0>*)<sym> = t601;

    // 0x1423825a6: or r14d, r13d
    *(bytes<0>*)<sym> = t602;

    // 0x1423825ad: and r11d, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x1423825b3: cmp r15d, edi
    *(bytes<0>*)<sym> = t604;

    // 0x1423825ba: or r14d, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x1423825bd: or r14d, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x1423825c0: cmp edi, r9d
    *(bytes<0>*)<sym> = t607;

    // 0x1423825c3: adc r10d, 0
    *(bytes<0>*)<sym> = t608;

    // 0x1423825c7: sub r10d, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1423825d7: add r10d, 0x42cd2
    *(bytes<0>*)<sym> = t610;

    // 0x142382627: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8610;

    // 0x142382631: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8630;

    // 0x142382685: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v8718;

    // 0x1423826ee: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v8818;

    // 0x1423826f9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t611;
    *(uint8_t*)0x7fff001fee4e = t612;
    *(uint8_t*)0x7fff001fee4d = t613;
    *(uint8_t*)0x7fff001fee4c = t614;
    *(uint8_t*)0x7fff001fee4b = t615;
    *(uint8_t*)0x7fff001fee4a = t616;
    *(uint8_t*)0x7fff001fee49 = t617;
    *(uint64_t*)0x7fff001fee48 = v8831;

    // 0x1423826fe: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t618;
    *(uint8_t*)0x7fff001fee76 = t619;
    *(uint8_t*)0x7fff001fee75 = t620;
    *(uint8_t*)0x7fff001fee74 = t621;
    *(uint8_t*)0x7fff001fee73 = t622;
    *(uint8_t*)0x7fff001fee72 = t623;
    *(uint8_t*)0x7fff001fee71 = t624;
    *(uint64_t*)0x7fff001fee70 = v8660;

    // 0x142382703: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t625;
    *(uint8_t*)0x7fff001fee96 = t626;
    *(uint8_t*)0x7fff001fee95 = t627;
    *(uint8_t*)0x7fff001fee94 = t628;
    *(uint8_t*)0x7fff001fee93 = t629;
    *(uint8_t*)0x7fff001fee92 = t630;
    *(uint8_t*)0x7fff001fee91 = t631;
    *(uint64_t*)0x7fff001fee90 = v8740;

    // 0x142382708: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t632;
    *(uint8_t*)0x7fff001feece = t633;
    *(uint8_t*)0x7fff001feecd = t634;
    *(uint8_t*)0x7fff001feecc = t635;
    *(uint8_t*)0x7fff001feecb = t636;
    *(uint8_t*)0x7fff001feeca = t637;
    *(uint8_t*)0x7fff001feec9 = t638;
    *(uint64_t*)0x7fff001feec8 = v8764;

    // 0x142382775: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v8984;

    // 0x1423827a0: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t639;
    *(uint8_t*)0x7fff001fef2e = t640;
    *(uint8_t*)0x7fff001fef2d = t641;
    *(uint8_t*)0x7fff001fef2c = t642;
    *(uint8_t*)0x7fff001fef2b = t643;
    *(uint8_t*)0x7fff001fef2a = t644;
    *(uint8_t*)0x7fff001fef29 = t645;
    *(uint64_t*)0x7fff001fef28 = v9042;

    // 0x1423827c4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t646;
    *(uint8_t*)0x7fff001fed66 = t647;
    *(uint8_t*)0x7fff001fed65 = t648;
    *(uint8_t*)0x7fff001fed64 = t649;
    *(uint8_t*)0x7fff001fed63 = t650;
    *(uint8_t*)0x7fff001fed62 = t651;
    *(uint8_t*)0x7fff001fed61 = t652;
    *(uint64_t*)0x7fff001fed60 = v9075;

    // 0x1423827e3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9108;

    // 0x142382806: imul r9d, eax, 0x7ec08395
    *(bytes<0>*)<sym> = t653;

    // 0x14238282d: mov qword ptr [r12 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v9212;

    // 0x142382841: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t654;
    *(uint8_t*)0x7fff001fef46 = t655;
    *(uint8_t*)0x7fff001fef45 = t656;
    *(uint8_t*)0x7fff001fef44 = t657;
    *(uint8_t*)0x7fff001fef43 = t658;
    *(uint8_t*)0x7fff001fef42 = t659;
    *(uint8_t*)0x7fff001fef41 = t660;
    *(uint64_t*)0x7fff001fef40 = v9235;

    // 0x142382894: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t661;
    *(uint8_t*)0x7fff001fef96 = t662;
    *(uint8_t*)0x7fff001fef95 = t663;
    *(uint8_t*)0x7fff001fef94 = t664;
    *(uint8_t*)0x7fff001fef93 = t665;
    *(uint8_t*)0x7fff001fef92 = t666;
    *(uint8_t*)0x7fff001fef91 = t667;
    *(uint64_t*)0x7fff001fef90 = v9278;

    // 0x1423829e1: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v9703;

    // 0x142382a20: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
    *(uint64_t*)0x7fff001fefb0 = v9786;

    // 0x142382ab0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9948;

    // 0x142382b20: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10068;

    // 0x142382b41: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10101;

    // 0x142381429: push rbp
    *(uint8_t*)0x7fff001fee37 = t675;
    *(uint8_t*)0x7fff001fee36 = t676;
    *(uint8_t*)0x7fff001fee35 = t677;
    *(uint8_t*)0x7fff001fee34 = t678;
    *(uint8_t*)0x7fff001fee33 = t679;
    *(uint8_t*)0x7fff001fee32 = t680;
    *(uint8_t*)0x7fff001fee31 = t681;
    *(uint64_t*)0x7fff001fee30 = v10268;

    // 0x14238143c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10295;

    // 0x142381467: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x1ff000;

    // 0x14238147b: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x1ff800;

    // 0x142381485: cmp r10d, 0x58
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142381491: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10358;

    // 0x1423814aa: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x1f;

    // 0x1423814af: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x1423814bd: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v10432;

    // 0x1423814da: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v10322;

    // 0x1423814e2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x1423814f0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v10542;

    // 0x142381517: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf492480b67972f0e;

    // 0x142381520: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10621;

    // 0x142381530: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x41439f165d64ff82;

    // 0x142381536: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10653;

    // 0x142381544: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x41439f165d64ff81;

    // 0x142381547: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10602;

    // 0x14238156e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10704;

    // 0x14238157d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v8816;

    // 0x142381594: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10761;

    // 0x1423815a2: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x60;

    // 0x1423815bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423815de: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381602: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10926;

    // 0x142381688: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10945;

    // 0x1423816b1: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v10994;

    // 0x1423816e1: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v11167;

    // 0x1423816fa: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v11203;

    // 0x142381733: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x58;
    *(uint8_t*)0x7fff001fed2e = 0x9b;
    *(uint8_t*)0x7fff001fed2d = 0x88;
    *(uint8_t*)0x7fff001fed2c = 0x4c;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xb7;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v11265;

    // 0x14238173e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t682;
    *(uint8_t*)0x7fff001fed8e = t683;
    *(uint8_t*)0x7fff001fed8d = t684;
    *(uint8_t*)0x7fff001fed8c = t685;
    *(uint8_t*)0x7fff001fed8b = t686;
    *(uint8_t*)0x7fff001fed8a = t687;
    *(uint8_t*)0x7fff001fed89 = t688;
    *(uint64_t*)0x7fff001fed88 = v11278;

    // 0x142381749: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t689;
    *(uint8_t*)0x7fff001fed7e = t690;
    *(uint8_t*)0x7fff001fed7d = t691;
    *(uint8_t*)0x7fff001fed7c = t692;
    *(uint8_t*)0x7fff001fed7b = t693;
    *(uint8_t*)0x7fff001fed7a = t694;
    *(uint8_t*)0x7fff001fed79 = t695;
    *(uint64_t*)0x7fff001fed78 = v11291;

    // 0x142381754: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t696;
    *(uint8_t*)0x7fff001fed36 = t697;
    *(uint8_t*)0x7fff001fed35 = t698;
    *(uint8_t*)0x7fff001fed34 = t699;
    *(uint8_t*)0x7fff001fed33 = t700;
    *(uint8_t*)0x7fff001fed32 = t701;
    *(uint8_t*)0x7fff001fed31 = t702;
    *(uint64_t*)0x7fff001fed30 = v11304;

    // 0x142381762: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t703;
    *(uint8_t*)0x7fff001fecce = t704;
    *(uint8_t*)0x7fff001feccd = t705;
    *(uint8_t*)0x7fff001feccc = t706;
    *(uint8_t*)0x7fff001feccb = t707;
    *(uint8_t*)0x7fff001fecca = t708;
    *(uint8_t*)0x7fff001fecc9 = t709;
    *(uint64_t*)0x7fff001fecc8 = v11317;

    // 0x142381770: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v11330;

    // 0x14238177e: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t710;
    *(uint8_t*)0x7fff001fecae = t711;
    *(uint8_t*)0x7fff001fecad = t712;
    *(uint8_t*)0x7fff001fecac = t713;
    *(uint8_t*)0x7fff001fecab = t714;
    *(uint8_t*)0x7fff001fecaa = t715;
    *(uint8_t*)0x7fff001feca9 = t716;
    *(uint64_t*)0x7fff001feca8 = v11343;

    // 0x14238178c: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t717;
    *(uint8_t*)0x7fff001fed6e = t718;
    *(uint8_t*)0x7fff001fed6d = t719;
    *(uint8_t*)0x7fff001fed6c = t720;
    *(uint8_t*)0x7fff001fed6b = t721;
    *(uint8_t*)0x7fff001fed6a = t722;
    *(uint8_t*)0x7fff001fed69 = t723;
    *(uint64_t*)0x7fff001fed68 = v11356;

    // 0x14238179a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t724;
    *(uint8_t*)0x7fff001fed4e = t725;
    *(uint8_t*)0x7fff001fed4d = t726;
    *(uint8_t*)0x7fff001fed4c = t727;
    *(uint8_t*)0x7fff001fed4b = t728;
    *(uint8_t*)0x7fff001fed4a = t729;
    *(uint8_t*)0x7fff001fed49 = t730;
    *(uint64_t*)0x7fff001fed48 = v11369;

    // 0x1423817a8: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11382;

    // 0x1423817b6: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t731;
    *(uint8_t*)0x7fff001fed66 = t732;
    *(uint8_t*)0x7fff001fed65 = t733;
    *(uint8_t*)0x7fff001fed64 = t734;
    *(uint8_t*)0x7fff001fed63 = t735;
    *(uint8_t*)0x7fff001fed62 = t736;
    *(uint8_t*)0x7fff001fed61 = t737;
    *(uint64_t*)0x7fff001fed60 = v11395;

    // 0x1423817c5: mov qword ptr [r9 + r10], rcx
    *(uint64_t*)0x7fff001ff058 = v11408;

    // 0x1423817cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11423;

    // 0x1423817eb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11456;

    // 0x142381811: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72b0d3807ac81957;

    // 0x142381824: cmp r13, rax
    *(bytes<0>*)<sym> = 0x72b0d3807ac81958;

    // 0x14238182e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11524;

    // 0x14238183d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v11543;

    // 0x142381870: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x68;

    // 0x142381886: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423818ad: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238190b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11845;

    // 0x14238191c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v11491;

    // 0x142381943: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x70;

    // 0x14238195e: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238198c: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a11: cmp r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x78;

    // 0x142381a2f: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a54: cmp dword ptr [rbp - 0x48], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a5c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12283;

    // 0x142381b5b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v12478;

    // 0x142381b85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12652;

    // 0x142381bb2: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t738;
    *(uint8_t*)0x7fff001fed6e = t739;
    *(uint8_t*)0x7fff001fed6d = t740;
    *(uint8_t*)0x7fff001fed6c = t741;
    *(uint8_t*)0x7fff001fed6b = t742;
    *(uint8_t*)0x7fff001fed6a = t743;
    *(uint8_t*)0x7fff001fed69 = t744;
    *(uint64_t*)0x7fff001fed68 = v12699;

    // 0x142381bfa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381bfd: mov qword ptr [r8 + rsi], rdx
    *(uint64_t*)0x7fff001fedb0 = v12736;

    // 0x142381c1f: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v12469;

    // 0x142381c47: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v12907;

    // 0x142381c83: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12828;

    // 0x142381ca9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142381cc0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff800;

    // 0x142381ce5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ff81f;

    // 0x142381d9b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v13359;

    // 0x142381e10: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v13478;

    // 0x142381e22: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v13508;

    // 0x142381edc: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v13715;

    // 0x142381efe: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xe5;
    *(uint8_t*)0x7fff001fecdd = 0xec;
    *(uint8_t*)0x7fff001fecdc = 0x53;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xf5;
    *(uint8_t*)0x7fff001fecd9 = 0xdf;
    *(uint64_t*)0x7fff001fecd8 = v13763;

    // 0x142381f32: mov dword ptr [r15 + rax], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142381f4f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x59;
    *(uint8_t*)0x7fff001fece6 = 0xe2;
    *(uint8_t*)0x7fff001fece5 = 0xd9;
    *(uint8_t*)0x7fff001fece4 = 0x58;
    *(uint8_t*)0x7fff001fece3 = 0x89;
    *(uint8_t*)0x7fff001fece2 = 0x4d;
    *(uint8_t*)0x7fff001fece1 = 0x63;
    *(uint64_t*)0x7fff001fece0 = v13859;

    // 0x142381f87: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13928;

    // 0x14238207d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v14225;

    // 0x142382088: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v14245;

    // 0x14238209a: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v14274;

    // 0x1423820ab: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v14165;

    // 0x1423820b6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xcf;
    *(uint8_t*)0x7fff001fecfe = 0x12;
    *(uint8_t*)0x7fff001fecfd = 0xe7;
    *(uint8_t*)0x7fff001fecfc = 0x4b;
    *(uint8_t*)0x7fff001fecfb = 0x17;
    *(uint8_t*)0x7fff001fecfa = 0x6b;
    *(uint8_t*)0x7fff001fecf9 = 0x52;
    *(uint64_t*)0x7fff001fecf8 = v14313;

    // 0x142382186: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x5;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0x76;
    *(uint8_t*)0x7fff001fed04 = 0xb5;
    *(uint8_t*)0x7fff001fed03 = 0xf5;
    *(uint8_t*)0x7fff001fed02 = 0x81;
    *(uint8_t*)0x7fff001fed01 = 0x78;
    *(uint64_t*)0x7fff001fed00 = v14539;

    // 0x142382196: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14558;

    // 0x1423821b1: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xeb;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xb6;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xeb;
    *(uint8_t*)0x7fff001fecea = 0xe7;
    *(uint8_t*)0x7fff001fece9 = 0x7f;
    *(uint64_t*)0x7fff001fece8 = v14598;

    // 0x1423821f9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x7e;
    *(uint8_t*)0x7fff001fecf6 = 0x3f;
    *(uint8_t*)0x7fff001fecf5 = 0x3;
    *(uint8_t*)0x7fff001fecf4 = 0xe1;
    *(uint8_t*)0x7fff001fecf3 = 0xe0;
    *(uint8_t*)0x7fff001fecf2 = 0x8d;
    *(uint8_t*)0x7fff001fecf1 = 0x1c;
    *(uint64_t*)0x7fff001fecf0 = v14685;

    // 0x142382211: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v14709;

    // 0x142382244: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v14780;

    // 0x142382251: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x9;
    *(uint8_t*)0x7fff001fed16 = 0x37;
    *(uint8_t*)0x7fff001fed15 = 0x2c;
    *(uint8_t*)0x7fff001fed14 = 0xee;
    *(uint8_t*)0x7fff001fed13 = 0xcf;
    *(uint8_t*)0x7fff001fed12 = 0x3;
    *(uint8_t*)0x7fff001fed11 = 0x73;
    *(uint64_t*)0x7fff001fed10 = v14576;

    // 0x14238229f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x7;
    *(uint8_t*)0x7fff001fed0e = 0xf5;
    *(uint8_t*)0x7fff001fed0d = 0xf4;
    *(uint8_t*)0x7fff001fed0c = 0xa0;
    *(uint8_t*)0x7fff001fed0b = 0x1f;
    *(uint8_t*)0x7fff001fed0a = 0x5d;
    *(uint8_t*)0x7fff001fed09 = 0x92;
    *(uint64_t*)0x7fff001fed08 = v14885;

    // 0x142382384: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v15148;

    // 0x14238239c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15181;

    // 0x1423823dd: mov qword ptr [rcx + r12], r15
    *(uint64_t*)0x7fff001fedb0 = v15242;

    // 0x1423823ed: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t745;
    *(uint8_t*)0x7fff001fee06 = t746;
    *(uint8_t*)0x7fff001fee05 = t747;
    *(uint8_t*)0x7fff001fee04 = t748;
    *(uint8_t*)0x7fff001fee03 = t749;
    *(uint8_t*)0x7fff001fee02 = t750;
    *(uint8_t*)0x7fff001fee01 = t751;
    *(uint64_t*)0x7fff001fee00 = v15273;

    // 0x14238243b: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v15255;

    // 0x14238244f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15404;

    // 0x1423824db: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v15584;

    // 0x142382500: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v15634;

    // 0x14238250b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t752;
    *(uint8_t*)0x7fff001fed9e = t753;
    *(uint8_t*)0x7fff001fed9d = t754;
    *(uint8_t*)0x7fff001fed9c = t755;
    *(uint8_t*)0x7fff001fed9b = t756;
    *(uint8_t*)0x7fff001fed9a = t757;
    *(uint8_t*)0x7fff001fed99 = t758;
    *(uint64_t*)0x7fff001fed98 = v15656;

    // 0x14238251f: mov r8d, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x142382522: and r8d, r10d
    *(bytes<0>*)<sym> = t760;

    // 0x14238252b: mov ecx, r12d
    *(bytes<0>*)<sym> = t759;

    // 0x14238252e: and ecx, r15d
    *(bytes<0>*)<sym> = t761;

    // 0x142382531: add ecx, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x142382533: add r15d, r12d
    *(bytes<0>*)<sym> = t763;

    // 0x142382536: and r15d, r10d
    *(bytes<0>*)<sym> = t764;

    // 0x142382539: neg ecx
    *(bytes<0>*)<sym> = t765;

    // 0x14238253b: add ecx, r12d
    *(bytes<0>*)<sym> = t766;

    // 0x14238253e: add ecx, 0x55d2
    *(bytes<0>*)<sym> = t767;

    // 0x142382544: and ecx, r10d
    *(bytes<0>*)<sym> = t768;

    // 0x14238254e: mov r9d, edi
    *(bytes<0>*)<sym> = t769;

    // 0x142382551: and r9d, r10d
    *(bytes<0>*)<sym> = t770;

    // 0x14238255b: and r14d, 0xa1c40
    *(bytes<0>*)<sym> = t771;

    // 0x142382565: cmp ecx, r15d
    *(bytes<0>*)<sym> = t772;

    // 0x14238256c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t773;

    // 0x14238256f: adc edi, 0x50e20
    *(bytes<0>*)<sym> = t774;

    // 0x142382578: sub r8d, r14d
    *(bytes<0>*)<sym> = t775;

    // 0x14238257b: sub r8d, r13d
    *(bytes<0>*)<sym> = t776;

    // 0x142382588: and r15d, r10d
    *(bytes<0>*)<sym> = t777;

    // 0x14238258b: and edi, r10d
    *(bytes<0>*)<sym> = t778;

    // 0x14238259c: and r8d, 0x859a4
    *(bytes<0>*)<sym> = t779;

    // 0x1423825a6: or r14d, r13d
    *(bytes<0>*)<sym> = t780;

    // 0x1423825ad: and r11d, r13d
    *(bytes<0>*)<sym> = t781;

    // 0x1423825b3: cmp r15d, edi
    *(bytes<0>*)<sym> = t782;

    // 0x1423825ba: or r14d, r11d
    *(bytes<0>*)<sym> = t783;

    // 0x1423825bd: or r14d, r8d
    *(bytes<0>*)<sym> = t784;

    // 0x1423825c0: cmp edi, r9d
    *(bytes<0>*)<sym> = t785;

    // 0x1423825c3: adc r10d, 0
    *(bytes<0>*)<sym> = t786;

    // 0x1423825c7: sub r10d, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x1423825d7: add r10d, 0x42cd2
    *(bytes<0>*)<sym> = t788;

    // 0x142382627: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16113;

    // 0x142382631: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16133;

    // 0x142382685: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16221;

    // 0x1423826ee: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v16321;

    // 0x1423826f9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t789;
    *(uint8_t*)0x7fff001fee4e = t790;
    *(uint8_t*)0x7fff001fee4d = t791;
    *(uint8_t*)0x7fff001fee4c = t792;
    *(uint8_t*)0x7fff001fee4b = t793;
    *(uint8_t*)0x7fff001fee4a = t794;
    *(uint8_t*)0x7fff001fee49 = t795;
    *(uint64_t*)0x7fff001fee48 = v16334;

    // 0x1423826fe: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t796;
    *(uint8_t*)0x7fff001fee76 = t797;
    *(uint8_t*)0x7fff001fee75 = t798;
    *(uint8_t*)0x7fff001fee74 = t799;
    *(uint8_t*)0x7fff001fee73 = t800;
    *(uint8_t*)0x7fff001fee72 = t801;
    *(uint8_t*)0x7fff001fee71 = t802;
    *(uint64_t*)0x7fff001fee70 = v16163;

    // 0x142382703: mov qword ptr [r12 + 0x50], rdi
    *(uint64_t*)0x7fff001fee90 = v16243;

    // 0x142382708: mov qword ptr [r12 + 0x88], rsi
    *(uint64_t*)0x7fff001feec8 = v16267;

    // 0x142382775: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v16487;

    // 0x1423827a0: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t803;
    *(uint8_t*)0x7fff001fef2e = t804;
    *(uint8_t*)0x7fff001fef2d = t805;
    *(uint8_t*)0x7fff001fef2c = t806;
    *(uint8_t*)0x7fff001fef2b = t807;
    *(uint8_t*)0x7fff001fef2a = t808;
    *(uint8_t*)0x7fff001fef29 = t809;
    *(uint64_t*)0x7fff001fef28 = v16545;

    // 0x1423827c4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t810;
    *(uint8_t*)0x7fff001fed66 = t811;
    *(uint8_t*)0x7fff001fed65 = t812;
    *(uint8_t*)0x7fff001fed64 = t813;
    *(uint8_t*)0x7fff001fed63 = t814;
    *(uint8_t*)0x7fff001fed62 = t815;
    *(uint8_t*)0x7fff001fed61 = t816;
    *(uint64_t*)0x7fff001fed60 = v16578;

    // 0x1423827e3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v16611;

    // 0x14238282d: mov qword ptr [r12 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v16714;

    // 0x142382841: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t817;
    *(uint8_t*)0x7fff001fef46 = t818;
    *(uint8_t*)0x7fff001fef45 = t819;
    *(uint8_t*)0x7fff001fef44 = t820;
    *(uint8_t*)0x7fff001fef43 = t821;
    *(uint8_t*)0x7fff001fef42 = t822;
    *(uint8_t*)0x7fff001fef41 = t823;
    *(uint64_t*)0x7fff001fef40 = v16737;

    // 0x142382894: mov qword ptr [r12 + 0x150], r11
    *(uint64_t*)0x7fff001fef90 = v16780;

    // 0x1423829e1: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v17205;

    // 0x142382a20: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t824;
    *(uint8_t*)0x7fff001fefb6 = t825;
    *(uint8_t*)0x7fff001fefb5 = t826;
    *(uint8_t*)0x7fff001fefb4 = t827;
    *(uint8_t*)0x7fff001fefb3 = t828;
    *(uint8_t*)0x7fff001fefb2 = t829;
    *(uint8_t*)0x7fff001fefb1 = t830;
    *(uint64_t*)0x7fff001fefb0 = v17288;

    // 0x142382ab0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v17450;

    // 0x142382b20: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v17570;

    // 0x142382b41: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v17603;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v17774;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t831;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2644;
    *(uint8_t*)0x7fff001ff046 = v2645;
    *(uint8_t*)0x7fff001ff045 = v2646;
    *(uint8_t*)0x7fff001ff044 = v2647;
    *(uint8_t*)0x7fff001ff043 = v2648;
    *(uint8_t*)0x7fff001ff042 = v2649;
    *(uint8_t*)0x7fff001ff041 = v2650;
    *(uint8_t*)0x7fff001ff040 = v2651;
    *(uint8_t*)0x7fff001ff03f = v17297;
    *(uint8_t*)0x7fff001ff03e = v17298;
    *(uint8_t*)0x7fff001ff03d = v17299;
    *(uint8_t*)0x7fff001ff03c = v17300;
    *(uint8_t*)0x7fff001ff03b = v17301;
    *(uint8_t*)0x7fff001ff03a = v17302;
    *(uint8_t*)0x7fff001ff039 = v17303;
    *(uint128_t*)0x7fff001ff038 = v17860;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t832;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2535;
    *(uint8_t*)0x7fff001feff6 = v2536;
    *(uint8_t*)0x7fff001feff5 = v2537;
    *(uint8_t*)0x7fff001feff4 = v2538;
    *(uint8_t*)0x7fff001feff3 = v2539;
    *(uint8_t*)0x7fff001feff2 = v2540;
    *(uint8_t*)0x7fff001feff1 = v2541;
    *(uint8_t*)0x7fff001feff0 = v2542;
    *(uint8_t*)0x7fff001fefef = v2524;
    *(uint8_t*)0x7fff001fefee = v2525;
    *(uint8_t*)0x7fff001fefed = v2526;
    *(uint8_t*)0x7fff001fefec = v2527;
    *(uint8_t*)0x7fff001fefeb = v2528;
    *(uint8_t*)0x7fff001fefea = v2529;
    *(uint8_t*)0x7fff001fefe9 = v2530;
    *(uint128_t*)0x7fff001fefe8 = v18011;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t833;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2494;
    *(uint8_t*)0x7fff001fefd6 = v2495;
    *(uint8_t*)0x7fff001fefd5 = v2496;
    *(uint8_t*)0x7fff001fefd4 = v2497;
    *(uint8_t*)0x7fff001fefd3 = v2498;
    *(uint8_t*)0x7fff001fefd2 = v2499;
    *(uint8_t*)0x7fff001fefd1 = v2500;
    *(uint8_t*)0x7fff001fefd0 = v2501;
    *(uint8_t*)0x7fff001fefcf = v16746;
    *(uint8_t*)0x7fff001fefce = v16747;
    *(uint8_t*)0x7fff001fefcd = v16748;
    *(uint8_t*)0x7fff001fefcc = v16749;
    *(uint8_t*)0x7fff001fefcb = v16750;
    *(uint8_t*)0x7fff001fefca = v16751;
    *(uint8_t*)0x7fff001fefc9 = v16752;
    *(uint128_t*)0x7fff001fefc8 = v18072;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t834;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2472;
    *(uint8_t*)0x7fff001fefc6 = v2473;
    *(uint8_t*)0x7fff001fefc5 = v2474;
    *(uint8_t*)0x7fff001fefc4 = v2475;
    *(uint8_t*)0x7fff001fefc3 = v2476;
    *(uint8_t*)0x7fff001fefc2 = v2477;
    *(uint8_t*)0x7fff001fefc1 = v2478;
    *(uint8_t*)0x7fff001fefc0 = v2479;
    *(uint8_t*)0x7fff001fefbf = v16723;
    *(uint8_t*)0x7fff001fefbe = v16724;
    *(uint8_t*)0x7fff001fefbd = v16725;
    *(uint8_t*)0x7fff001fefbc = v16726;
    *(uint8_t*)0x7fff001fefbb = v16727;
    *(uint8_t*)0x7fff001fefba = v16728;
    *(uint8_t*)0x7fff001fefb9 = v16729;
    *(uint128_t*)0x7fff001fefb8 = v18103;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t835;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v16554;
    *(uint8_t*)0x7fff001fefb6 = v16555;
    *(uint8_t*)0x7fff001fefb5 = v16556;
    *(uint8_t*)0x7fff001fefb4 = v16557;
    *(uint8_t*)0x7fff001fefb3 = v16558;
    *(uint8_t*)0x7fff001fefb2 = v16559;
    *(uint8_t*)0x7fff001fefb1 = v16560;
    *(uint8_t*)0x7fff001fefaf = v2431;
    *(uint8_t*)0x7fff001fefae = v2432;
    *(uint8_t*)0x7fff001fefad = v2433;
    *(uint8_t*)0x7fff001fefac = v2434;
    *(uint8_t*)0x7fff001fefab = v2435;
    *(uint8_t*)0x7fff001fefaa = v2436;
    *(uint8_t*)0x7fff001fefa9 = v2437;
    *(uint128_t*)0x7fff001fefa8 = v18134;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x3d;
    *(uint128_t*)0x7fff001fef88 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x2;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x60;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x4;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t836;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2143;
    *(uint8_t*)0x7fff001fef06 = v2144;
    *(uint8_t*)0x7fff001fef05 = v2145;
    *(uint8_t*)0x7fff001fef04 = v2146;
    *(uint8_t*)0x7fff001fef03 = v2147;
    *(uint8_t*)0x7fff001fef02 = v2148;
    *(uint8_t*)0x7fff001fef01 = v2149;
    *(uint8_t*)0x7fff001feeff = v16348;
    *(uint8_t*)0x7fff001feefe = v16349;
    *(uint8_t*)0x7fff001feefd = v16350;
    *(uint8_t*)0x7fff001feefc = v16351;
    *(uint8_t*)0x7fff001feefb = v16352;
    *(uint8_t*)0x7fff001feefa = v16353;
    *(uint8_t*)0x7fff001feef9 = v16354;
    *(uint128_t*)0x7fff001feef8 = v18465;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t837;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v16337;
    *(uint8_t*)0x7fff001feed6 = v16338;
    *(uint8_t*)0x7fff001feed5 = v16339;
    *(uint8_t*)0x7fff001feed4 = v16340;
    *(uint8_t*)0x7fff001feed3 = v16341;
    *(uint8_t*)0x7fff001feed2 = v16342;
    *(uint8_t*)0x7fff001feed1 = v16343;
    *(uint8_t*)0x7fff001feecf = v16324;
    *(uint8_t*)0x7fff001feece = v16325;
    *(uint8_t*)0x7fff001feecd = v16326;
    *(uint8_t*)0x7fff001feecc = v16327;
    *(uint8_t*)0x7fff001feecb = v16328;
    *(uint8_t*)0x7fff001feeca = v16329;
    *(uint8_t*)0x7fff001feec9 = v16330;
    *(uint128_t*)0x7fff001feec8 = v18556;

    // 0x141386a85: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feec8 = v18611;

    // 0x141386a96: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff06f = 0xfe;
    *(uint8_t*)0x7fff001ff06e = 0xb0;
    *(uint8_t*)0x7fff001ff06d = 0x39;
    *(uint8_t*)0x7fff001ff06c = 0x82;
    *(uint8_t*)0x7fff001ff06b = 0x5d;
    *(uint8_t*)0x7fff001ff06a = 0x7f;
    *(uint8_t*)0x7fff001ff069 = 0x93;
    *(uint64_t*)0x7fff001ff068 = v18632;

    // 0x14187ccdd: push rbp
    *(uint8_t*)0x7fff001feeb7 = t838;
    *(uint8_t*)0x7fff001feeb6 = t839;
    *(uint8_t*)0x7fff001feeb5 = t840;
    *(uint8_t*)0x7fff001feeb4 = t841;
    *(uint8_t*)0x7fff001feeb3 = t842;
    *(uint8_t*)0x7fff001feeb2 = t843;
    *(uint8_t*)0x7fff001feeb1 = t844;
    *(uint64_t*)0x7fff001feeb0 = v17770;

    // 0x14187cd72: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18834;

    // 0x14187cd89: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v18758;

    // 0x14187cdaf: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee98 = v18807;

    // 0x14187cdc9: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18947;

    // 0x14187ce14: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14187ce23: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19053;

    // 0x14187ce34: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001feea8 = v19070;

    // 0x14187ce49: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9e90e77540ee2a4d;

    // 0x14187ce50: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19109;

    // 0x14187ce63: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9e90e77540ee2a4e;

    // 0x14187ce6a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee90 = v19139;

    // 0x14187ce81: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fedaf = t845;
    *(uint8_t*)0x7fff001fedae = t846;
    *(uint8_t*)0x7fff001fedad = t847;
    *(uint8_t*)0x7fff001fedac = t848;
    *(uint8_t*)0x7fff001fedab = t849;
    *(uint8_t*)0x7fff001fedaa = t850;
    *(uint8_t*)0x7fff001feda9 = t851;
    *(uint64_t*)0x7fff001feda8 = v18695;

    // 0x14187ce90: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0xa;
    *(uint8_t*)0x7fff001fee45 = 0x91;
    *(uint8_t*)0x7fff001fee44 = 0x8;
    *(uint8_t*)0x7fff001fee43 = 0x5;
    *(uint8_t*)0x7fff001fee42 = 0x9e;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v19197;

    // 0x14187ce99: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee87 = t852;
    *(uint8_t*)0x7fff001fee86 = t853;
    *(uint8_t*)0x7fff001fee85 = t854;
    *(uint8_t*)0x7fff001fee84 = t855;
    *(uint8_t*)0x7fff001fee83 = t856;
    *(uint8_t*)0x7fff001fee82 = t857;
    *(uint8_t*)0x7fff001fee81 = t858;
    *(uint64_t*)0x7fff001fee80 = v19210;

    // 0x14187cea2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee57 = t859;
    *(uint8_t*)0x7fff001fee56 = t860;
    *(uint8_t*)0x7fff001fee55 = t861;
    *(uint8_t*)0x7fff001fee54 = t862;
    *(uint8_t*)0x7fff001fee53 = t863;
    *(uint8_t*)0x7fff001fee52 = t864;
    *(uint8_t*)0x7fff001fee51 = t865;
    *(uint64_t*)0x7fff001fee50 = v19223;

    // 0x14187ceab: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19236;

    // 0x14187ceba: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v19249;

    // 0x14187cebe: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v18588;

    // 0x14187ced5: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x1;
    *(uint8_t*)0x7fff001fee6b = 0x40;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x3d;
    *(uint64_t*)0x7fff001fee68 = v19275;

    // 0x14187cee1: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fee0f = t866;
    *(uint8_t*)0x7fff001fee0e = t867;
    *(uint8_t*)0x7fff001fee0d = t868;
    *(uint8_t*)0x7fff001fee0c = t869;
    *(uint8_t*)0x7fff001fee0b = t870;
    *(uint8_t*)0x7fff001fee0a = t871;
    *(uint8_t*)0x7fff001fee09 = t872;
    *(uint64_t*)0x7fff001fee08 = v19288;

    // 0x14187cef0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19301;

    // 0x14187ceff: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19314;

    // 0x14187cf0e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee77 = t873;
    *(uint8_t*)0x7fff001fee76 = t874;
    *(uint8_t*)0x7fff001fee75 = t875;
    *(uint8_t*)0x7fff001fee74 = t876;
    *(uint8_t*)0x7fff001fee73 = t877;
    *(uint8_t*)0x7fff001fee72 = t878;
    *(uint8_t*)0x7fff001fee71 = t879;
    *(uint64_t*)0x7fff001fee70 = v19327;

    // 0x14187cf1a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19340;

    // 0x14187cf24: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x43;
    *(uint8_t*)0x7fff001fed81 = 0x6e;
    *(uint64_t*)0x7fff001fed80 = v19353;

    // 0x14187cf44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3de205469520e588;

    // 0x14187cf4e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001feea0 = v19392;

    // 0x14187cf88: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fee3f = t880;
    *(uint8_t*)0x7fff001fee3e = t881;
    *(uint8_t*)0x7fff001fee3d = t882;
    *(uint8_t*)0x7fff001fee3c = t883;
    *(uint8_t*)0x7fff001fee3b = t884;
    *(uint8_t*)0x7fff001fee3a = t885;
    *(uint8_t*)0x7fff001fee39 = t886;
    *(uint64_t*)0x7fff001fee38 = v19180;

    // 0x14187cfc0: mov qword ptr [rcx + rax], r13
    *(uint64_t*)0x7fff001fee38 = v19236;

    // 0x14187cff8: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fee38 = v19249;

    // 0x14187d030: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fee38 = v19314;

    // 0x14187d05b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v19409;

    // 0x14187d06c: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fee38 = v19301;

    // 0x14187d0be: mov qword ptr [r8 + rax], r9
    *(uint64_t*)0x7fff001fee38 = v19798;

    // 0x14187d101: mov qword ptr [r9 + rcx], rax
    *(uint64_t*)0x7fff001fee38 = v19779;

    // 0x14187d13a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19944;

    // 0x14187d195: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20063;

    // 0x14187d20a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee88 = v20088;

    // 0x14187d29f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x85899f045fe692ce;

    // 0x14187d2db: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001fee38 = v20407;

    // 0x14187d300: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee27 = t887;
    *(uint8_t*)0x7fff001fee26 = t888;
    *(uint8_t*)0x7fff001fee25 = t889;
    *(uint8_t*)0x7fff001fee24 = t890;
    *(uint8_t*)0x7fff001fee23 = t891;
    *(uint8_t*)0x7fff001fee22 = t892;
    *(uint8_t*)0x7fff001fee21 = t893;
    *(uint64_t*)0x7fff001fee20 = v20500;

    // 0x14187d36b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fee17 = 0xe0;
    *(uint8_t*)0x7fff001fee16 = 0xa3;
    *(uint8_t*)0x7fff001fee15 = 0x9;
    *(uint8_t*)0x7fff001fee14 = 0xdb;
    *(uint8_t*)0x7fff001fee13 = 0xb6;
    *(uint8_t*)0x7fff001fee12 = 0xfa;
    *(uint8_t*)0x7fff001fee11 = 0xfb;
    *(uint64_t*)0x7fff001fee10 = v20648;

    // 0x14187d3e0: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fee1f = 0xd9;
    *(uint8_t*)0x7fff001fee1e = 0xc1;
    *(uint8_t*)0x7fff001fee1d = 0xba;
    *(uint8_t*)0x7fff001fee1c = 0x67;
    *(uint8_t*)0x7fff001fee1b = 0xdf;
    *(uint8_t*)0x7fff001fee1a = 0xce;
    *(uint8_t*)0x7fff001fee19 = 0xda;
    *(uint64_t*)0x7fff001fee18 = v20769;

    // 0x14187d3f5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fede7 = 0x7f;
    *(uint8_t*)0x7fff001fede6 = 0x72;
    *(uint8_t*)0x7fff001fede5 = 0xd3;
    *(uint8_t*)0x7fff001fede4 = 0x4a;
    *(uint8_t*)0x7fff001fede3 = 0xec;
    *(uint8_t*)0x7fff001fede2 = 0xab;
    *(uint8_t*)0x7fff001fede1 = 0x6a;
    *(uint64_t*)0x7fff001fede0 = v20799;

    // 0x14187d458: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fee37 = t894;
    *(uint8_t*)0x7fff001fee36 = t895;
    *(uint8_t*)0x7fff001fee35 = t896;
    *(uint8_t*)0x7fff001fee34 = t897;
    *(uint8_t*)0x7fff001fee33 = t898;
    *(uint8_t*)0x7fff001fee32 = t899;
    *(uint8_t*)0x7fff001fee31 = t900;
    *(uint64_t*)0x7fff001fee30 = v20921;

    // 0x14187d492: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v20992;

    // 0x14187d511: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2f;
    *(uint8_t*)0x7fff001fee06 = 0x1d;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0x7b;
    *(uint8_t*)0x7fff001fee03 = 0x5f;
    *(uint8_t*)0x7fff001fee02 = 0x1c;
    *(uint8_t*)0x7fff001fee01 = 0xfb;
    *(uint64_t*)0x7fff001fee00 = v21137;

    // 0x14187d523: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v21171;

    // 0x14187d530: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fee2f = 0xfe;
    *(uint8_t*)0x7fff001fee2e = 0xb0;
    *(uint8_t*)0x7fff001fee2d = 0x39;
    *(uint8_t*)0x7fff001fee2c = 0x82;
    *(uint8_t*)0x7fff001fee2b = 0x5d;
    *(uint8_t*)0x7fff001fee2a = 0x7f;
    *(uint8_t*)0x7fff001fee29 = 0x93;
    *(uint64_t*)0x7fff001fee28 = v20942;

    // 0x14187d53d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v21210;

    // 0x14187d585: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0x20;
    *(uint8_t*)0x7fff001feded = 0xca;
    *(uint8_t*)0x7fff001fedec = 0x7f;
    *(uint8_t*)0x7fff001fedeb = 0xfd;
    *(uint8_t*)0x7fff001fedea = 0x3c;
    *(uint8_t*)0x7fff001fede9 = 0xcd;
    *(uint64_t*)0x7fff001fede8 = v21301;

    // 0x14187d64d: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v21526;

    // 0x14187d68b: mov dword ptr [rcx + r12], r14d
    *(uint32_t*)0x7fff001fee38 = 0x9fb7713c;

    // 0x14187d6a7: cmp r11, rax
    *(bytes<0>*)<sym> = t901;

    // 0x14187d6d5: movzx ecx, bl
    *(bytes<0>*)<sym> = t902;
    *(bytes<0>*)<sym> = t903;

    // 0x14187d6d8: and edx, ecx
    *(bytes<0>*)<sym> = t904;

    // 0x14187d81a: and edi, r10d
    *(bytes<0>*)<sym> = t905;

    // 0x14187d880: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001feea7 = t906;
    *(uint8_t*)0x7fff001feea6 = t907;
    *(uint8_t*)0x7fff001feea5 = t908;
    *(uint8_t*)0x7fff001feea4 = t909;
    *(uint8_t*)0x7fff001feea3 = t910;
    *(uint8_t*)0x7fff001feea2 = t911;
    *(uint8_t*)0x7fff001feea1 = t912;
    *(uint64_t*)0x7fff001feea0 = v22205;

    // 0x14187d8cf: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14187d8d6: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x184daf03;

    // 0x14187d908: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14187d927: mov qword ptr [r13 + r10], r14
    *(uint8_t*)0x7fff001fee3f = 0xd9;
    *(uint8_t*)0x7fff001fee3e = 0xc1;
    *(uint8_t*)0x7fff001fee3d = 0xba;
    *(uint8_t*)0x7fff001fee3c = 0x67;
    *(uint8_t*)0x7fff001fee3b = 0xdf;
    *(uint8_t*)0x7fff001fee3a = 0xce;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = v22442;

    // 0x14187d931: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14187d942: cmp edx, esi
    *(bytes<0>*)<sym> = 0xa182c88;

    // 0x14187da6d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee8f = t913;
    *(uint8_t*)0x7fff001fee8e = t914;
    *(uint8_t*)0x7fff001fee8d = t915;
    *(uint8_t*)0x7fff001fee8c = t916;
    *(uint8_t*)0x7fff001fee8b = t917;
    *(uint8_t*)0x7fff001fee8a = t918;
    *(uint8_t*)0x7fff001fee89 = t919;
    *(uint64_t*)0x7fff001fee88 = v22873;

    // 0x14187da74: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee97 = t920;
    *(uint8_t*)0x7fff001fee96 = t921;
    *(uint8_t*)0x7fff001fee95 = t922;
    *(uint8_t*)0x7fff001fee94 = t923;
    *(uint8_t*)0x7fff001fee93 = t924;
    *(uint8_t*)0x7fff001fee92 = t925;
    *(uint8_t*)0x7fff001fee91 = t926;
    *(uint64_t*)0x7fff001fee90 = v21706;

    // 0x14187da8d: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feecf = t927;
    *(uint8_t*)0x7fff001feece = t928;
    *(uint8_t*)0x7fff001feecd = t929;
    *(uint8_t*)0x7fff001feecc = t930;
    *(uint8_t*)0x7fff001feecb = t931;
    *(uint8_t*)0x7fff001feeca = t932;
    *(uint8_t*)0x7fff001feec9 = t933;
    *(uint64_t*)0x7fff001feec8 = v22965;

    // 0x14187da91: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001feed7 = t934;
    *(uint8_t*)0x7fff001feed6 = t935;
    *(uint8_t*)0x7fff001feed5 = t936;
    *(uint8_t*)0x7fff001feed4 = t937;
    *(uint8_t*)0x7fff001feed3 = t938;
    *(uint8_t*)0x7fff001feed2 = t939;
    *(uint8_t*)0x7fff001feed1 = t940;
    *(uint64_t*)0x7fff001feed0 = v22955;

    // 0x14187dad9: and ecx, 0xc9c3cd
    *(bytes<0>*)<sym> = t941;

    // 0x14187dadf: cmp r11, r9
    *(bytes<0>*)<sym> = t942;

    // 0x14187dae2: adc r8d, 0
    *(bytes<0>*)<sym> = t943;

    // 0x14187dae9: cmp r11, rax
    *(bytes<0>*)<sym> = t944;

    // 0x14187daec: sbb r8d, ecx
    *(bytes<0>*)<sym> = t945;

    // 0x14187daef: add r8d, 0x164e1e6
    *(bytes<0>*)<sym> = t946;

    // 0x14187db3a: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001feeff = t947;
    *(uint8_t*)0x7fff001feefe = t948;
    *(uint8_t*)0x7fff001feefd = t949;
    *(uint8_t*)0x7fff001feefc = t950;
    *(uint8_t*)0x7fff001feefb = t951;
    *(uint8_t*)0x7fff001feefa = t952;
    *(uint8_t*)0x7fff001feef9 = t953;
    *(uint64_t*)0x7fff001feef8 = v23200;

    // 0x14187db65: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v23260;

    // 0x14187db6a: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001fef57 = t954;
    *(uint8_t*)0x7fff001fef56 = t955;
    *(uint8_t*)0x7fff001fef55 = t956;
    *(uint8_t*)0x7fff001fef54 = t957;
    *(uint8_t*)0x7fff001fef53 = t958;
    *(uint8_t*)0x7fff001fef52 = t959;
    *(uint8_t*)0x7fff001fef51 = t960;
    *(uint64_t*)0x7fff001fef50 = v23184;

    // 0x14187dba7: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v21137;

    // 0x14187dc11: cmp rbx, r13
    *(bytes<0>*)<sym> = 0xffffff84a74e80c4;

    // 0x14187dc47: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x7f;
    *(uint8_t*)0x7fff001fef74 = 0xff;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x1f;
    *(uint8_t*)0x7fff001fef71 = 0xf0;
    *(uint64_t*)0x7fff001fef70 = v23530;

    // 0x14187dc62: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fefbf = t961;
    *(uint8_t*)0x7fff001fefbe = t962;
    *(uint8_t*)0x7fff001fefbd = t963;
    *(uint8_t*)0x7fff001fefbc = t964;
    *(uint8_t*)0x7fff001fefbb = t965;
    *(uint8_t*)0x7fff001fefba = t966;
    *(uint8_t*)0x7fff001fefb9 = t967;
    *(uint64_t*)0x7fff001fefb8 = v23565;

    // 0x14187dc86: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fefcf = t968;
    *(uint8_t*)0x7fff001fefce = t969;
    *(uint8_t*)0x7fff001fefcd = t970;
    *(uint8_t*)0x7fff001fefcc = t971;
    *(uint8_t*)0x7fff001fefcb = t972;
    *(uint8_t*)0x7fff001fefca = t973;
    *(uint8_t*)0x7fff001fefc9 = t974;
    *(uint64_t*)0x7fff001fefc8 = v23602;

    // 0x14187dccb: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001ff01f = t975;
    *(uint8_t*)0x7fff001ff01e = t976;
    *(uint8_t*)0x7fff001ff01d = t977;
    *(uint8_t*)0x7fff001ff01c = t978;
    *(uint8_t*)0x7fff001ff01b = t979;
    *(uint8_t*)0x7fff001ff01a = t980;
    *(uint8_t*)0x7fff001ff019 = t981;
    *(uint64_t*)0x7fff001ff018 = v23679;
```
