# Devirtualized pseudocode — chain driver_1403afb51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403afb51` |
| seed | `0x53aa0826cf82746b` |
| insns_emulated | `3799` |
| expected_insns | `1406` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ccc9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1284 |
| raw mem_writes | 6268 |
| stmts after lifting | 2970 |
| constant-only writes before fold | 1494 |
| constant-only writes after fold  | 1494 |
| byte-stores coalesced | 157 |
| stmts killed by DCE | 916 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.81 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8cccb
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4781)
    t2 = zext<?>(v4786)
    t3 = zext<?>(v4796)
    t4 = zext<?>(v4799)
    t5 = zext<?>(v4807)
    t6 = zext<?>(v4816)
    t7 = zext<?>(v4826)
    t8 = zext<?>(v4835)
    t9 = zext<?>(v4838)
   t10 = zext<?>(v4849)
   t11 = concat(0x0, (((~(v4866) & ~(v4870)) == 1) ? 0x1 : 0x0))
   t12 = concat(0x0, (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v4891)
   t14 = zext<?>(v4894)
   t15 = (v4903 << 0x15)
   t16 = (v4850 | v4905)
   t17 = zext<?>(v4919)
   t18 = zext<?>(v4922)
   t19 = zext<?>(v4930)
   t20 = concat(0x0, (((~(v4948) & ~(v4952)) == 1) ? 0x1 : 0x0))
   t21 = concat(0x0, (((~(v4965) & ~(v4969)) == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v4895), (((v4965 | v4969) == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v4982)
   t24 = concat(0x0, ((v4989 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4993)
   t26 = zext<?>(v4996)
   t27 = zext<?>(v5006)
   t28 = zext<?>(v5014)
   t29 = zext<?>(v5017)
   t30 = (v4912 & v5026)
   t31 = (v5035 << 0x2a)
   t32 = (v5028 | v5037)
   t33 = concat(0x0, (((v4989 == 1) ? 0x1 : 0x0) & (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, ((((~(v4965) & ~(v4969)) == 1) ? 0x1 : 0x0) | (((v4989 == 1) ? 0x1 : 0x0) & (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))))
   t35 = concat(0x0, (((((~(v4965) & ~(v4969)) == 1) ? 0x1 : 0x0) | (((v4989 == 1) ? 0x1 : 0x0) & (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))) & (((v4965 | v4969) == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v5037), ((v5077 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v5037), (((v5077 == 1) ? 0x1 : 0x0) & (((((~(v4965) & ~(v4969)) == 1) ? 0x1 : 0x0) | (((v4989 == 1) ? 0x1 : 0x0) & (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))) & (((v4965 | v4969) == 1) ? 0x1 : 0x0))))
   t38 = concat(0x0, (((~(v5090) & ~(v5094)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((((~(v5090) & ~(v5094)) == 1) ? 0x1 : 0x0) | (((v5077 == 1) ? 0x1 : 0x0) & (((((~(v4965) & ~(v4969)) == 1) ? 0x1 : 0x0) | (((v4989 == 1) ? 0x1 : 0x0) & (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))) & (((v4965 | v4969) == 1) ? 0x1 : 0x0)))))
   t40 = zext<?>(v5106)
   t41 = (v5107 << 0x3f)
   t42 = ((extract<0:0>((v5044 >> 0x3f)) == 0) ? v5044 : (v5044 & (v5044 - 0x8000000000000000)))
   t43 = (v5117 | v5109)
   t44 = (v5859 ^ v5855)
   t45 = (v5861 * v5855)
   t46 = (v5872 >> 0x3c)
   t47 = (v5881 >> 0x20)
   t48 = (v5883 >> (zext<64>(extract<7:0>(v5874)) & 0x3f))
   t49 = (v5890 ^ v5868)
   t50 = (v5906 ^ v5904)
   t51 = (v5908 * v5904)
   t52 = (v5919 >> 0x3c)
   t53 = (v5928 >> 0x20)
   t54 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
   t55 = (v5897 * v5855)
   t56 = (v5937 ^ v5915)
   t57 = (v5948 * v5904)
   t58 = (v5944 ^ v5955)
   t59 = (v5968 ^ v5966)
   t60 = (v5970 * v5966)
   t61 = (v5981 >> 0x3c)
   t62 = (v5990 >> 0x20)
   t63 = (v5992 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
   t64 = (v6006 + v5959)
   t65 = (v5999 ^ v5977)
   t66 = (v6016 * v5966)
   t67 = (v6023 ^ v5955)
   t68 = (v6034 ^ v6027)
   t69 = (v6045 ^ v6043)
   t70 = (v6047 * v6043)
   t71 = (v6058 >> 0x3c)
   t72 = (v6067 >> 0x20)
   t73 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
   t74 = (v6076 ^ v6054)
   t75 = (v6083 * v6043)
   t76 = (v6090 ^ v5955)
   t77 = (v6101 ^ v6094)
   t78 = (v6103 | v6036)
   t79 = concat(0x0, ((v6122 == 1) ? 0x1 : 0x0))
   t80 = (v6128 ^ v6126)
   t81 = (v6130 * v6126)
   t82 = (v6141 >> 0x3c)
   t83 = (v6150 >> 0x20)
   t84 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
   t85 = (v6159 ^ v6137)
   t86 = (v6166 * v6126)
   t87 = (v6173 ^ v5955)
   t88 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v6198)
   t90 = (v6199 * v6008)
   t91 = (v6214 ^ v6212)
   t92 = (v6216 * v6212)
   t93 = (v6227 >> 0x3c)
   t94 = (v6236 >> 0x20)
   t95 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
   t96 = (v6254 ^ v6252)
   t97 = (v6256 * v6252)
   t98 = (v6267 >> 0x3c)
   t99 = (v6276 >> 0x20)
  t100 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t101 = (v6245 ^ v6223)
  t102 = (v6292 * v6212)
  t103 = (v6285 ^ v6263)
  t104 = (v6303 * v6252)
  t105 = (v6299 ^ v6310)
  t106 = (v6321 ^ v6314)
  t107 = (v6332 ^ v6330)
  t108 = (v6334 * v6330)
  t109 = (v6345 >> 0x3c)
  t110 = (v6354 >> 0x20)
  t111 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
  t112 = (v6363 ^ v6341)
  t113 = (v6370 * v6330)
  t114 = (v6377 ^ v6310)
  t115 = (v6388 ^ v6381)
  t116 = (v6410 - v6210)
  t117 = (v6423 + 0x108462)
  t118 = (v6390 | v6323)
  t119 = concat(0x0, ((v6461 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((v6461 == 1) ? 0x1 : 0x0) & 0x1))
  t121 = (v6474 ^ v6472)
  t122 = (v6476 * v6472)
  t123 = (v6487 >> 0x3c)
  t124 = (v6496 >> 0x20)
  t125 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
  t126 = (v6505 ^ v6483)
  t127 = (v6512 * v6472)
  t128 = (v6519 ^ v6310)
  t129 = concat(0x0, ((v6538 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6545)
  t131 = zext<?>(v6548)
  t132 = (v6571 ^ v6569)
  t133 = (v6573 * v6569)
  t134 = (v6584 >> 0x3c)
  t135 = (v6593 >> 0x20)
  t136 = (v6595 >> (zext<64>(extract<7:0>(v6586)) & 0x3f))
  t137 = (v6602 ^ v6580)
  t138 = (v6609 * v6569)
  t139 = (v6616 ^ v6310)
  t140 = (v6452 + v6210)
  t141 = (v6646 - v6638)
  t142 = (v6656 + v6648)
  t143 = (v6658 * v6556)
  t144 = (v6708 + v6638)
  t145 = (v6876 - v6712)
  t146 = (v7082 - v6712)
  t147 = (v7084 - v6899)
  t148 = (v7111 + v7092)
  t149 = (v7338 + v6712)
  t150 = (v7348 - v7340)
  t151 = (v7580 | v6439)
  t152 = (v7572 * v7582)
  t153 = (v7608 - v7589)
  t154 = (v7624 + v7616)
  t155 = (v7616 + v7532)
  t156 = (v7532 - v6712)
  t157 = (v7664 - v6899)
  t158 = (v7680 - v7371)
  t159 = (v7696 + v7688)
  t160 = (v7340 + v7604)
  t161 = (v7706 + v7371)
  t162 = (v7722 + v7714)
  t163 = (v7772 * v7774)
  t164 = (v7780 * v7774)
  t165 = (v7788 * v7786)
  t166 = (v7790 + v7776)
  t167 = (v7782 * v7770)
  t168 = (v7859 * v7774)
  t169 = (v7774 * v7786)
  t170 = (v7861 + v7829)
  t171 = (v7852 + v7869)
  t172 = (v7829 - v7893)
  t173 = (v7897 + v7865)
  t174 = (v7879 + v7869)
  t175 = (v7913 - v7893)
  t176 = (v7869 + v3080)
  t177 = (v7929 - v7893)
  t178 = (v7893 + v7794)
  t179 = (v7967 - v7983)
  t180 = (v7975 + v7983)
  t181 = (v8056 - v8069)
  t182 = (v8065 - v8069)
  t183 = (v8085 - v8081)
  t184 = (v8137 | v6549)
  t185 = (v8151 * v8127)
  t186 = (v8125 + v8155)
  t187 = (v8117 - v8159)
  t188 = (v8127 - v8201)
  t189 = (v7582 * v8291)
  t190 = (v8289 + v8299)
  t191 = (v8311 - v8303)
  t192 = (v8299 + v8334)
  t193 = (v8291 - v8349)
  t194 = (v8380 + v8321)
  t195 = (v8407 + v7064)
  t196 = (v8439 * v8441)
  t197 = (v8458 * v8441)
  t198 = (v8475 * v8441)
  t199 = (v8441 - v3254)
  t200 = (v8617 | v7358)
  t201 = (v8241 ^ v3080)
  t202 = (v8642 * v8635)
  t203 = (v8635 - v8648)
  t204 = (v8644 - v8648)
  t205 = (v8675 - v8660)
  t206 = (v8695 * v8697)
  t207 = (v8728 - v8713)
  t208 = (v8759 >> 0x3c)
  t209 = (v8783 * v8772)
  t210 = (v8772 - v8789)
  t211 = (v8785 - v8789)
  t212 = (v8814 - v8799)
  t213 = (v8857 * v8865)
  t214 = (v8855 - v8867)
  t215 = (v8890 + v8882)
  t216 = (v8882 - v8900)
  t217 = (v8923 + v8915)
  t218 = (v8959 + v8511)
  t219 = (v8980 - v8961)
  t220 = (v8982 * v8865)
  t221 = (v9005 - v8961)
  t222 = (v9007 - v8990)
  t223 = (v8511 + v8990)
  t224 = (v9073 + v9065)
  t225 = (v9102 + v9094)
  t226 = (v9094 - v9114)
  t227 = (v9137 + v9129)
  t228 = (v9175 - v8159)
  t229 = (v9177 - v9160)
  t230 = (v9218 * v9220)
  t231 = (v9220 - v9226)
  t232 = (v9228 * v8633)
  t233 = (v9242 * v9244)
  t234 = (v9244 - v9250)
  t235 = (v9252 * v9236)
  t236 = (v9222 - v9226)
  t237 = (v9282 - v9238)
  t238 = (v5776 - v8382)
  t239 = -(v8303)
  t240 = (v9331 - v8334)
  t241 = (v9339 - v9306)
  t242 = (v9370 * v3080)
  t243 = (v9246 - v9250)
  t244 = (v9380 - v9260)
  t245 = (v8492 - v9038)
  t246 = (v9400 - v9402)
  t247 = (v9427 - v8961)
  t248 = (v9429 - v8990)
  t249 = (v9437 - v9402)
  t250 = (v9445 - v9412)
  t251 = (v9508 + v8105)
  t252 = -(v8105)
  t253 = (v9526 + v9510)
  t254 = (v9553 + v9160)
  t255 = (v9590 - v9588)
  t256 = (v9592 * v9600)
  t257 = (v9602 + v9588)
  t258 = (v9629 + v9627)
  t259 = (v9658 * v9600)
  t260 = (v9662 + v2830)
  t261 = (v9693 + v9685)
  t262 = -(v9685)
  t263 = (v9711 + v9695)
  t264 = (v9734 + v8303)
  t265 = (v9744 + v9306)
  t266 = -(v9798)
  t267 = (v9824 + v9808)
  t268 = (v9847 + v9260)
  t269 = (v9876 + v9878)
  t270 = (v9880 + v9023)
  t271 = (v9888 + v9412)
  t272 = (v9931 + v9923)
  t273 = -(v9923)
  t274 = (v9949 + v9933)
  t275 = (v9972 + v9974)
  t276 = (v10027 + v6620)
  t277 = (v10035 * v6549)
  t278 = (v10059 + v10043)
  t279 = (v10086 + v6210)
  t280 = (v10109 + v8867)
  t281 = (v10117 + v8900)
  t282 = (v10133 + v9114)
  t283 = (v10159 + v10157)
  t284 = (v10161 + v7749)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v2976)
  t370 = extract<55:48>(v2976)
  t371 = extract<47:40>(v2976)
  t372 = extract<39:32>(v2976)
  t373 = extract<31:24>(v2976)
  t374 = extract<23:16>(v2976)
  t375 = extract<15:8>(v2976)
  t376 = extract<63:56>(v2989)
  t377 = extract<55:48>(v2989)
  t378 = extract<47:40>(v2989)
  t379 = extract<39:32>(v2989)
  t380 = extract<31:24>(v2989)
  t381 = extract<23:16>(v2989)
  t382 = extract<15:8>(v2989)
  t383 = extract<63:56>(v3015)
  t384 = extract<55:48>(v3015)
  t385 = extract<47:40>(v3015)
  t386 = extract<39:32>(v3015)
  t387 = extract<31:24>(v3015)
  t388 = extract<23:16>(v3015)
  t389 = extract<15:8>(v3015)
  t390 = extract<63:56>(v3028)
  t391 = extract<55:48>(v3028)
  t392 = extract<47:40>(v3028)
  t393 = extract<39:32>(v3028)
  t394 = extract<31:24>(v3028)
  t395 = extract<23:16>(v3028)
  t396 = extract<15:8>(v3028)
  t397 = extract<63:56>(v3054)
  t398 = extract<55:48>(v3054)
  t399 = extract<47:40>(v3054)
  t400 = extract<39:32>(v3054)
  t401 = extract<31:24>(v3054)
  t402 = extract<23:16>(v3054)
  t403 = extract<15:8>(v3054)
  t404 = extract<63:56>(v3080)
  t405 = extract<55:48>(v3080)
  t406 = extract<47:40>(v3080)
  t407 = extract<39:32>(v3080)
  t408 = extract<31:24>(v3080)
  t409 = extract<23:16>(v3080)
  t410 = extract<15:8>(v3080)
  t411 = extract<63:56>(v3106)
  t412 = extract<55:48>(v3106)
  t413 = extract<47:40>(v3106)
  t414 = extract<39:32>(v3106)
  t415 = extract<31:24>(v3106)
  t416 = extract<23:16>(v3106)
  t417 = extract<15:8>(v3106)
  t418 = extract<63:56>(v3119)
  t419 = extract<55:48>(v3119)
  t420 = extract<47:40>(v3119)
  t421 = extract<39:32>(v3119)
  t422 = extract<31:24>(v3119)
  t423 = extract<23:16>(v3119)
  t424 = extract<15:8>(v3119)
  t425 = extract<63:56>(v3132)
  t426 = extract<55:48>(v3132)
  t427 = extract<47:40>(v3132)
  t428 = extract<39:32>(v3132)
  t429 = extract<31:24>(v3132)
  t430 = extract<23:16>(v3132)
  t431 = extract<15:8>(v3132)
  t432 = extract<31:0>(v4779)
  t433 = (v4781 & 0x1fffff)
  t434 = (v4796 | 0x3fff)
  t435 = (0x3fff + extract<31:0>(v4779))
  t436 = (v4807 & 0x1fffff)
  t437 = -(v4799)
  t438 = extract<31:0>((v4779 + v4827))
  t439 = (v4835 + 0x3fff)
  t440 = (v4838 & 0x1fffff)
  t441 = (v4786 - v4816)
  t442 = (v4849 - v4816)
  t443 = extract<31:0>(v4872)
  t444 = (v4891 - extract<31:0>(v4889))
  t445 = extract<31:0>(v4847)
  t446 = (v4919 >> 0x15)
  t447 = (extract<31:0>(v4872) + v4922)
  t448 = (v4922 - v4930)
  t449 = (v4894 - v4930)
  t450 = (v4922 + extract<31:0>(v4889))
  t451 = extract<31:0>(v4991)
  t452 = (v4993 & extract<31:0>(v4889))
  t453 = (v4996 | extract<31:0>(v4971))
  t454 = extract<31:0>(v4954)
  t455 = (v5014 - v5006)
  t456 = (v5017 - extract<31:0>(v4954))
  t457 = ((((~(v5090) & ~(v5094)) == 1) ? 0x1 : 0x0) | (((v5077 == 1) ? 0x1 : 0x0) & (((((~(v4965) & ~(v4969)) == 1) ? 0x1 : 0x0) | (((v4989 == 1) ? 0x1 : 0x0) & (((~(v4883) & ~(v4887)) == 1) ? 0x1 : 0x0))) & (((v4965 | v4969) == 1) ? 0x1 : 0x0))))
  t458 = zext<?>(v5105)
  t459 = extract<63:56>(v5119)
  t460 = extract<55:48>(v5119)
  t461 = extract<47:40>(v5119)
  t462 = extract<39:32>(v5119)
  t463 = extract<31:24>(v5119)
  t464 = extract<23:16>(v5119)
  t465 = extract<15:8>(v5119)
  t466 = (v6177 - v6184)
  t467 = (extract<31:0>(v6196) & extract<31:0>(v6124))
  t468 = extract<63:56>(v6210)
  t469 = extract<55:48>(v6210)
  t470 = extract<47:40>(v6210)
  t471 = extract<39:32>(v6210)
  t472 = extract<31:24>(v6210)
  t473 = extract<23:16>(v6210)
  t474 = extract<15:8>(v6210)
  t475 = (v6523 - v6530)
  t476 = (((v6461 == 1) ? 0x1 : 0x0) & 0x1)
  t477 = zext<?>(v6544)
  t478 = (extract<31:0>(v6542) & v6545)
  t479 = extract<63:56>(v6549)
  t480 = extract<55:48>(v6549)
  t481 = extract<47:40>(v6549)
  t482 = extract<39:32>(v6549)
  t483 = extract<31:24>(v6548)
  t484 = extract<23:16>(v6548)
  t485 = extract<15:8>(v6548)
  t486 = extract<63:56>(v6620)
  t487 = extract<55:48>(v6620)
  t488 = extract<47:40>(v6620)
  t489 = extract<39:32>(v6620)
  t490 = extract<31:24>(v6620)
  t491 = extract<23:16>(v6620)
  t492 = extract<15:8>(v6620)
  t493 = extract<63:56>(v6899)
  t494 = extract<55:48>(v6899)
  t495 = extract<47:40>(v6899)
  t496 = extract<39:32>(v6899)
  t497 = extract<31:24>(v6899)
  t498 = extract<23:16>(v6899)
  t499 = extract<15:8>(v6899)
  t500 = extract<63:56>(v7589)
  t501 = extract<55:48>(v7589)
  t502 = extract<47:40>(v7589)
  t503 = extract<39:32>(v7589)
  t504 = extract<31:24>(v7589)
  t505 = extract<23:16>(v7589)
  t506 = extract<15:8>(v7589)
  t507 = extract<63:56>(v7626)
  t508 = extract<55:48>(v7626)
  t509 = extract<47:40>(v7626)
  t510 = extract<39:32>(v7626)
  t511 = extract<31:24>(v7626)
  t512 = extract<23:16>(v7626)
  t513 = extract<15:8>(v7626)
  t514 = extract<63:56>(v7645)
  t515 = extract<55:48>(v7645)
  t516 = extract<47:40>(v7645)
  t517 = extract<39:32>(v7645)
  t518 = extract<31:24>(v7645)
  t519 = extract<23:16>(v7645)
  t520 = extract<15:8>(v7645)
  t521 = extract<63:56>(v7749)
  t522 = extract<55:48>(v7749)
  t523 = extract<47:40>(v7749)
  t524 = extract<39:32>(v7749)
  t525 = extract<31:24>(v7749)
  t526 = extract<23:16>(v7749)
  t527 = extract<15:8>(v7749)
  t528 = extract<63:56>(v7757)
  t529 = extract<55:48>(v7757)
  t530 = extract<47:40>(v7757)
  t531 = extract<39:32>(v7757)
  t532 = extract<31:24>(v7757)
  t533 = extract<23:16>(v7757)
  t534 = extract<15:8>(v7757)
  t535 = extract<63:56>(v8007)
  t536 = extract<55:48>(v8007)
  t537 = extract<47:40>(v8007)
  t538 = extract<39:32>(v8007)
  t539 = extract<31:24>(v8007)
  t540 = extract<23:16>(v8007)
  t541 = extract<15:8>(v8007)
  t542 = extract<63:56>(v8159)
  t543 = extract<55:48>(v8159)
  t544 = extract<47:40>(v8159)
  t545 = extract<39:32>(v8159)
  t546 = extract<31:24>(v8159)
  t547 = extract<23:16>(v8159)
  t548 = extract<15:8>(v8159)
  t549 = extract<63:56>(v8209)
  t550 = extract<55:48>(v8209)
  t551 = extract<47:40>(v8209)
  t552 = extract<39:32>(v8209)
  t553 = extract<31:24>(v8209)
  t554 = extract<23:16>(v8209)
  t555 = extract<15:8>(v8209)
  t556 = extract<63:56>(v8303)
  t557 = extract<55:48>(v8303)
  t558 = extract<47:40>(v8303)
  t559 = extract<39:32>(v8303)
  t560 = extract<31:24>(v8303)
  t561 = extract<23:16>(v8303)
  t562 = extract<15:8>(v8303)
  t563 = extract<63:56>(v8334)
  t564 = extract<55:48>(v8334)
  t565 = extract<47:40>(v8334)
  t566 = extract<39:32>(v8334)
  t567 = extract<31:24>(v8334)
  t568 = extract<23:16>(v8334)
  t569 = extract<15:8>(v8334)
  t570 = extract<63:56>((v5776 - v8382))
  t571 = extract<55:48>((v5776 - v8382))
  t572 = extract<47:40>((v5776 - v8382))
  t573 = extract<39:32>((v5776 - v8382))
  t574 = extract<31:24>((v5776 - v8382))
  t575 = extract<23:16>((v5776 - v8382))
  t576 = extract<15:8>((v5776 - v8382))
  t577 = extract<63:56>(v8443)
  t578 = extract<55:48>(v8443)
  t579 = extract<47:40>(v8443)
  t580 = extract<39:32>(v8443)
  t581 = extract<31:24>(v8443)
  t582 = extract<23:16>(v8443)
  t583 = extract<15:8>(v8443)
  t584 = extract<63:56>(v8460)
  t585 = extract<55:48>(v8460)
  t586 = extract<47:40>(v8460)
  t587 = extract<39:32>(v8460)
  t588 = extract<31:24>(v8460)
  t589 = extract<23:16>(v8460)
  t590 = extract<15:8>(v8460)
  t591 = extract<63:56>(v8477)
  t592 = extract<55:48>(v8477)
  t593 = extract<47:40>(v8477)
  t594 = extract<39:32>(v8477)
  t595 = extract<31:24>(v8477)
  t596 = extract<23:16>(v8477)
  t597 = extract<15:8>(v8477)
  t598 = extract<63:56>(v8492)
  t599 = extract<55:48>(v8492)
  t600 = extract<47:40>(v8492)
  t601 = extract<39:32>(v8492)
  t602 = extract<31:24>(v8492)
  t603 = extract<23:16>(v8492)
  t604 = extract<15:8>(v8492)
  t605 = extract<63:56>(v8660)
  t606 = extract<55:48>(v8660)
  t607 = extract<47:40>(v8660)
  t608 = extract<39:32>(v8660)
  t609 = extract<31:24>(v8660)
  t610 = extract<23:16>(v8660)
  t611 = extract<15:8>(v8660)
  t612 = extract<63:56>(v8713)
  t613 = extract<55:48>(v8713)
  t614 = extract<47:40>(v8713)
  t615 = extract<39:32>(v8713)
  t616 = extract<31:24>(v8713)
  t617 = extract<23:16>(v8713)
  t618 = extract<15:8>(v8713)
  t619 = extract<63:56>(v8759)
  t620 = extract<55:48>(v8759)
  t621 = extract<47:40>(v8759)
  t622 = extract<39:32>(v8759)
  t623 = extract<31:24>(v8759)
  t624 = extract<23:16>(v8759)
  t625 = extract<15:8>(v8759)
  t626 = extract<63:56>(v8799)
  t627 = extract<55:48>(v8799)
  t628 = extract<47:40>(v8799)
  t629 = extract<39:32>(v8799)
  t630 = extract<31:24>(v8799)
  t631 = extract<23:16>(v8799)
  t632 = extract<15:8>(v8799)
  t633 = extract<63:56>(v8867)
  t634 = extract<55:48>(v8867)
  t635 = extract<47:40>(v8867)
  t636 = extract<39:32>(v8867)
  t637 = extract<31:24>(v8867)
  t638 = extract<23:16>(v8867)
  t639 = extract<15:8>(v8867)
  t640 = extract<63:56>(v8900)
  t641 = extract<55:48>(v8900)
  t642 = extract<47:40>(v8900)
  t643 = extract<39:32>(v8900)
  t644 = extract<31:24>(v8900)
  t645 = extract<23:16>(v8900)
  t646 = extract<15:8>(v8900)
  t647 = extract<63:56>(v8961)
  t648 = extract<55:48>(v8961)
  t649 = extract<47:40>(v8961)
  t650 = extract<39:32>(v8961)
  t651 = extract<31:24>(v8961)
  t652 = extract<23:16>(v8961)
  t653 = extract<15:8>(v8961)
  t654 = extract<63:56>(v8990)
  t655 = extract<55:48>(v8990)
  t656 = extract<47:40>(v8990)
  t657 = extract<39:32>(v8990)
  t658 = extract<31:24>(v8990)
  t659 = extract<23:16>(v8990)
  t660 = extract<15:8>(v8990)
  t661 = extract<63:56>(v9023)
  t662 = extract<55:48>(v9023)
  t663 = extract<47:40>(v9023)
  t664 = extract<39:32>(v9023)
  t665 = extract<31:24>(v9023)
  t666 = extract<23:16>(v9023)
  t667 = extract<15:8>(v9023)
  t668 = extract<63:56>((v8492 - v9038))
  t669 = extract<55:48>((v8492 - v9038))
  t670 = extract<47:40>((v8492 - v9038))
  t671 = extract<39:32>((v8492 - v9038))
  t672 = extract<31:24>((v8492 - v9038))
  t673 = extract<23:16>((v8492 - v9038))
  t674 = extract<15:8>((v8492 - v9038))
  t675 = extract<63:56>(v9075)
  t676 = extract<55:48>(v9075)
  t677 = extract<47:40>(v9075)
  t678 = extract<39:32>(v9075)
  t679 = extract<31:24>(v9075)
  t680 = extract<23:16>(v9075)
  t681 = extract<15:8>(v9075)
  t682 = extract<63:56>(v9114)
  t683 = extract<55:48>(v9114)
  t684 = extract<47:40>(v9114)
  t685 = extract<39:32>(v9114)
  t686 = extract<31:24>(v9114)
  t687 = extract<23:16>(v9114)
  t688 = extract<15:8>(v9114)
  t689 = extract<63:56>(v9139)
  t690 = extract<55:48>(v9139)
  t691 = extract<47:40>(v9139)
  t692 = extract<39:32>(v9139)
  t693 = extract<31:24>(v9139)
  t694 = extract<23:16>(v9139)
  t695 = extract<15:8>(v9139)
  t696 = extract<63:56>(v9160)
  t697 = extract<55:48>(v9160)
  t698 = extract<47:40>(v9160)
  t699 = extract<39:32>(v9160)
  t700 = extract<31:24>(v9160)
  t701 = extract<23:16>(v9160)
  t702 = extract<15:8>(v9160)
  t703 = extract<63:56>(v9264)
  t704 = extract<55:48>(v9264)
  t705 = extract<47:40>(v9264)
  t706 = extract<39:32>(v9264)
  t707 = extract<31:24>(v9264)
  t708 = extract<23:16>(v9264)
  t709 = extract<15:8>(v9264)
  t710 = extract<63:56>(v9306)
  t711 = extract<55:48>(v9306)
  t712 = extract<47:40>(v9306)
  t713 = extract<39:32>(v9306)
  t714 = extract<31:24>(v9306)
  t715 = extract<23:16>(v9306)
  t716 = extract<15:8>(v9306)
  t717 = extract<63:56>(v9412)
  t718 = extract<55:48>(v9412)
  t719 = extract<47:40>(v9412)
  t720 = extract<39:32>(v9412)
  t721 = extract<31:24>(v9412)
  t722 = extract<23:16>(v9412)
  t723 = extract<15:8>(v9412)
  t724 = extract<63:56>(v9530)
  t725 = extract<55:48>(v9530)
  t726 = extract<47:40>(v9530)
  t727 = extract<39:32>(v9530)
  t728 = extract<31:24>(v9530)
  t729 = extract<23:16>(v9530)
  t730 = extract<15:8>(v9530)
  t731 = extract<63:56>(v9569)
  t732 = extract<55:48>(v9569)
  t733 = extract<47:40>(v9569)
  t734 = extract<39:32>(v9569)
  t735 = extract<31:24>(v9569)
  t736 = extract<23:16>(v9569)
  t737 = extract<15:8>(v9569)
  t738 = extract<63:56>(v9606)
  t739 = extract<55:48>(v9606)
  t740 = extract<47:40>(v9606)
  t741 = extract<39:32>(v9606)
  t742 = extract<31:24>(v9606)
  t743 = extract<23:16>(v9606)
  t744 = extract<15:8>(v9606)
  t745 = extract<63:56>(v9637)
  t746 = extract<55:48>(v9637)
  t747 = extract<47:40>(v9637)
  t748 = extract<39:32>(v9637)
  t749 = extract<31:24>(v9637)
  t750 = extract<23:16>(v9637)
  t751 = extract<15:8>(v9637)
  t752 = extract<63:56>(v9666)
  t753 = extract<55:48>(v9666)
  t754 = extract<47:40>(v9666)
  t755 = extract<39:32>(v9666)
  t756 = extract<31:24>(v9666)
  t757 = extract<23:16>(v9666)
  t758 = extract<15:8>(v9666)
  t759 = extract<63:56>(v9715)
  t760 = extract<55:48>(v9715)
  t761 = extract<47:40>(v9715)
  t762 = extract<39:32>(v9715)
  t763 = extract<31:24>(v9715)
  t764 = extract<23:16>(v9715)
  t765 = extract<15:8>(v9715)
  t766 = extract<63:56>(v9760)
  t767 = extract<55:48>(v9760)
  t768 = extract<47:40>(v9760)
  t769 = extract<39:32>(v9760)
  t770 = extract<31:24>(v9760)
  t771 = extract<23:16>(v9760)
  t772 = extract<15:8>(v9760)
  t773 = extract<63:56>(v9779)
  t774 = extract<55:48>(v9779)
  t775 = extract<47:40>(v9779)
  t776 = extract<39:32>(v9779)
  t777 = extract<31:24>(v9779)
  t778 = extract<23:16>(v9779)
  t779 = extract<15:8>(v9779)
  t780 = extract<63:56>(v9828)
  t781 = extract<55:48>(v9828)
  t782 = extract<47:40>(v9828)
  t783 = extract<39:32>(v9828)
  t784 = extract<31:24>(v9828)
  t785 = extract<23:16>(v9828)
  t786 = extract<15:8>(v9828)
  t787 = extract<63:56>(v9857)
  t788 = extract<55:48>(v9857)
  t789 = extract<47:40>(v9857)
  t790 = extract<39:32>(v9857)
  t791 = extract<31:24>(v9857)
  t792 = extract<23:16>(v9857)
  t793 = extract<15:8>(v9857)
  t794 = extract<63:56>(v9904)
  t795 = extract<55:48>(v9904)
  t796 = extract<47:40>(v9904)
  t797 = extract<39:32>(v9904)
  t798 = extract<31:24>(v9904)
  t799 = extract<23:16>(v9904)
  t800 = extract<15:8>(v9904)
  t801 = extract<63:56>(v9953)
  t802 = extract<55:48>(v9953)
  t803 = extract<47:40>(v9953)
  t804 = extract<39:32>(v9953)
  t805 = extract<31:24>(v9953)
  t806 = extract<23:16>(v9953)
  t807 = extract<15:8>(v9953)
  t808 = extract<63:56>(v9994)
  t809 = extract<55:48>(v9994)
  t810 = extract<47:40>(v9994)
  t811 = extract<39:32>(v9994)
  t812 = extract<31:24>(v9994)
  t813 = extract<23:16>(v9994)
  t814 = extract<15:8>(v9994)
  t815 = extract<63:56>(v10067)
  t816 = extract<55:48>(v10067)
  t817 = extract<47:40>(v10067)
  t818 = extract<39:32>(v10067)
  t819 = extract<31:24>(v10067)
  t820 = extract<23:16>(v10067)
  t821 = extract<15:8>(v10067)
  t822 = extract<63:56>(v10088)
  t823 = extract<55:48>(v10088)
  t824 = extract<47:40>(v10088)
  t825 = extract<39:32>(v10088)
  t826 = extract<31:24>(v10088)
  t827 = extract<23:16>(v10088)
  t828 = extract<15:8>(v10088)
  t829 = extract<7:0>(v10237)
  t830 = (0x2 * extract<7:0>(v10237))
  t831 = (0x3 * extract<7:0>(v10237))
  t832 = (0x4 * extract<7:0>(v10237))
  t833 = (0x5 * extract<7:0>(v10237))
  t834 = (0x6 * extract<7:0>(v10237))
  t835 = (0x7 * extract<7:0>(v10237))
  t836 = (0x8 * extract<7:0>(v10237))
  t837 = (0x9 * extract<7:0>(v10237))
  t838 = (0xa * extract<7:0>(v10237))
  t839 = (0xb * extract<7:0>(v10237))
  t840 = (0xc * extract<7:0>(v10237))
  t841 = (0xd * extract<7:0>(v10237))
  t842 = (0xe * extract<7:0>(v10237))
  t843 = (0xf * extract<7:0>(v10237))
  t844 = (0x10 * extract<7:0>(v10237))
  t845 = (0x11 * extract<7:0>(v10237))
  t846 = (0x12 * extract<7:0>(v10237))
  t847 = (0x13 * extract<7:0>(v10237))
  t848 = (0x14 * extract<7:0>(v10237))
  t849 = (0x15 * extract<7:0>(v10237))
  t850 = (0x16 * extract<7:0>(v10237))
  t851 = (0x17 * extract<7:0>(v10237))
  t852 = (0x18 * extract<7:0>(v10237))
  t853 = (0x19 * extract<7:0>(v10237))
  t854 = (0x1a * extract<7:0>(v10237))
  t855 = (0x1b * extract<7:0>(v10237))
  t856 = (0x1c * extract<7:0>(v10237))
  t857 = (0x1d * extract<7:0>(v10237))
  t858 = (0x1e * extract<7:0>(v10237))
  t859 = (0x1f * extract<7:0>(v10237))
  t860 = (0x20 * extract<7:0>(v10237))
  t861 = (0x21 * extract<7:0>(v10237))
  t862 = (0x22 * extract<7:0>(v10237))
  t863 = (0x23 * extract<7:0>(v10237))
  t864 = (0x24 * extract<7:0>(v10237))
  t865 = (0x25 * extract<7:0>(v10237))
  t866 = (0x26 * extract<7:0>(v10237))
  t867 = (0x27 * extract<7:0>(v10237))
  t868 = (0x28 * extract<7:0>(v10237))
  t869 = (0x29 * extract<7:0>(v10237))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421a45d4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141650206: mov rbp, rsp
    rbp = v2770;

    // 0x141650210: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14165021c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14165023c: mov rdx, r8
    rdx = v2809;

    // 0x14165024b: mov rax, r8
    rax = v2809;

    // 0x14165024e: mov rbx, r8
    rbx = v2809;

    // 0x141650282: mov rdi, r13
    rdi = v2897;

    // 0x141650288: imul rdi, r8
    rdi = v2901;

    // 0x14165028c: mov r15, r8
    r15 = v2895;

    // 0x1416502c0: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x1416502c8: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x1416502d1: mov r11, qword ptr [r12 + 0x30]
    r11 = v2050;

    // 0x1416502e6: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x1416502ef: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1416502fe: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14165030d: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x14165031c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141650328: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x141650346: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x141650355: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x141650364: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14165037e: mov rsi, r13
    rsi = v2897;

    // 0x141650384: imul rsi, r15
    rsi = v3172;

    // 0x141650388: mov rsi, qword ptr [rsi + r8]
    rsi = v2926;

    // 0x1416503ae: mov rdi, r13
    rdi = v2897;

    // 0x1416503b4: imul rdi, r15
    rdi = v3242;

    // 0x1416503b8: mov rsi, qword ptr [rdi + rsi]
    rsi = v2926;

    // 0x1416503d9: mov rsi, r13
    rsi = v2897;

    // 0x1416503df: imul rsi, r15
    rsi = v3310;

    // 0x1416503e3: mov rsi, qword ptr [rsi + rdi]
    rsi = v2926;

    // 0x141650409: mov rdi, r13
    rdi = v2897;

    // 0x14165040f: imul rdi, r15
    rdi = v3380;

    // 0x141650413: mov rsi, qword ptr [rdi + rsi]
    rsi = v2926;

    // 0x14165044a: mov r8, r13
    r8 = v2897;

    // 0x141650454: imul r8, r15
    r8 = v3470;

    // 0x141650465: mov rcx, r13
    rcx = v2897;

    // 0x14165046b: mov rsi, rcx
    rsi = v3525;

    // 0x14165046e: imul rsi, r15
    rsi = v3533;

    // 0x14165049a: mov rdx, qword ptr [r8 + rdx]
    rdx = v2926;

    // 0x1416504d0: imul rdi, r9
    rdi = v3640;

    // 0x1416504f1: imul rcx, r8
    rcx = v3695;

    // 0x1416504f5: mov rdx, r8
    rdx = v3685;

    // 0x1416504fc: mov rax, qword ptr [rcx + rax]
    rax = v2926;

    // 0x141650517: mov rsi, rax
    rsi = v3720;

    // 0x14165051a: mov r11, rax
    r11 = v3720;

    // 0x141650538: mov rcx, rdi
    rcx = v3783;

    // 0x141650542: mov r9, r11
    r9 = v3746;

    // 0x141650580: mov r8, r11
    r8 = v3746;

    // 0x1416505a8: mov rdi, r13
    rdi = v2897;

    // 0x1416505b1: imul rdi, rax
    rdi = v3951;

    // 0x1416505b5: mov rdx, rax
    rdx = v3959;

    // 0x1416505bf: mov rax, r8
    rax = v3891;

    // 0x14165062a: mov rdi, r13
    rdi = v2897;

    // 0x141650630: mov r15, rdx
    r15 = v3965;

    // 0x141650637: imul rdi, rdx
    rdi = v4122;

    // 0x141650657: mov r8, rsi
    r8 = v4177;

    // 0x1416506ab: mov rsi, r13
    rsi = v2897;

    // 0x1416506b1: imul rsi, rdx
    rsi = v4306;

    // 0x1416506c2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x1416506c9: mov rsi, r13
    rsi = v2897;

    // 0x1416506cc: mov r13, qword ptr [rbp - 0x78]
    r13 = v2792;

    // 0x1416506d3: mov rdi, rsi
    rdi = v4335;

    // 0x1416506e6: imul r8, r15
    r8 = v4355;

    // 0x141650783: mov r8, r14
    r8 = v4610;

    // 0x1416507bc: btr rax, 0x3f
    rax = v4636;

    // 0x1416507c1: or rax, rdi
    rax = v4697;

    // 0x1416507e3: mov rdi, rsi
    rdi = v4335;

    // 0x1416507f6: imul r8, qword ptr [rbp - 0x30]
    r8 = v4751;

    // 0x141650801: mov r10, qword ptr [rbp - 0x70]
    r10 = v3015;

    // 0x141650805: mov edi, r10d
    rdi = t1;

    // 0x14165080d: and edi, eax
    rdi = t2;

    // 0x141650814: mov r8d, r10d
    r8 = t3;

    // 0x141650817: or r8d, ebx
    r8 = t4;

    // 0x14165081a: add ebx, r10d
    rbx = t5;

    // 0x14165081d: and ebx, eax
    rbx = t6;

    // 0x141650824: neg r8d
    r8 = t7;

    // 0x141650827: lea r12d, [r10 + r8]
    r12 = t8;

    // 0x14165082b: add r12d, 0x3fff
    r12 = t9;

    // 0x141650832: mov rax, r10
    rax = v4779;

    // 0x141650835: and r12d, edx
    r12 = t10;

    // 0x14165083d: seta r8b
    r8 = t11;

    // 0x141650846: seta dl
    rdx = t12;

    // 0x141650849: mov r10d, r8d
    r10 = t13;

    // 0x14165084c: sub r10d, edx
    r10 = t14;

    // 0x14165084f: mov rdi, r10
    rdi = v4895;

    // 0x141650852: shl rdi, 0x15
    rdi = t15;

    // 0x141650856: or r12, rdi
    r12 = t16;

    // 0x141650859: mov r11d, eax
    r11 = t17;

    // 0x14165085c: shr r11d, 0x15
    r11 = t18;

    // 0x141650860: add r8d, r11d
    r8 = t19;

    // 0x141650868: seta bl
    rbx = t20;

    // 0x141650870: seta dil
    rdi = t21;

    // 0x141650874: setbe r10b
    r10 = t22;

    // 0x14165087b: add r11d, edx
    r11 = t23;

    // 0x14165087e: sete r8b
    r8 = t24;

    // 0x141650882: mov r11d, r8d
    r11 = t25;

    // 0x141650885: and r11d, edx
    r11 = t26;

    // 0x141650888: mov r14d, r11d
    r14 = t26;

    // 0x14165088b: or r14d, edi
    r14 = t27;

    // 0x14165088e: mov r15d, ebx
    r15 = t28;

    // 0x141650891: sub r15d, r14d
    r15 = t29;

    // 0x14165089e: and r12, rax
    r12 = t30;

    // 0x1416508a1: mov rcx, r15
    rcx = v5018;

    // 0x1416508a4: shl rcx, 0x2a
    rcx = t31;

    // 0x1416508a8: or r12, rcx
    r12 = t32;

    // 0x1416508ab: and r8b, dl
    r8 = t33;

    // 0x1416508ae: or dil, r8b
    rdi = t34;

    // 0x1416508b1: and dil, r10b
    rdi = t35;

    // 0x1416508b7: sete cl
    rcx = t36;

    // 0x1416508ba: and cl, dil
    rcx = t37;

    // 0x1416508c0: seta dl
    rdx = t38;

    // 0x1416508c3: or dl, cl
    rdx = t39;

    // 0x1416508c5: movzx ecx, dl
    rcx = t40;

    // 0x1416508c8: shl rcx, 0x3f
    rcx = t41;

    // 0x1416508cc: btr r12, 0x3f
    r12 = t42;

    // 0x1416508d1: or r12, rcx
    r12 = t43;

    // 0x1416508e5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x1416508fc: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5158;

    // 0x14165093e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5215;

    // 0x14165095a: mov r8, qword ptr [rbp - 0x10]
    r8 = v3067;

    // 0x14165095e: mov rcx, r8
    rcx = v5281;

    // 0x14165096f: mov rax, rcx
    rax = v5285;

    // 0x141650975: mov rsi, rax
    rsi = v5296;

    // 0x141650980: mov rax, rdi
    rax = v5139;

    // 0x141650994: imul r10, qword ptr [rbp - 8]
    r10 = v5273;

    // 0x1416509c0: add rax, rsi
    rax = v5301;

    // 0x1416509fc: mov r15, rax
    r15 = v5363;

    // 0x141650a03: mov r9, rax
    r9 = v5363;

    // 0x141650a56: mov rcx, rax
    rcx = v5363;

    // 0x141650af0: imul rcx, qword ptr [rbp - 8]
    rcx = v5812;

    // 0x141650af8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5244;

    // 0x141650b0a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3132;

    // 0x141650b11: mov rax, r11
    rax = v5857;

    // 0x141650b14: xor rax, rdx
    rax = t44;

    // 0x141650b17: imul rax, rdx
    rax = t45;

    // 0x141650b1b: mov rcx, rax
    rcx = v5868;

    // 0x141650b1e: shr rcx, 0x3c
    rcx = t46;

    // 0x141650b22: mov rsi, rax
    rsi = v5868;

    // 0x141650b25: shr rsi, 0x20
    rsi = t47;

    // 0x141650b29: shr rsi, cl
    rsi = t48;

    // 0x141650b2c: xor rsi, rax
    rsi = t49;

    // 0x141650b39: mov r8, r11
    r8 = v5857;

    // 0x141650b3c: xor r8, rdi
    r8 = t50;

    // 0x141650b3f: imul r8, rdi
    r8 = t51;

    // 0x141650b43: mov rcx, r8
    rcx = v5915;

    // 0x141650b46: shr rcx, 0x3c
    rcx = t52;

    // 0x141650b4a: mov rax, r8
    rax = v5915;

    // 0x141650b4d: shr rax, 0x20
    rax = t53;

    // 0x141650b51: shr rax, cl
    rax = t54;

    // 0x141650b54: imul rsi, rdx
    rsi = t55;

    // 0x141650b58: xor rax, r8
    rax = t56;

    // 0x141650b5b: imul rax, rdi
    rax = t57;

    // 0x141650b5f: xor rsi, rax
    rsi = t58;

    // 0x141650b6c: mov r8, r11
    r8 = v5857;

    // 0x141650b6f: xor r8, rdi
    r8 = t59;

    // 0x141650b72: imul r8, rdi
    r8 = t60;

    // 0x141650b76: mov rcx, r8
    rcx = v5977;

    // 0x141650b79: shr rcx, 0x3c
    rcx = t61;

    // 0x141650b7d: mov r9, r8
    r9 = v5977;

    // 0x141650b80: shr r9, 0x20
    r9 = t62;

    // 0x141650b84: shr r9, cl
    r9 = t63;

    // 0x141650b91: add rdx, rsi
    rdx = t64;

    // 0x141650b94: xor r9, r8
    r9 = t65;

    // 0x141650b97: imul r9, rdi
    r9 = t66;

    // 0x141650b9b: xor r9, rax
    r9 = t67;

    // 0x141650ba8: xor rdi, r9
    rdi = t68;

    // 0x141650bb5: mov r8, r11
    r8 = v5857;

    // 0x141650bb8: xor r8, rsi
    r8 = t69;

    // 0x141650bbb: imul r8, rsi
    r8 = t70;

    // 0x141650bbf: mov rcx, r8
    rcx = v6054;

    // 0x141650bc2: shr rcx, 0x3c
    rcx = t71;

    // 0x141650bc6: mov r9, r8
    r9 = v6054;

    // 0x141650bc9: shr r9, 0x20
    r9 = t72;

    // 0x141650bcd: shr r9, cl
    r9 = t73;

    // 0x141650bd0: xor r9, r8
    r9 = t74;

    // 0x141650bd3: imul r9, rsi
    r9 = t75;

    // 0x141650bd7: xor r9, rax
    r9 = t76;

    // 0x141650be4: xor rcx, r9
    rcx = t77;

    // 0x141650be9: or rcx, rdi
    rcx = t78;

    // 0x141650bec: sete sil
    rsi = t79;

    // 0x141650bfa: mov r8, r11
    r8 = v5857;

    // 0x141650bfd: xor r8, rdi
    r8 = t80;

    // 0x141650c00: imul r8, rdi
    r8 = t81;

    // 0x141650c04: mov rcx, r8
    rcx = v6137;

    // 0x141650c07: shr rcx, 0x3c
    rcx = t82;

    // 0x141650c0b: mov r9, r8
    r9 = v6137;

    // 0x141650c0e: shr r9, 0x20
    r9 = t83;

    // 0x141650c12: shr r9, cl
    r9 = t84;

    // 0x141650c15: xor r9, r8
    r9 = t85;

    // 0x141650c18: imul r9, rdi
    r9 = t86;

    // 0x141650c1c: xor r9, rax
    r9 = t87;

    // 0x141650c31: sete al
    rax = t88;

    // 0x141650c34: and eax, esi
    rax = t89;

    // 0x141650c36: imul rax, rdx
    rax = t90;

    // 0x141650c3a: mov r10, rax
    r10 = v6206;

    // 0x141650c47: mov rdi, r11
    rdi = v5857;

    // 0x141650c4a: xor rdi, rsi
    rdi = t91;

    // 0x141650c4d: imul rdi, rsi
    rdi = t92;

    // 0x141650c51: mov rcx, rdi
    rcx = v6223;

    // 0x141650c54: shr rcx, 0x3c
    rcx = t93;

    // 0x141650c58: mov rdx, rdi
    rdx = v6223;

    // 0x141650c5b: shr rdx, 0x20
    rdx = t94;

    // 0x141650c5f: shr rdx, cl
    rdx = t95;

    // 0x141650c6c: mov r9, r11
    r9 = v5857;

    // 0x141650c6f: xor r9, r8
    r9 = t96;

    // 0x141650c72: imul r9, r8
    r9 = t97;

    // 0x141650c76: mov rcx, r9
    rcx = v6263;

    // 0x141650c79: shr rcx, 0x3c
    rcx = t98;

    // 0x141650c7d: mov rax, r9
    rax = v6263;

    // 0x141650c80: shr rax, 0x20
    rax = t99;

    // 0x141650c84: shr rax, cl
    rax = t100;

    // 0x141650c87: xor rdx, rdi
    rdx = t101;

    // 0x141650c8a: imul rdx, rsi
    rdx = t102;

    // 0x141650c8e: xor rax, r9
    rax = t103;

    // 0x141650c91: imul rax, r8
    rax = t104;

    // 0x141650c95: xor rdx, rax
    rdx = t105;

    // 0x141650ca2: xor rsi, rdx
    rsi = t106;

    // 0x141650caf: mov rdi, r11
    rdi = v5857;

    // 0x141650cb2: xor rdi, rdx
    rdi = t107;

    // 0x141650cb5: imul rdi, rdx
    rdi = t108;

    // 0x141650cb9: mov rcx, rdi
    rcx = v6341;

    // 0x141650cbc: shr rcx, 0x3c
    rcx = t109;

    // 0x141650cc0: mov r8, rdi
    r8 = v6341;

    // 0x141650cc3: shr r8, 0x20
    r8 = t110;

    // 0x141650cc7: shr r8, cl
    r8 = t111;

    // 0x141650cca: xor r8, rdi
    r8 = t112;

    // 0x141650ccd: imul r8, rdx
    r8 = t113;

    // 0x141650cd1: xor r8, rax
    r8 = t114;

    // 0x141650cde: xor rcx, r8
    rcx = t115;

    // 0x141650ce1: mov r8, qword ptr [rbp - 0x48]
    r8 = v2913;

    // 0x141650ce8: mov r14, qword ptr [rbp - 0x20]
    r14 = v2805;

    // 0x141650d00: sub rdx, r10
    rdx = t116;

    // 0x141650d03: add rdx, 0x108462
    rdx = t117;

    // 0x141650d11: imul rdx, rdi
    rdx = v6431;

    // 0x141650d15: or rcx, rsi
    rcx = t118;

    // 0x141650d18: sete bl
    rbx = t119;

    // 0x141650d1b: and bl, r8b
    rbx = t120;

    // 0x141650d28: mov rdi, r11
    rdi = v5857;

    // 0x141650d2b: xor rdi, rsi
    rdi = t121;

    // 0x141650d2e: imul rdi, rsi
    rdi = t122;

    // 0x141650d32: mov rcx, rdi
    rcx = v6483;

    // 0x141650d35: shr rcx, 0x3c
    rcx = t123;

    // 0x141650d39: mov r8, rdi
    r8 = v6483;

    // 0x141650d3c: shr r8, 0x20
    r8 = t124;

    // 0x141650d40: shr r8, cl
    r8 = t125;

    // 0x141650d43: xor r8, rdi
    r8 = t126;

    // 0x141650d46: imul r8, rsi
    r8 = t127;

    // 0x141650d4a: xor r8, rax
    r8 = t128;

    // 0x141650d5f: sete sil
    rsi = t129;

    // 0x141650d63: movzx ecx, bl
    rcx = t130;

    // 0x141650d66: and esi, ecx
    rsi = t131;

    // 0x141650d68: mov rbx, rsi
    rbx = v6549;

    // 0x141650d79: mov rdi, r11
    rdi = v5857;

    // 0x141650d7c: xor rdi, rsi
    rdi = t132;

    // 0x141650d7f: imul rdi, rsi
    rdi = t133;

    // 0x141650d83: mov rcx, rdi
    rcx = v6580;

    // 0x141650d86: shr rcx, 0x3c
    rcx = t134;

    // 0x141650d8a: mov r8, rdi
    r8 = v6580;

    // 0x141650d8d: shr r8, 0x20
    r8 = t135;

    // 0x141650d91: shr r8, cl
    r8 = t136;

    // 0x141650d94: xor r8, rdi
    r8 = t137;

    // 0x141650d97: imul r8, rsi
    r8 = t138;

    // 0x141650d9b: xor r8, rax
    r8 = t139;

    // 0x141650da5: add rdx, r10
    rdx = t140;

    // 0x141650da8: mov rax, r8
    rax = v6620;

    // 0x141650dab: sub rax, rdx
    rax = t141;

    // 0x141650db8: add r13, rax
    r13 = t142;

    // 0x141650dc5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3891;

    // 0x141650dcc: mov rdi, r15
    rdi = v6668;

    // 0x141650dd6: mov rcx, rdi
    rcx = v6679;

    // 0x141650ddd: mov rsi, rdi
    rsi = v6679;

    // 0x141650de7: imul r13, rbx
    r13 = t143;

    // 0x141650deb: add r13, rdx
    r13 = t144;

    // 0x141650dff: mov rdi, r15
    rdi = v6668;

    // 0x141650e09: mov rcx, rdi
    rcx = v6742;

    // 0x141650e10: mov rax, rdi
    rax = v6742;

    // 0x141650e2e: mov rdi, r15
    rdi = v6668;

    // 0x141650e38: mov rcx, rdi
    rcx = v6800;

    // 0x141650e3f: mov r8, rdi
    r8 = v6800;

    // 0x141650e6d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3568;

    // 0x141650e80: sub r11, r13
    r11 = t145;

    // 0x141650e8d: imul r11, rdi
    r11 = v6878;

    // 0x141650ea4: mov rdi, r15
    rdi = v6668;

    // 0x141650eae: mov rcx, rdi
    rcx = v6930;

    // 0x141650eb5: mov r8, rdi
    r8 = v6930;

    // 0x141650ee4: mov rbx, rsi
    rbx = v6993;

    // 0x141650ef8: mov rsi, r15
    rsi = v6668;

    // 0x141650f02: mov rcx, rsi
    rcx = v7024;

    // 0x141650f09: mov rdi, rsi
    rdi = v7024;

    // 0x141650f10: shr rdi, cl
    rdi = v7039;

    // 0x141650f24: mov rax, rdi
    rax = v7064;

    // 0x141650f27: sub rax, r13
    rax = t146;

    // 0x141650f2a: sub rax, r11
    rax = t147;

    // 0x141650f3b: add r10, rax
    r10 = t148;

    // 0x141650f48: mov r12, qword ptr [rbp - 0x10]
    r12 = v3067;

    // 0x141650f4c: mov rsi, r12
    rsi = v7123;

    // 0x141650f4f: xor rsi, rax
    rsi = v7121;

    // 0x141650f56: mov rcx, rsi
    rcx = v7134;

    // 0x141650f5d: mov rdx, rsi
    rdx = v7134;

    // 0x141650f71: mov r8, r12
    r8 = v7123;

    // 0x141650f74: xor r8, rdi
    r8 = v7163;

    // 0x141650f7b: mov rcx, r8
    rcx = v7174;

    // 0x141650f82: mov r9, r8
    r9 = v7174;

    // 0x141650fb4: mov r9, r12
    r9 = v7123;

    // 0x141650fb7: mov rdi, r12
    rdi = v7123;

    // 0x141650fba: xor rdi, rsi
    rdi = v7241;

    // 0x141650fc1: mov rcx, rdi
    rcx = v7254;

    // 0x141650fc8: mov r8, rdi
    r8 = v7254;

    // 0x141650ff4: mov r12, r14
    r12 = v6401;

    // 0x141650ff7: mov rsi, qword ptr [rbp - 8]
    rsi = v3685;

    // 0x141650ffe: lea r14, [r11 + r10]
    r14 = v6899;

    // 0x141651002: add r14, r13
    r14 = t149;

    // 0x14165100f: sub r8, r14
    r8 = t150;

    // 0x141651019: imul r8, rdi
    r8 = v7350;

    // 0x141651030: mov rsi, r9
    rsi = v7243;

    // 0x141651033: mov r10, r9
    r10 = v7243;

    // 0x141651036: xor rsi, rax
    rsi = v7391;

    // 0x14165103d: mov rcx, rsi
    rcx = v7404;

    // 0x141651044: mov rdi, rsi
    rdi = v7404;

    // 0x14165106a: mov r9, rcx
    r9 = v7468;

    // 0x141651077: mov rdi, r10
    rdi = v7395;

    // 0x14165107a: xor rdi, rsi
    rdi = v7472;

    // 0x141651081: mov rcx, rdi
    rcx = v7483;

    // 0x141651088: mov rax, rdi
    rax = v7483;

    // 0x1416510ac: mov r11, r12
    r11 = v7327;

    // 0x1416510b2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x1416510b9: mov rsi, r15
    rsi = v6668;

    // 0x1416510cc: mov r15, qword ptr [rbp - 0x48]
    r15 = v6549;

    // 0x1416510d0: or r15, qword ptr [rbp - 0x68]
    r15 = t151;

    // 0x1416510d4: imul r10, r15
    r10 = t152;

    // 0x1416510df: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2963;

    // 0x1416510e3: mov rdi, rdx
    rdi = v7604;

    // 0x1416510e9: sub rdi, r10
    rdi = t153;

    // 0x1416510f6: add rcx, rdi
    rcx = t154;

    // 0x141651100: add rdi, rax
    rdi = t155;

    // 0x14165110a: sub rax, r13
    rax = t156;

    // 0x14165110d: sub rax, qword ptr [rbp - 0x50]
    rax = t157;

    // 0x141651111: sub rax, qword ptr [rbp - 0x18]
    rax = v7672;

    // 0x141651115: sub rax, r8
    rax = t158;

    // 0x141651122: add rcx, rax
    rcx = t159;

    // 0x141651125: add r14, rdx
    r14 = t160;

    // 0x141651128: add r14, r8
    r14 = t161;

    // 0x141651135: add rax, r14
    rax = t162;

    // 0x141651138: mov rdx, r9
    rdx = v7514;

    // 0x141651146: add rax, rcx
    rax = v7724;

    // 0x141651149: mov r13, rax
    r13 = v7749;

    // 0x141651161: mov r10, qword ptr [rbp - 0x58]
    r10 = v2976;

    // 0x141651165: imul rax, r10
    rax = t163;

    // 0x141651169: mov rsi, r15
    rsi = v7582;

    // 0x14165116c: imul rsi, r10
    rsi = t164;

    // 0x14165117a: mov rdi, rsi
    rdi = v7782;

    // 0x14165117d: imul rdi, r8
    rdi = t165;

    // 0x141651181: add rdi, rax
    rdi = t166;

    // 0x1416511a1: imul rsi, rcx
    rsi = t167;

    // 0x1416511ae: mov r9, rax
    r9 = v7821;

    // 0x1416511b8: imul rcx, r10
    rcx = t168;

    // 0x1416511bc: imul r10, r8
    r10 = t169;

    // 0x1416511c0: add rcx, rsi
    rcx = t170;

    // 0x1416511d1: add r9, rcx
    r9 = t171;

    // 0x1416511d4: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6886;

    // 0x1416511db: imul r9, rbx
    r9 = v7883;

    // 0x1416511df: sub rsi, r9
    rsi = t172;

    // 0x1416511e2: add rsi, r10
    rsi = t173;

    // 0x1416511e5: add r8, rcx
    r8 = t174;

    // 0x1416511e8: sub r8, r9
    r8 = t175;

    // 0x1416511eb: add rcx, qword ptr [rbp - 0x90]
    rcx = t176;

    // 0x1416511f2: sub rcx, r9
    rcx = t177;

    // 0x1416511f5: add r9, rdi
    r9 = t178;

    // 0x1416511f8: mov r10, qword ptr [rbp - 0x188]
    r10 = v6993;

    // 0x141651203: sub rcx, r8
    rcx = v7937;

    // 0x141651206: sub rsi, r8
    rsi = v7905;

    // 0x141651209: add r9, r8
    r9 = v7945;

    // 0x14165120c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7959;

    // 0x141651211: sub rsi, rcx
    rsi = t179;

    // 0x141651214: add r9, rcx
    r9 = t180;

    // 0x14165121b: add r9, rsi
    r9 = v7995;

    // 0x14165121e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2673;

    // 0x14165124b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2989;

    // 0x141651252: sub rax, rcx
    rax = t181;

    // 0x141651255: mov r8, rbx
    r8 = v7891;

    // 0x141651258: imul rax, rbx
    rax = v8071;

    // 0x14165125c: sub r14, rcx
    r14 = t182;

    // 0x14165125f: sub r14, rax
    r14 = t183;

    // 0x141651266: add r14, rax
    r14 = v8081;

    // 0x141651273: mov rax, qword ptr [rbp - 0x40]
    rax = v3002;

    // 0x14165127b: mov r12, rax
    r12 = v8115;

    // 0x14165127e: mov rdi, rax
    rdi = v8115;

    // 0x141651281: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3392;

    // 0x14165128b: mov r9, qword ptr [rbp - 0x68]
    r9 = v6439;

    // 0x14165128f: or rbx, r9
    rbx = v7891;

    // 0x141651292: or rbx, qword ptr [rbp - 0x48]
    rbx = t184;

    // 0x141651296: mov rax, rbx
    rax = v8144;

    // 0x141651299: mov r13, rbx
    r13 = v8144;

    // 0x14165129c: imul rax, r12
    rax = t185;

    // 0x1416512a0: add rcx, rax
    rcx = t186;

    // 0x1416512aa: sub rdx, rcx
    rdx = t187;

    // 0x1416512b8: add rax, rdx
    rax = v8155;

    // 0x1416512bb: sub r12, rax
    r12 = t188;

    // 0x1416512cc: mov r12, r11
    r12 = v7541;

    // 0x141651301: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3067;

    // 0x14165130d: mov rax, rcx
    rax = v8266;

    // 0x141651313: imul r15, rdi
    r15 = t189;

    // 0x141651317: add rax, r15
    rax = t190;

    // 0x14165131a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4699;

    // 0x14165131e: sub rcx, rax
    rcx = t191;

    // 0x141651321: mov rbx, rax
    rbx = v8303;

    // 0x14165132b: imul rcx, r8
    rcx = v8313;

    // 0x141651333: add r15, rcx
    r15 = t192;

    // 0x141651336: sub rdi, r15
    rdi = t193;

    // 0x141651344: lea rax, [rcx + rdi]
    rax = v8334;

    // 0x141651348: add rax, rbx
    rax = t194;

    // 0x14165134f: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7626;

    // 0x141651356: add r11, qword ptr [rbp - 0xa0]
    r11 = t195;

    // 0x14165136a: mov rbx, r12
    rbx = v8230;

    // 0x14165137e: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3119;

    // 0x141651385: imul rdx, r12
    rdx = t196;

    // 0x141651397: imul rdx, r12
    rdx = t197;

    // 0x1416513a9: imul rdx, r12
    rdx = t198;

    // 0x1416513b4: sub r12, qword ptr [rbp - 0x60]
    r12 = t199;

    // 0x1416513bc: imul r12, r9
    r12 = v8492;

    // 0x1416513c0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2963;

    // 0x1416513df: mov rdx, rdi
    rdx = v8517;

    // 0x1416513f9: imul rcx, r9
    rcx = v8569;

    // 0x14165140e: imul rax, r9
    rax = v8592;

    // 0x141651423: imul r9, rcx
    r9 = v8609;

    // 0x141651429: mov rdi, r13
    rdi = v8153;

    // 0x14165142c: or rdi, qword ptr [rbp - 0x28]
    rdi = t200;

    // 0x141651430: or rdi, r10
    rdi = v8619;

    // 0x141651433: mov r13, rdi
    r13 = v8626;

    // 0x141651436: xor rsi, qword ptr [rbp - 0x90]
    rsi = t201;

    // 0x141651447: imul rbx, rsi
    rbx = t202;

    // 0x14165144b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3054;

    // 0x141651452: sub rsi, rdx
    rsi = t203;

    // 0x141651455: mov rax, r8
    rax = v8079;

    // 0x141651458: imul rsi, r8
    rsi = v8650;

    // 0x141651463: sub rbx, rdx
    rbx = t204;

    // 0x141651466: sub rbx, rsi
    rbx = t205;

    // 0x141651477: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5119;

    // 0x14165147e: imul r15, rdx
    r15 = t206;

    // 0x141651482: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3093;

    // 0x141651489: sub rdx, rdi
    rdx = v8697;

    // 0x14165148c: imul rdx, r8
    rdx = v8705;

    // 0x141651497: sub r15, rdi
    r15 = v8699;

    // 0x14165149a: sub r15, rdx
    r15 = t207;

    // 0x1416514a3: mov r8, qword ptr [rbp - 0x70]
    r8 = v3015;

    // 0x1416514ae: shr r8, cl
    r8 = t208;

    // 0x1416514bf: imul rdi, r8
    rdi = t209;

    // 0x1416514c3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3132;

    // 0x1416514ca: sub r8, rcx
    r8 = t210;

    // 0x1416514cd: imul r8, rax
    r8 = v8791;

    // 0x1416514d8: sub rdi, rcx
    rdi = t211;

    // 0x1416514db: sub rdi, r8
    rdi = t212;

    // 0x1416514e2: mov rsi, r11
    rsi = v8409;

    // 0x1416514f0: mov r8, r10
    r8 = v7953;

    // 0x1416514fd: mov rcx, r9
    rcx = v8611;

    // 0x141651503: mov r10, qword ptr [rbp - 0x48]
    r10 = v6549;

    // 0x141651507: imul r11, r10
    r11 = t213;

    // 0x14165150f: sub rcx, r11
    rcx = t214;

    // 0x14165151c: add r9, rcx
    r9 = t215;

    // 0x14165151f: imul r9, rax
    r9 = v8892;

    // 0x141651527: sub rcx, r9
    rcx = t216;

    // 0x141651534: add rdx, rcx
    rdx = t217;

    // 0x141651537: mov r11, rcx
    r11 = v8915;

    // 0x141651545: mov rcx, r8
    rcx = v8851;

    // 0x141651548: or rcx, rax
    rcx = v8658;

    // 0x14165154b: mov rax, qword ptr [rbp - 0x60]
    rax = v3254;

    // 0x14165154f: add rax, r12
    rax = t218;

    // 0x141651556: mov r8, qword ptr [rbp - 0x40]
    r8 = v8443;

    // 0x14165155a: sub r8, rax
    r8 = t219;

    // 0x14165155d: imul r8, r10
    r8 = t220;

    // 0x141651565: mov r9, qword ptr [rbp - 8]
    r9 = v8460;

    // 0x141651569: sub r9, rax
    r9 = t221;

    // 0x14165156c: sub r9, r8
    r9 = t222;

    // 0x14165156f: imul r9, rcx
    r9 = v9015;

    // 0x141651577: add r12, r8
    r12 = t223;

    // 0x14165157e: mov rax, qword ptr [rbp - 0x170]
    rax = v7645;

    // 0x141651585: sub rax, rsi
    rax = v9063;

    // 0x141651592: add rcx, rax
    rcx = t224;

    // 0x141651599: sub r11, rdx
    r11 = v8933;

    // 0x1416515a6: add rcx, r11
    rcx = t225;

    // 0x1416515a9: mov rax, qword ptr [rbp - 0x28]
    rax = v7358;

    // 0x1416515ad: imul rcx, rax
    rcx = v9104;

    // 0x1416515b8: sub r11, rcx
    r11 = t226;

    // 0x1416515c5: add rcx, r11
    rcx = t227;

    // 0x1416515cc: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8209;

    // 0x1416515d0: imul rcx, rax
    rcx = v9158;

    // 0x1416515d8: mov rax, qword ptr [rbp - 0x18]
    rax = v8251;

    // 0x1416515dc: sub rax, qword ptr [rbp - 0x88]
    rax = t228;

    // 0x1416515e3: sub rax, rcx
    rax = t229;

    // 0x1416515e6: sub rax, qword ptr [rbp - 0xd8]
    rax = v9185;

    // 0x1416515ed: mov r11, qword ptr [rbp - 0x168]
    r11 = v7514;

    // 0x141651606: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3028;

    // 0x14165160d: imul rcx, r12
    rcx = t230;

    // 0x141651611: mov r8, qword ptr [rbp - 0x118]
    r8 = v3322;

    // 0x141651618: sub r12, r8
    r12 = t231;

    // 0x14165161b: mov rax, r13
    rax = v8633;

    // 0x14165161e: imul r12, r13
    r12 = t232;

    // 0x14165162c: mov r13, qword ptr [rbp - 0x1b0]
    r13 = v3106;

    // 0x141651633: imul rsi, r13
    rsi = t233;

    // 0x141651637: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3184;

    // 0x14165163e: sub r13, rdx
    r13 = t234;

    // 0x141651641: imul r13, rax
    r13 = t235;

    // 0x141651645: or rax, r11
    rax = v9236;

    // 0x14165164f: sub rcx, r8
    rcx = t236;

    // 0x141651652: sub rcx, r12
    rcx = t237;

    // 0x141651659: mov r8, qword ptr [rbp - 0x30]
    r8 = t238;

    // 0x14165165d: mov r10, qword ptr [rbp - 0x28]
    r10 = v7358;

    // 0x141651661: imul r8, r10
    r8 = v9302;

    // 0x141651669: mov rax, qword ptr [rbp - 0x58]
    rax = v8274;

    // 0x14165166d: sub rax, qword ptr [rbp - 0xe0]
    rax = t239;

    // 0x141651674: sub rax, qword ptr [rbp - 0xe8]
    rax = v9323;

    // 0x14165167b: sub rax, qword ptr [rbp - 0x80]
    rax = t240;

    // 0x14165167f: sub rax, r8
    rax = t241;

    // 0x141651694: imul r8, qword ptr [rbp - 0x90]
    r8 = t242;

    // 0x1416516a0: sub rsi, rdx
    rsi = t243;

    // 0x1416516a3: sub rsi, r13
    rsi = t244;

    // 0x1416516aa: mov r9, qword ptr [rbp - 0x10]
    r9 = t245;

    // 0x1416516ae: mov rdx, qword ptr [rbp - 8]
    rdx = v9023;

    // 0x1416516b2: sub r9, rdx
    r9 = t246;

    // 0x1416516b5: imul r9, r10
    r9 = v9404;

    // 0x1416516bd: mov rax, qword ptr [rbp - 0x150]
    rax = v8477;

    // 0x1416516c4: sub rax, qword ptr [rbp - 0x60]
    rax = t247;

    // 0x1416516c8: sub rax, qword ptr [rbp - 0x40]
    rax = t248;

    // 0x1416516cc: sub rax, rdx
    rax = t249;

    // 0x1416516cf: sub rax, r9
    rax = t250;

    // 0x1416516d6: mov rdx, rax
    rdx = v9461;

    // 0x1416516d9: mov rax, qword ptr [rbp - 0x38]
    rax = v9075;

    // 0x1416516e5: mov rax, qword ptr [rbp - 0x20]
    rax = v9139;

    // 0x1416516f1: or r11, r10
    r11 = v9304;

    // 0x1416516f4: mov rax, qword ptr [rbp - 0x100]
    rax = v2989;

    // 0x1416516fb: add rax, r14
    rax = t251;

    // 0x1416516fe: neg r14
    r14 = t252;

    // 0x141651701: imul r14, r11
    r14 = v9518;

    // 0x141651705: add r14, rax
    r14 = t253;

    // 0x141651708: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2673;

    // 0x141651713: mov rax, qword ptr [rbp - 0xd8]
    rax = v8186;

    // 0x14165171a: add rax, qword ptr [rbp - 0x88]
    rax = v8159;

    // 0x141651721: add rax, qword ptr [rbp - 0x50]
    rax = t254;

    // 0x141651725: add rax, qword ptr [rbp - 0x18]
    rax = v9561;

    // 0x14165172d: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v3581;

    // 0x141651734: mov rax, qword ptr [rbp - 0x130]
    rax = v8759;

    // 0x14165173b: sub rax, r14
    rax = t255;

    // 0x14165173e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v9264;

    // 0x141651745: imul rax, r10
    rax = t256;

    // 0x141651749: add rax, r14
    rax = t257;

    // 0x141651750: mov r14, r9
    r14 = v9538;

    // 0x141651753: mov rax, qword ptr [rbp - 0x118]
    rax = v3322;

    // 0x14165175a: add rcx, r12
    rcx = v9238;

    // 0x14165175d: add rcx, rax
    rcx = t258;

    // 0x141651776: imul rax, r10
    rax = t259;

    // 0x14165177a: add rax, qword ptr [rbp - 0x1a8]
    rax = t260;

    // 0x141651788: add rbx, qword ptr [rbp - 0x140]
    rbx = v8660;

    // 0x14165178f: mov rax, qword ptr [rbp - 0x108]
    rax = v3054;

    // 0x141651796: add rax, rbx
    rax = t261;

    // 0x141651799: neg rbx
    rbx = t262;

    // 0x14165179c: imul rbx, r11
    rbx = v9703;

    // 0x1416517a0: add rbx, rax
    rbx = t263;

    // 0x1416517aa: mov rax, qword ptr [rbp - 0x80]
    rax = v8334;

    // 0x1416517ae: add rax, qword ptr [rbp - 0xe0]
    rax = t264;

    // 0x1416517b5: add rax, qword ptr [rbp - 0xe8]
    rax = v9736;

    // 0x1416517bc: add rax, qword ptr [rbp - 0x30]
    rax = t265;

    // 0x1416517c0: add rax, qword ptr [rbp - 0x58]
    rax = v9752;

    // 0x1416517cb: add r8, qword ptr [rbp - 0x90]
    r8 = v3080;

    // 0x1416517d9: add r15, qword ptr [rbp - 0x148]
    r15 = v8713;

    // 0x1416517e0: mov rax, qword ptr [rbp - 0x110]
    rax = v3093;

    // 0x1416517e7: add rax, r15
    rax = v9798;

    // 0x1416517ea: neg r15
    r15 = t266;

    // 0x1416517ed: imul r15, r11
    r15 = v9816;

    // 0x1416517f1: add r15, rax
    r15 = t267;

    // 0x1416517fb: mov rax, qword ptr [rbp - 0x120]
    rax = v3184;

    // 0x141651802: add rax, r13
    rax = t268;

    // 0x141651805: add rsi, rax
    rsi = v9849;

    // 0x14165180f: mov rax, qword ptr [rbp - 0x60]
    rax = v8961;

    // 0x141651813: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8990;

    // 0x141651817: add rax, rcx
    rax = t269;

    // 0x14165181a: add rax, qword ptr [rbp - 8]
    rax = t270;

    // 0x14165181e: add rax, qword ptr [rbp - 0x10]
    rax = t271;

    // 0x141651822: add rdx, rax
    rdx = v9896;

    // 0x14165182c: add rdi, qword ptr [rbp - 0xa8]
    rdi = v8799;

    // 0x141651833: mov rax, qword ptr [rbp - 0xc8]
    rax = v3132;

    // 0x14165183a: add rax, rdi
    rax = t272;

    // 0x14165183d: neg rdi
    rdi = t273;

    // 0x141651840: imul rdi, r11
    rdi = v9941;

    // 0x141651844: add rdi, rax
    rdi = t274;

    // 0x14165184e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3891;

    // 0x141651855: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7589;

    // 0x14165185c: add rax, rcx
    rax = t275;

    // 0x14165185f: add rax, qword ptr [rbp - 0xc0]
    rax = v9976;

    // 0x141651866: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9469;

    // 0x14165186a: add rcx, rax
    rcx = v9984;

    // 0x141651874: mov rcx, qword ptr [rbp - 0x158]
    rcx = v8577;

    // 0x14165187b: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8548;

    // 0x141651892: add rax, qword ptr [rbp - 0x190]
    rax = t276;

    // 0x141651899: imul rax, qword ptr [rbp - 0x48]
    rax = t277;

    // 0x1416518a5: mov rdx, rcx
    rdx = v10047;

    // 0x1416518b5: add rcx, rax
    rcx = t278;

    // 0x1416518bf: mov rax, qword ptr [rbp - 0xb0]
    rax = v8527;

    // 0x1416518c6: add rax, qword ptr [rbp - 0x198]
    rax = t279;

    // 0x1416518d4: mov rax, qword ptr [rbp - 0x128]
    rax = v8594;

    // 0x1416518e2: add rax, qword ptr [rbp - 0x70]
    rax = t280;

    // 0x1416518e6: add rax, qword ptr [rbp - 0x68]
    rax = t281;

    // 0x1416518ea: add rax, qword ptr [rbp - 0x138]
    rax = v10125;

    // 0x1416518f1: add rax, qword ptr [rbp - 0x98]
    rax = t282;

    // 0x1416518f8: add rax, qword ptr [rbp - 0x20]
    rax = v10141;

    // 0x1416518fc: mov rcx, rax
    rcx = v10149;

    // 0x141651909: add rax, rcx
    rax = t283;

    // 0x14165190c: add rax, qword ptr [rbp - 0x178]
    rax = t284;

    // 0x141651913: mov r12, r14
    r12 = v9625;

    // 0x14165191d: pop rbp
    rbp = v2057;

    // 0x1403ba6f0: mov rsp, r12
    rsp = v10177;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8007;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9530;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9569;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9606;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9637;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9715;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9760;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9779;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9828;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9857;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9904;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9953;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ba700: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
    *(uint64_t*)0x7fff001fef98 = v2059;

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
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x1403afb68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421a45e5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421a45f6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141650205: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141650218: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141650258: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x373cf5000;

    // 0x141650274: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x97e6d375aeb62730;

    // 0x1416502b6: cmp r10, r8
    *(bytes<0>*)<sym> = 0x373cf5000;

    // 0x1416502c4: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2963;

    // 0x1416502cd: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t369;
    *(uint8_t*)0x7fff001fedde = t370;
    *(uint8_t*)0x7fff001feddd = t371;
    *(uint8_t*)0x7fff001feddc = t372;
    *(uint8_t*)0x7fff001feddb = t373;
    *(uint8_t*)0x7fff001fedda = t374;
    *(uint8_t*)0x7fff001fedd9 = t375;
    *(uint64_t*)0x7fff001fedd8 = v2976;

    // 0x1416502d6: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t376;
    *(uint8_t*)0x7fff001fed36 = t377;
    *(uint8_t*)0x7fff001fed35 = t378;
    *(uint8_t*)0x7fff001fed34 = t379;
    *(uint8_t*)0x7fff001fed33 = t380;
    *(uint8_t*)0x7fff001fed32 = t381;
    *(uint8_t*)0x7fff001fed31 = t382;
    *(uint64_t*)0x7fff001fed30 = v2989;

    // 0x1416502e2: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3002;

    // 0x1416502eb: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t383;
    *(uint8_t*)0x7fff001fedc6 = t384;
    *(uint8_t*)0x7fff001fedc5 = t385;
    *(uint8_t*)0x7fff001fedc4 = t386;
    *(uint8_t*)0x7fff001fedc3 = t387;
    *(uint8_t*)0x7fff001fedc2 = t388;
    *(uint8_t*)0x7fff001fedc1 = t389;
    *(uint64_t*)0x7fff001fedc0 = v3015;

    // 0x1416502f7: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t390;
    *(uint8_t*)0x7fff001fed7e = t391;
    *(uint8_t*)0x7fff001fed7d = t392;
    *(uint8_t*)0x7fff001fed7c = t393;
    *(uint8_t*)0x7fff001fed7b = t394;
    *(uint8_t*)0x7fff001fed7a = t395;
    *(uint8_t*)0x7fff001fed79 = t396;
    *(uint64_t*)0x7fff001fed78 = v3028;

    // 0x141650306: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3041;

    // 0x141650315: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t397;
    *(uint8_t*)0x7fff001fed2e = t398;
    *(uint8_t*)0x7fff001fed2d = t399;
    *(uint8_t*)0x7fff001fed2c = t400;
    *(uint8_t*)0x7fff001fed2b = t401;
    *(uint8_t*)0x7fff001fed2a = t402;
    *(uint8_t*)0x7fff001fed29 = t403;
    *(uint64_t*)0x7fff001fed28 = v3054;

    // 0x141650324: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3067;

    // 0x141650330: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t404;
    *(uint8_t*)0x7fff001feda6 = t405;
    *(uint8_t*)0x7fff001feda5 = t406;
    *(uint8_t*)0x7fff001feda4 = t407;
    *(uint8_t*)0x7fff001feda3 = t408;
    *(uint8_t*)0x7fff001feda2 = t409;
    *(uint8_t*)0x7fff001feda1 = t410;
    *(uint64_t*)0x7fff001feda0 = v3080;

    // 0x14165033f: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3093;

    // 0x14165034e: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t411;
    *(uint8_t*)0x7fff001fec86 = t412;
    *(uint8_t*)0x7fff001fec85 = t413;
    *(uint8_t*)0x7fff001fec84 = t414;
    *(uint8_t*)0x7fff001fec83 = t415;
    *(uint8_t*)0x7fff001fec82 = t416;
    *(uint8_t*)0x7fff001fec81 = t417;
    *(uint64_t*)0x7fff001fec80 = v3106;

    // 0x14165035d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t418;
    *(uint8_t*)0x7fff001fed86 = t419;
    *(uint8_t*)0x7fff001fed85 = t420;
    *(uint8_t*)0x7fff001fed84 = t421;
    *(uint8_t*)0x7fff001fed83 = t422;
    *(uint8_t*)0x7fff001fed82 = t423;
    *(uint8_t*)0x7fff001fed81 = t424;
    *(uint64_t*)0x7fff001fed80 = v3119;

    // 0x14165036c: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t425;
    *(uint8_t*)0x7fff001fed6e = t426;
    *(uint8_t*)0x7fff001fed6d = t427;
    *(uint8_t*)0x7fff001fed6c = t428;
    *(uint8_t*)0x7fff001fed6b = t429;
    *(uint8_t*)0x7fff001fed6a = t430;
    *(uint8_t*)0x7fff001fed69 = t431;
    *(uint64_t*)0x7fff001fed68 = v3132;

    // 0x141650373: mov qword ptr [rdi + rsi], r9
    *(uint64_t*)0x7fff001fec78 = v2926;

    // 0x14165038c: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xc0;
    *(uint8_t*)0x7fff001fed16 = 0x4d;
    *(uint8_t*)0x7fff001fed15 = 0x8c;
    *(uint8_t*)0x7fff001fed14 = 0x9c;
    *(uint8_t*)0x7fff001fed13 = 0x7b;
    *(uint8_t*)0x7fff001fed12 = 0xc3;
    *(uint8_t*)0x7fff001fed11 = 0x2a;
    *(uint64_t*)0x7fff001fed10 = v3184;

    // 0x14165039f: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x373cf5000;

    // 0x1416503bc: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3254;

    // 0x1416503ca: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x548;

    // 0x1416503e7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xc0;
    *(uint8_t*)0x7fff001fed1e = 0x4d;
    *(uint8_t*)0x7fff001fed1d = 0x8c;
    *(uint8_t*)0x7fff001fed1c = 0x9c;
    *(uint8_t*)0x7fff001fed1b = 0x7b;
    *(uint8_t*)0x7fff001fed1a = 0xc3;
    *(uint8_t*)0x7fff001fed19 = 0x2a;
    *(uint64_t*)0x7fff001fed18 = v3322;

    // 0x1416503fa: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x373cf5000;

    // 0x141650417: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3392;

    // 0x141650425: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = 0x8c;
    *(uint8_t*)0x7fff001fec8e = 0xfd;
    *(uint8_t*)0x7fff001fec8d = 0x4a;
    *(uint8_t*)0x7fff001fec8c = 0x67;
    *(uint8_t*)0x7fff001fec8b = 0x73;
    *(uint8_t*)0x7fff001fec8a = 0xcf;
    *(uint8_t*)0x7fff001fec89 = 0x50;
    *(uint64_t*)0x7fff001fec88 = v2830;

    // 0x14165042f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x558;

    // 0x141650450: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2913;

    // 0x141650458: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x373cf5000;

    // 0x14165047c: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8bbbc9a14ad7e18f;

    // 0x14165048f: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x8bbbc9a14ad7e190;

    // 0x141650496: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3568;

    // 0x14165049e: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xc0;
    *(uint8_t*)0x7fff001fec96 = 0x4d;
    *(uint8_t*)0x7fff001fec95 = 0x8c;
    *(uint8_t*)0x7fff001fec94 = 0x9c;
    *(uint8_t*)0x7fff001fec93 = 0x7b;
    *(uint8_t*)0x7fff001fec92 = 0xc3;
    *(uint8_t*)0x7fff001fec91 = 0x2a;
    *(uint64_t*)0x7fff001fec90 = v3581;

    // 0x1416504b2: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x1416504e4: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x2624bd971c7b2c5c;

    // 0x1416504f8: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3685;

    // 0x14165052f: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x32ac4;

    // 0x141650549: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141650559: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x4e3de;

    // 0x141650587: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x14f3ff;

    // 0x1416505c2: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xc0;
    *(uint8_t*)0x7fff001fed46 = 0x4d;
    *(uint8_t*)0x7fff001fed45 = 0x8c;
    *(uint8_t*)0x7fff001fed44 = 0x9c;
    *(uint8_t*)0x7fff001fed43 = 0x7b;
    *(uint8_t*)0x7fff001fed42 = 0xc3;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v3891;

    // 0x1416505d0: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x206;

    // 0x1416505e7: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14165060b: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650633: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3965;

    // 0x14165064e: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x32ac4;

    // 0x141650664: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x4e3de;

    // 0x14165068b: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x14f3ff;

    // 0x14165072f: cmp r15d, eax
    *(bytes<0>*)<sym> = 0xffffd53c;

    // 0x141650754: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x32a;

    // 0x141650766: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0xffe9e000;

    // 0x1416507a3: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ef0ca;

    // 0x1416507c4: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4699;

    // 0x1416507d2: mov qword ptr [rdi + r9], rax
    *(uint64_t*)0x7fff001fec78 = v4699;

    // 0x141650805: mov edi, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x14165080d: and edi, eax
    *(bytes<0>*)<sym> = t433;

    // 0x141650814: mov r8d, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x141650817: or r8d, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x14165081a: add ebx, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x14165081d: and ebx, eax
    *(bytes<0>*)<sym> = t436;

    // 0x141650824: neg r8d
    *(bytes<0>*)<sym> = t437;

    // 0x141650827: lea r12d, [r10 + r8]
    *(bytes<0>*)<sym> = t438;

    // 0x14165082b: add r12d, 0x3fff
    *(bytes<0>*)<sym> = t439;

    // 0x141650835: and r12d, edx
    *(bytes<0>*)<sym> = t440;

    // 0x14165083b: cmp edi, ebx
    *(bytes<0>*)<sym> = t441;

    // 0x141650843: cmp r12d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x141650849: mov r10d, r8d
    *(bytes<0>*)<sym> = t443;

    // 0x14165084c: sub r10d, edx
    *(bytes<0>*)<sym> = t444;

    // 0x141650859: mov r11d, eax
    *(bytes<0>*)<sym> = t445;

    // 0x14165085c: shr r11d, 0x15
    *(bytes<0>*)<sym> = t446;

    // 0x141650860: add r8d, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x141650865: cmp r11d, r8d
    *(bytes<0>*)<sym> = t448;

    // 0x14165086d: cmp r10d, r8d
    *(bytes<0>*)<sym> = t449;

    // 0x14165087b: add r11d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x141650882: mov r11d, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x141650885: and r11d, edx
    *(bytes<0>*)<sym> = t452;

    // 0x14165088b: or r14d, edi
    *(bytes<0>*)<sym> = t453;

    // 0x14165088e: mov r15d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x141650891: sub r15d, r14d
    *(bytes<0>*)<sym> = t455;

    // 0x1416508b4: test r11d, r11d
    *(bytes<0>*)<sym> = v4996;

    // 0x1416508bd: cmp r15d, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x1416508c5: movzx ecx, dl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x1416508d4: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t459;
    *(uint8_t*)0x7fff001fed8e = t460;
    *(uint8_t*)0x7fff001fed8d = t461;
    *(uint8_t*)0x7fff001fed8c = t462;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v5119;

    // 0x141650946: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5244;

    // 0x1416509cf: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001fec7f = t459;
    *(uint8_t*)0x7fff001fec7e = t460;
    *(uint8_t*)0x7fff001fec7d = t461;
    *(uint8_t*)0x7fff001fec7c = t462;
    *(uint8_t*)0x7fff001fec7b = t463;
    *(uint8_t*)0x7fff001fec7a = t464;
    *(uint8_t*)0x7fff001fec79 = t465;
    *(uint64_t*)0x7fff001fec78 = v5119;

    // 0x141650a14: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650a1d: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650a2d: mov dword ptr [rsi + r11], r14d
    *(uint8_t*)0x7fff001fec7b = 0x79;
    *(uint8_t*)0x7fff001fec7a = 0x76;
    *(uint8_t*)0x7fff001fec79 = 0x4d;
    *(uint32_t*)0x7fff001fec78 = 0x79764d6e;

    // 0x141650a6d: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650a76: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650a8f: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650a9d: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141650ac8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5776;

    // 0x141650afc: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5834;

    // 0x141650c29: cmp r9, rax
    *(bytes<0>*)<sym> = t466;

    // 0x141650c34: and eax, esi
    *(bytes<0>*)<sym> = t467;

    // 0x141650cf9: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t468;
    *(uint8_t*)0x7fff001fec9e = t469;
    *(uint8_t*)0x7fff001fec9d = t470;
    *(uint8_t*)0x7fff001fec9c = t471;
    *(uint8_t*)0x7fff001fec9b = t472;
    *(uint8_t*)0x7fff001fec9a = t473;
    *(uint8_t*)0x7fff001fec99 = t474;
    *(uint64_t*)0x7fff001fec98 = v6210;

    // 0x141650d0d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6439;

    // 0x141650d57: cmp r8, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x141650d63: movzx ecx, bl
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x141650d66: and esi, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x141650d6b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t479;
    *(uint8_t*)0x7fff001fedee = t480;
    *(uint8_t*)0x7fff001feded = t481;
    *(uint8_t*)0x7fff001fedec = t482;
    *(uint8_t*)0x7fff001fedeb = t483;
    *(uint8_t*)0x7fff001fedea = t484;
    *(uint8_t*)0x7fff001fede9 = t485;
    *(uint64_t*)0x7fff001fede8 = v6549;

    // 0x141650d9e: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t486;
    *(uint8_t*)0x7fff001feca6 = t487;
    *(uint8_t*)0x7fff001feca5 = t488;
    *(uint8_t*)0x7fff001feca4 = t489;
    *(uint8_t*)0x7fff001feca3 = t490;
    *(uint8_t*)0x7fff001feca2 = t491;
    *(uint8_t*)0x7fff001feca1 = t492;
    *(uint64_t*)0x7fff001feca0 = v6620;

    // 0x141650e86: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v6886;

    // 0x141650ed3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdc9a972e0078373b;

    // 0x141650ee7: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6993;

    // 0x141650f1d: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7064;

    // 0x141650f2d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t493;
    *(uint8_t*)0x7fff001fede6 = t494;
    *(uint8_t*)0x7fff001fede5 = t495;
    *(uint8_t*)0x7fff001fede4 = t496;
    *(uint8_t*)0x7fff001fede3 = t497;
    *(uint8_t*)0x7fff001fede2 = t498;
    *(uint8_t*)0x7fff001fede1 = t499;
    *(uint64_t*)0x7fff001fede0 = v6899;

    // 0x141650fed: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v7310;

    // 0x141651015: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7358;

    // 0x141651064: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5d5c658c4c2fff83;

    // 0x1416510d8: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t500;
    *(uint8_t*)0x7fff001fecb6 = t501;
    *(uint8_t*)0x7fff001fecb5 = t502;
    *(uint8_t*)0x7fff001fecb4 = t503;
    *(uint8_t*)0x7fff001fecb3 = t504;
    *(uint8_t*)0x7fff001fecb2 = t505;
    *(uint8_t*)0x7fff001fecb1 = t506;
    *(uint64_t*)0x7fff001fecb0 = v7589;

    // 0x1416510f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t507;
    *(uint8_t*)0x7fff001fed76 = t508;
    *(uint8_t*)0x7fff001fed75 = t509;
    *(uint8_t*)0x7fff001fed74 = t510;
    *(uint8_t*)0x7fff001fed73 = t511;
    *(uint8_t*)0x7fff001fed72 = t512;
    *(uint8_t*)0x7fff001fed71 = t513;
    *(uint64_t*)0x7fff001fed70 = v7626;

    // 0x141651103: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t514;
    *(uint8_t*)0x7fff001fecc6 = t515;
    *(uint8_t*)0x7fff001fecc5 = t516;
    *(uint8_t*)0x7fff001fecc4 = t517;
    *(uint8_t*)0x7fff001fecc3 = t518;
    *(uint8_t*)0x7fff001fecc2 = t519;
    *(uint8_t*)0x7fff001fecc1 = t520;
    *(uint64_t*)0x7fff001fecc0 = v7645;

    // 0x14165113b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7514;

    // 0x14165114c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t521;
    *(uint8_t*)0x7fff001fecbe = t522;
    *(uint8_t*)0x7fff001fecbd = t523;
    *(uint8_t*)0x7fff001fecbc = t524;
    *(uint8_t*)0x7fff001fecbb = t525;
    *(uint8_t*)0x7fff001fecba = t526;
    *(uint8_t*)0x7fff001fecb9 = t527;
    *(uint64_t*)0x7fff001fecb8 = v7749;

    // 0x141651225: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fee47 = t528;
    *(uint8_t*)0x7fff001fee46 = t529;
    *(uint8_t*)0x7fff001fee45 = t530;
    *(uint8_t*)0x7fff001fee44 = t531;
    *(uint8_t*)0x7fff001fee43 = t532;
    *(uint8_t*)0x7fff001fee42 = t533;
    *(uint8_t*)0x7fff001fee41 = t534;
    *(uint64_t*)0x7fff001fee40 = v7757;

    // 0x141651228: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
    *(uint64_t*)0x7fff001fee48 = v8007;

    // 0x1416512a3: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t542;
    *(uint8_t*)0x7fff001fedae = t543;
    *(uint8_t*)0x7fff001fedad = t544;
    *(uint8_t*)0x7fff001fedac = t545;
    *(uint8_t*)0x7fff001fedab = t546;
    *(uint8_t*)0x7fff001fedaa = t547;
    *(uint8_t*)0x7fff001feda9 = t548;
    *(uint64_t*)0x7fff001feda8 = v8159;

    // 0x1416512b1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8186;

    // 0x1416512be: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t549;
    *(uint8_t*)0x7fff001fede6 = t550;
    *(uint8_t*)0x7fff001fede5 = t551;
    *(uint8_t*)0x7fff001fede4 = t552;
    *(uint8_t*)0x7fff001fede3 = t553;
    *(uint8_t*)0x7fff001fede2 = t554;
    *(uint8_t*)0x7fff001fede1 = t555;
    *(uint64_t*)0x7fff001fede0 = v8209;

    // 0x1416512ed: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8251;

    // 0x141651309: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8274;

    // 0x141651324: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t556;
    *(uint8_t*)0x7fff001fed56 = t557;
    *(uint8_t*)0x7fff001fed55 = t558;
    *(uint8_t*)0x7fff001fed54 = t559;
    *(uint8_t*)0x7fff001fed53 = t560;
    *(uint8_t*)0x7fff001fed52 = t561;
    *(uint8_t*)0x7fff001fed51 = t562;
    *(uint64_t*)0x7fff001fed50 = v8303;

    // 0x14165132f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t563;
    *(uint8_t*)0x7fff001fedb6 = t564;
    *(uint8_t*)0x7fff001fedb5 = t565;
    *(uint8_t*)0x7fff001fedb4 = t566;
    *(uint8_t*)0x7fff001fedb3 = t567;
    *(uint8_t*)0x7fff001fedb2 = t568;
    *(uint8_t*)0x7fff001fedb1 = t569;
    *(uint64_t*)0x7fff001fedb0 = v8334;

    // 0x14165133d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8365;

    // 0x14165134b: sub qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t570;
    *(uint8_t*)0x7fff001fee06 = t571;
    *(uint8_t*)0x7fff001fee05 = t572;
    *(uint8_t*)0x7fff001fee04 = t573;
    *(uint8_t*)0x7fff001fee03 = t574;
    *(uint8_t*)0x7fff001fee02 = t575;
    *(uint8_t*)0x7fff001fee01 = t576;
    *(uint64_t*)0x7fff001fee00 = t238;

    // 0x14165136d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x44;
    *(uint8_t*)0x7fff001fed96 = 0x5d;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0x12;
    *(uint8_t*)0x7fff001fed93 = 0xb2;
    *(uint8_t*)0x7fff001fed92 = 0xc9;
    *(uint8_t*)0x7fff001fed91 = 0xf7;
    *(uint64_t*)0x7fff001fed90 = v8419;

    // 0x141651389: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t577;
    *(uint8_t*)0x7fff001fedf6 = t578;
    *(uint8_t*)0x7fff001fedf5 = t579;
    *(uint8_t*)0x7fff001fedf4 = t580;
    *(uint8_t*)0x7fff001fedf3 = t581;
    *(uint8_t*)0x7fff001fedf2 = t582;
    *(uint8_t*)0x7fff001fedf1 = t583;
    *(uint64_t*)0x7fff001fedf0 = v8443;

    // 0x14165139b: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t584;
    *(uint8_t*)0x7fff001fee2e = t585;
    *(uint8_t*)0x7fff001fee2d = t586;
    *(uint8_t*)0x7fff001fee2c = t587;
    *(uint8_t*)0x7fff001fee2b = t588;
    *(uint8_t*)0x7fff001fee2a = t589;
    *(uint8_t*)0x7fff001fee29 = t590;
    *(uint64_t*)0x7fff001fee28 = v8460;

    // 0x1416513ad: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t591;
    *(uint8_t*)0x7fff001fece6 = t592;
    *(uint8_t*)0x7fff001fece5 = t593;
    *(uint8_t*)0x7fff001fece4 = t594;
    *(uint8_t*)0x7fff001fece3 = t595;
    *(uint8_t*)0x7fff001fece2 = t596;
    *(uint8_t*)0x7fff001fece1 = t597;
    *(uint64_t*)0x7fff001fece0 = v8477;

    // 0x1416513b8: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t598;
    *(uint8_t*)0x7fff001fee26 = t599;
    *(uint8_t*)0x7fff001fee25 = t600;
    *(uint8_t*)0x7fff001fee24 = t601;
    *(uint8_t*)0x7fff001fee23 = t602;
    *(uint8_t*)0x7fff001fee22 = t603;
    *(uint8_t*)0x7fff001fee21 = t604;
    *(uint64_t*)0x7fff001fee20 = v8492;

    // 0x1416513d8: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x3b;
    *(uint8_t*)0x7fff001fed81 = 0x6;
    *(uint64_t*)0x7fff001fed80 = v8527;

    // 0x1416513e5: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x80;
    *(uint8_t*)0x7fff001fecd6 = 0xf8;
    *(uint8_t*)0x7fff001fecd5 = 0xc8;
    *(uint8_t*)0x7fff001fecd4 = 0x99;
    *(uint8_t*)0x7fff001fecd3 = 0xb0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0xc7;
    *(uint64_t*)0x7fff001fecd0 = v8548;

    // 0x1416513fd: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x41;
    *(uint8_t*)0x7fff001fecde = 0x23;
    *(uint8_t*)0x7fff001fecdd = 0x8c;
    *(uint8_t*)0x7fff001fecdc = 0x7c;
    *(uint8_t*)0x7fff001fecdb = 0xca;
    *(uint8_t*)0x7fff001fecda = 0x7e;
    *(uint8_t*)0x7fff001fecd9 = 0x57;
    *(uint64_t*)0x7fff001fecd8 = v8577;

    // 0x141651412: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xb6;
    *(uint8_t*)0x7fff001fed0e = 0xef;
    *(uint8_t*)0x7fff001fed0d = 0xc7;
    *(uint8_t*)0x7fff001fed0c = 0x70;
    *(uint8_t*)0x7fff001fed0b = 0xb;
    *(uint8_t*)0x7fff001fed0a = 0xc4;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v8594;

    // 0x14165145c: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t605;
    *(uint8_t*)0x7fff001fecf6 = t606;
    *(uint8_t*)0x7fff001fecf5 = t607;
    *(uint8_t*)0x7fff001fecf4 = t608;
    *(uint8_t*)0x7fff001fecf3 = t609;
    *(uint8_t*)0x7fff001fecf2 = t610;
    *(uint8_t*)0x7fff001fecf1 = t611;
    *(uint64_t*)0x7fff001fecf0 = v8660;

    // 0x141651490: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t612;
    *(uint8_t*)0x7fff001fecee = t613;
    *(uint8_t*)0x7fff001feced = t614;
    *(uint8_t*)0x7fff001fecec = t615;
    *(uint8_t*)0x7fff001feceb = t616;
    *(uint8_t*)0x7fff001fecea = t617;
    *(uint8_t*)0x7fff001fece9 = t618;
    *(uint64_t*)0x7fff001fece8 = v8713;

    // 0x1416514a7: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t619;
    *(uint8_t*)0x7fff001fed06 = t620;
    *(uint8_t*)0x7fff001fed05 = t621;
    *(uint8_t*)0x7fff001fed04 = t622;
    *(uint8_t*)0x7fff001fed03 = t623;
    *(uint8_t*)0x7fff001fed02 = t624;
    *(uint8_t*)0x7fff001fed01 = t625;
    *(uint64_t*)0x7fff001fed00 = v8759;

    // 0x1416514d1: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t626;
    *(uint8_t*)0x7fff001fed8e = t627;
    *(uint8_t*)0x7fff001fed8d = t628;
    *(uint8_t*)0x7fff001fed8c = t629;
    *(uint8_t*)0x7fff001fed8b = t630;
    *(uint8_t*)0x7fff001fed8a = t631;
    *(uint8_t*)0x7fff001fed89 = t632;
    *(uint64_t*)0x7fff001fed88 = v8799;

    // 0x1416514e9: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8836;

    // 0x14165150b: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t633;
    *(uint8_t*)0x7fff001fedc6 = t634;
    *(uint8_t*)0x7fff001fedc5 = t635;
    *(uint8_t*)0x7fff001fedc4 = t636;
    *(uint8_t*)0x7fff001fedc3 = t637;
    *(uint8_t*)0x7fff001fedc2 = t638;
    *(uint8_t*)0x7fff001fedc1 = t639;
    *(uint64_t*)0x7fff001fedc0 = v8867;

    // 0x141651523: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t640;
    *(uint8_t*)0x7fff001fedce = t641;
    *(uint8_t*)0x7fff001fedcd = t642;
    *(uint8_t*)0x7fff001fedcc = t643;
    *(uint8_t*)0x7fff001fedcb = t644;
    *(uint8_t*)0x7fff001fedca = t645;
    *(uint8_t*)0x7fff001fedc9 = t646;
    *(uint64_t*)0x7fff001fedc8 = v8900;

    // 0x14165153e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8935;

    // 0x141651552: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t647;
    *(uint8_t*)0x7fff001fedd6 = t648;
    *(uint8_t*)0x7fff001fedd5 = t649;
    *(uint8_t*)0x7fff001fedd4 = t650;
    *(uint8_t*)0x7fff001fedd3 = t651;
    *(uint8_t*)0x7fff001fedd2 = t652;
    *(uint8_t*)0x7fff001fedd1 = t653;
    *(uint64_t*)0x7fff001fedd0 = v8961;

    // 0x141651561: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t654;
    *(uint8_t*)0x7fff001fedf6 = t655;
    *(uint8_t*)0x7fff001fedf5 = t656;
    *(uint8_t*)0x7fff001fedf4 = t657;
    *(uint8_t*)0x7fff001fedf3 = t658;
    *(uint8_t*)0x7fff001fedf2 = t659;
    *(uint8_t*)0x7fff001fedf1 = t660;
    *(uint64_t*)0x7fff001fedf0 = v8990;

    // 0x141651573: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t661;
    *(uint8_t*)0x7fff001fee2e = t662;
    *(uint8_t*)0x7fff001fee2d = t663;
    *(uint8_t*)0x7fff001fee2c = t664;
    *(uint8_t*)0x7fff001fee2b = t665;
    *(uint8_t*)0x7fff001fee2a = t666;
    *(uint8_t*)0x7fff001fee29 = t667;
    *(uint64_t*)0x7fff001fee28 = v9023;

    // 0x14165157a: sub qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t668;
    *(uint8_t*)0x7fff001fee26 = t669;
    *(uint8_t*)0x7fff001fee25 = t670;
    *(uint8_t*)0x7fff001fee24 = t671;
    *(uint8_t*)0x7fff001fee23 = t672;
    *(uint8_t*)0x7fff001fee22 = t673;
    *(uint8_t*)0x7fff001fee21 = t674;
    *(uint64_t*)0x7fff001fee20 = t245;

    // 0x141651595: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t675;
    *(uint8_t*)0x7fff001fedfe = t676;
    *(uint8_t*)0x7fff001fedfd = t677;
    *(uint8_t*)0x7fff001fedfc = t678;
    *(uint8_t*)0x7fff001fedfb = t679;
    *(uint8_t*)0x7fff001fedfa = t680;
    *(uint8_t*)0x7fff001fedf9 = t681;
    *(uint64_t*)0x7fff001fedf8 = v9075;

    // 0x1416515b1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t682;
    *(uint8_t*)0x7fff001fed9e = t683;
    *(uint8_t*)0x7fff001fed9d = t684;
    *(uint8_t*)0x7fff001fed9c = t685;
    *(uint8_t*)0x7fff001fed9b = t686;
    *(uint8_t*)0x7fff001fed9a = t687;
    *(uint8_t*)0x7fff001fed99 = t688;
    *(uint64_t*)0x7fff001fed98 = v9114;

    // 0x1416515c8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t689;
    *(uint8_t*)0x7fff001fee16 = t690;
    *(uint8_t*)0x7fff001fee15 = t691;
    *(uint8_t*)0x7fff001fee14 = t692;
    *(uint8_t*)0x7fff001fee13 = t693;
    *(uint8_t*)0x7fff001fee12 = t694;
    *(uint8_t*)0x7fff001fee11 = t695;
    *(uint64_t*)0x7fff001fee10 = v9139;

    // 0x1416515d4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t696;
    *(uint8_t*)0x7fff001fede6 = t697;
    *(uint8_t*)0x7fff001fede5 = t698;
    *(uint8_t*)0x7fff001fede4 = t699;
    *(uint8_t*)0x7fff001fede3 = t700;
    *(uint8_t*)0x7fff001fede2 = t701;
    *(uint8_t*)0x7fff001fede1 = t702;
    *(uint64_t*)0x7fff001fede0 = v9160;

    // 0x1416515f8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9203;

    // 0x141651648: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t703;
    *(uint8_t*)0x7fff001fed7e = t704;
    *(uint8_t*)0x7fff001fed7d = t705;
    *(uint8_t*)0x7fff001fed7c = t706;
    *(uint8_t*)0x7fff001fed7b = t707;
    *(uint8_t*)0x7fff001fed7a = t708;
    *(uint8_t*)0x7fff001fed79 = t709;
    *(uint64_t*)0x7fff001fed78 = v9264;

    // 0x141651665: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t710;
    *(uint8_t*)0x7fff001fee06 = t711;
    *(uint8_t*)0x7fff001fee05 = t712;
    *(uint8_t*)0x7fff001fee04 = t713;
    *(uint8_t*)0x7fff001fee03 = t714;
    *(uint8_t*)0x7fff001fee02 = t715;
    *(uint8_t*)0x7fff001fee01 = t716;
    *(uint64_t*)0x7fff001fee00 = v9306;

    // 0x141651686: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9355;

    // 0x1416516b9: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t717;
    *(uint8_t*)0x7fff001fee26 = t718;
    *(uint8_t*)0x7fff001fee25 = t719;
    *(uint8_t*)0x7fff001fee24 = t720;
    *(uint8_t*)0x7fff001fee23 = t721;
    *(uint8_t*)0x7fff001fee22 = t722;
    *(uint8_t*)0x7fff001fee21 = t723;
    *(uint64_t*)0x7fff001fee20 = v9412;

    // 0x1416516e1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9469;

    // 0x1416516ed: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9486;

    // 0x14165170f: mov qword ptr [r9 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t724;
    *(uint8_t*)0x7fff001fee76 = t725;
    *(uint8_t*)0x7fff001fee75 = t726;
    *(uint8_t*)0x7fff001fee74 = t727;
    *(uint8_t*)0x7fff001fee73 = t728;
    *(uint8_t*)0x7fff001fee72 = t729;
    *(uint8_t*)0x7fff001fee71 = t730;
    *(uint64_t*)0x7fff001fee70 = v9530;

    // 0x141651729: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t731;
    *(uint8_t*)0x7fff001fee8e = t732;
    *(uint8_t*)0x7fff001fee8d = t733;
    *(uint8_t*)0x7fff001fee8c = t734;
    *(uint8_t*)0x7fff001fee8b = t735;
    *(uint8_t*)0x7fff001fee8a = t736;
    *(uint8_t*)0x7fff001fee89 = t737;
    *(uint64_t*)0x7fff001fee88 = v9569;

    // 0x14165174c: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t738;
    *(uint8_t*)0x7fff001fee96 = t739;
    *(uint8_t*)0x7fff001fee95 = t740;
    *(uint8_t*)0x7fff001fee94 = t741;
    *(uint8_t*)0x7fff001fee93 = t742;
    *(uint8_t*)0x7fff001fee92 = t743;
    *(uint8_t*)0x7fff001fee91 = t744;
    *(uint64_t*)0x7fff001fee90 = v9606;

    // 0x141651760: mov qword ptr [r14 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t745;
    *(uint8_t*)0x7fff001feece = t746;
    *(uint8_t*)0x7fff001feecd = t747;
    *(uint8_t*)0x7fff001feecc = t748;
    *(uint8_t*)0x7fff001feecb = t749;
    *(uint8_t*)0x7fff001feeca = t750;
    *(uint8_t*)0x7fff001feec9 = t751;
    *(uint64_t*)0x7fff001feec8 = v9637;

    // 0x141651781: mov qword ptr [r14 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t752;
    *(uint8_t*)0x7fff001feeee = t753;
    *(uint8_t*)0x7fff001feeed = t754;
    *(uint8_t*)0x7fff001feeec = t755;
    *(uint8_t*)0x7fff001feeeb = t756;
    *(uint8_t*)0x7fff001feeea = t757;
    *(uint8_t*)0x7fff001feee9 = t758;
    *(uint64_t*)0x7fff001feee8 = v9666;

    // 0x1416517a3: mov qword ptr [r14 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t759;
    *(uint8_t*)0x7fff001fef2e = t760;
    *(uint8_t*)0x7fff001fef2d = t761;
    *(uint8_t*)0x7fff001fef2c = t762;
    *(uint8_t*)0x7fff001fef2b = t763;
    *(uint8_t*)0x7fff001fef2a = t764;
    *(uint8_t*)0x7fff001fef29 = t765;
    *(uint64_t*)0x7fff001fef28 = v9715;

    // 0x1416517c4: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t766;
    *(uint8_t*)0x7fff001fef36 = t767;
    *(uint8_t*)0x7fff001fef35 = t768;
    *(uint8_t*)0x7fff001fef34 = t769;
    *(uint8_t*)0x7fff001fef33 = t770;
    *(uint8_t*)0x7fff001fef32 = t771;
    *(uint8_t*)0x7fff001fef31 = t772;
    *(uint64_t*)0x7fff001fef30 = v9760;

    // 0x1416517d2: mov qword ptr [r14 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t773;
    *(uint8_t*)0x7fff001fef46 = t774;
    *(uint8_t*)0x7fff001fef45 = t775;
    *(uint8_t*)0x7fff001fef44 = t776;
    *(uint8_t*)0x7fff001fef43 = t777;
    *(uint8_t*)0x7fff001fef42 = t778;
    *(uint8_t*)0x7fff001fef41 = t779;
    *(uint64_t*)0x7fff001fef40 = v9779;

    // 0x1416517f4: mov qword ptr [r14 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = t780;
    *(uint8_t*)0x7fff001fef6e = t781;
    *(uint8_t*)0x7fff001fef6d = t782;
    *(uint8_t*)0x7fff001fef6c = t783;
    *(uint8_t*)0x7fff001fef6b = t784;
    *(uint8_t*)0x7fff001fef6a = t785;
    *(uint8_t*)0x7fff001fef69 = t786;
    *(uint64_t*)0x7fff001fef68 = v9828;

    // 0x141651808: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t787;
    *(uint8_t*)0x7fff001fef96 = t788;
    *(uint8_t*)0x7fff001fef95 = t789;
    *(uint8_t*)0x7fff001fef94 = t790;
    *(uint8_t*)0x7fff001fef93 = t791;
    *(uint8_t*)0x7fff001fef92 = t792;
    *(uint8_t*)0x7fff001fef91 = t793;
    *(uint64_t*)0x7fff001fef90 = v9857;

    // 0x141651825: mov qword ptr [r14 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t794;
    *(uint8_t*)0x7fff001fef9e = t795;
    *(uint8_t*)0x7fff001fef9d = t796;
    *(uint8_t*)0x7fff001fef9c = t797;
    *(uint8_t*)0x7fff001fef9b = t798;
    *(uint8_t*)0x7fff001fef9a = t799;
    *(uint8_t*)0x7fff001fef99 = t800;
    *(uint64_t*)0x7fff001fef98 = v9904;

    // 0x141651847: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t801;
    *(uint8_t*)0x7fff001fefb6 = t802;
    *(uint8_t*)0x7fff001fefb5 = t803;
    *(uint8_t*)0x7fff001fefb4 = t804;
    *(uint8_t*)0x7fff001fefb3 = t805;
    *(uint8_t*)0x7fff001fefb2 = t806;
    *(uint8_t*)0x7fff001fefb1 = t807;
    *(uint64_t*)0x7fff001fefb0 = v9953;

    // 0x14165186d: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t808;
    *(uint8_t*)0x7fff001fefde = t809;
    *(uint8_t*)0x7fff001fefdd = t810;
    *(uint8_t*)0x7fff001fefdc = t811;
    *(uint8_t*)0x7fff001fefdb = t812;
    *(uint8_t*)0x7fff001fefda = t813;
    *(uint8_t*)0x7fff001fefd9 = t814;
    *(uint64_t*)0x7fff001fefd8 = v9994;

    // 0x1416518b8: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t815;
    *(uint8_t*)0x7fff001fefe6 = t816;
    *(uint8_t*)0x7fff001fefe5 = t817;
    *(uint8_t*)0x7fff001fefe4 = t818;
    *(uint8_t*)0x7fff001fefe3 = t819;
    *(uint8_t*)0x7fff001fefe2 = t820;
    *(uint8_t*)0x7fff001fefe1 = t821;
    *(uint64_t*)0x7fff001fefe0 = v10067;

    // 0x1416518cd: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t822;
    *(uint8_t*)0x7fff001fefee = t823;
    *(uint8_t*)0x7fff001fefed = t824;
    *(uint8_t*)0x7fff001fefec = t825;
    *(uint8_t*)0x7fff001fefeb = t826;
    *(uint8_t*)0x7fff001fefea = t827;
    *(uint8_t*)0x7fff001fefe9 = t828;
    *(uint64_t*)0x7fff001fefe8 = v10088;

    // 0x1403ba6f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403ba6f8;

    // 0x1403ba700: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ba704;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t829;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t829;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t830;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t830;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t831;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t831;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t832;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t832;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t833;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t833;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t834;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t834;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t835;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t835;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t836;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t836;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t837;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t837;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t838;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t838;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t839;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t839;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t840;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t840;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t841;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t841;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t842;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t842;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t843;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t843;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t844;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t844;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t845;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t845;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t846;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t846;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t847;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t847;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t848;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t848;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t849;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t849;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t850;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t850;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t851;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t851;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t852;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t852;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t853;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t853;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t854;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t854;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t855;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t855;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t856;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t856;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t857;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t857;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t858;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t858;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t859;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t859;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t860;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t860;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t861;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t861;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t862;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t862;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t863;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t863;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t864;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t864;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t865;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t865;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t866;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t866;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t867;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t867;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t868;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t868;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t869;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t869;
```
