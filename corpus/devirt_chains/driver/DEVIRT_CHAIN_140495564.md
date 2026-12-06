# Devirtualized pseudocode — chain driver_140495564

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140495564` |
| seed | `0xfd44f25d7022ff5a` |
| insns_emulated | `4000` |
| expected_insns | `1472` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8515bed47459af0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1360 |
| raw mem_writes | 6456 |
| stmts after lifting | 2964 |
| constant-only writes before fold | 1595 |
| constant-only writes after fold  | 1595 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 939 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.69 |

## Final register state (meta.final_regs)

```
   rax = 0x8515bed474587ac
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8515bed47459af2
```

## CSE common sub-expressions

```
    t1 = (v4914 ^ v4910)
    t2 = (v4916 * v4910)
    t3 = (v4927 >> 0x3c)
    t4 = (v4936 >> 0x20)
    t5 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
    t6 = (v4954 ^ v4952)
    t7 = (v4958 * v4952)
    t8 = (v4969 >> 0x3c)
    t9 = (v4978 >> 0x20)
   t10 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t11 = (v4945 ^ v4923)
   t12 = (v4994 * v4910)
   t13 = (v4987 ^ v4965)
   t14 = (v5005 * v4952)
   t15 = (v5018 ^ v5016)
   t16 = (v5020 * v5016)
   t17 = (v5031 >> 0x3c)
   t18 = (v5040 >> 0x20)
   t19 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t20 = (v5049 ^ v5027)
   t21 = (v5056 * v5016)
   t22 = (v5001 ^ v5012)
   t23 = (v5085 + v5067)
   t24 = (v5063 ^ v5012)
   t25 = concat(0x0, ((v5124 == 0) ? 0x1 : 0x0))
   t26 = concat(0x0, ((v5124 == 1) ? 0x1 : 0x0))
   t27 = (v5143 ^ v5141)
   t28 = (v5145 * v5141)
   t29 = (v5156 >> 0x3c)
   t30 = (v5165 >> 0x20)
   t31 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
   t32 = (v5174 ^ v5152)
   t33 = (v5198 * v5141)
   t34 = (v5205 ^ v5012)
   t35 = concat(0x0, ((v5238 == 0) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v5238 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v5255)
   t38 = (v5260 ^ v5258)
   t39 = (v5262 * v5258)
   t40 = (v5273 >> 0x3c)
   t41 = (v5282 >> 0x20)
   t42 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
   t43 = zext<?>(v5315)
   t44 = (v5291 ^ v5269)
   t45 = (v5330 * v5258)
   t46 = (v5337 ^ v5012)
   t47 = concat(0x0, ((v5370 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v5370 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5387)
   t50 = zext<?>(v5707)
   t51 = (v5087 * v5708)
   t52 = (v5754 - v5726)
   t53 = (v5764 + v5726)
   t54 = (v5892 - v5884)
   t55 = (v5902 + v5894)
   t56 = (v6161 - v5916)
   t57 = (v6370 - v5916)
   t58 = (v6372 - v6184)
   t59 = (v6388 + v6380)
   t60 = (v6402 ^ v6398)
   t61 = (v6404 * v6398)
   t62 = (v6415 >> 0x3c)
   t63 = (v6424 >> 0x20)
   t64 = (v6426 >> (zext<64>(extract<7:0>(v6417)) & 0x3f))
   t65 = (v5183 ^ v6440)
   t66 = (v6442 * v6440)
   t67 = (v6453 >> 0x3c)
   t68 = (v6462 >> 0x20)
   t69 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
   t70 = (v6433 ^ v6411)
   t71 = (v6478 * v6398)
   t72 = (v6471 ^ v6449)
   t73 = (v6489 * v6440)
   t74 = (v6496 ^ v6485)
   t75 = (v6507 ^ v6500)
   t76 = (v6518 ^ v6516)
   t77 = (v6520 * v6516)
   t78 = (v6531 >> 0x3c)
   t79 = (v6540 >> 0x20)
   t80 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
   t81 = (v6549 ^ v6527)
   t82 = (v6556 * v6516)
   t83 = (v6563 ^ v6485)
   t84 = (v6574 ^ v6567)
   t85 = (v6585 ^ v6583)
   t86 = (v6587 * v6583)
   t87 = (v6598 >> 0x3c)
   t88 = (v6607 >> 0x20)
   t89 = (v6609 >> (zext<64>(extract<7:0>(v6600)) & 0x3f))
   t90 = (v6576 | v6509)
   t91 = (v6616 ^ v6594)
   t92 = (v6630 * v6583)
   t93 = (v6637 ^ v6485)
   t94 = (v6648 ^ v6641)
   t95 = (v6683 + v5916)
   t96 = (v6693 - v6685)
   t97 = (v6650 | v6623)
   t98 = concat(0x0, ((v6725 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6731)
  t100 = (v6400 ^ v6741)
  t101 = (v6743 * v6741)
  t102 = (v6754 >> 0x3c)
  t103 = (v6763 >> 0x20)
  t104 = (v6765 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t105 = (v6772 ^ v6750)
  t106 = (v6779 * v6741)
  t107 = (v6786 ^ v6485)
  t108 = (v6808 - v5916)
  t109 = (v6810 - v6184)
  t110 = (v6826 - v6716)
  t111 = (v6842 + v6834)
  t112 = (v6685 + v2805)
  t113 = (v6852 + v6716)
  t114 = (v6868 + v6860)
  t115 = (v6844 * v6739)
  t116 = (v6870 + v6878)
  t117 = (v7351 - v7270)
  t118 = (v7365 - v7270)
  t119 = (v7270 + v7361)
  t120 = (v7367 - v7361)
  t121 = (v7353 - v7361)
  t122 = (v7375 + v7399)
  t123 = (v7391 - v7399)
  t124 = (v7411 * v6882)
  t125 = (v7419 + v7403)
  t126 = zext<?>(v7444)
  t127 = zext<?>(v7447)
  t128 = zext<?>(v7455)
  t129 = zext<?>(v7466)
  t130 = zext<?>(v7471)
  t131 = zext<?>(v7479)
  t132 = zext<?>(v7488)
  t133 = zext<?>(v7497)
  t134 = zext<?>(v7506)
  t135 = (v7514 >> 0x15)
  t136 = (v7523 >> 0x14)
  t137 = zext<?>(v7532)
  t138 = concat(0x0, ((v7549 == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7574)
  t141 = zext<?>(v7585)
  t142 = zext<?>(v7590)
  t143 = zext<?>(v7599)
  t144 = (v7600 << 0x15)
  t145 = (v7507 | v7610)
  t146 = zext<?>(v7626)
  t147 = zext<?>(v7634)
  t148 = (v7644 >> 0x2a)
  t149 = (v7642 >> 0x29)
  t150 = zext<?>(v7660)
  t151 = concat(0x0, ((v7680 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v7684)
  t153 = zext<?>(v7687)
  t154 = concat(0x0, ((v7704 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7712)
  t156 = concat(0x0, (((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v7737)
  t158 = zext<?>(v7746)
  t159 = concat(0x0, ((v7767 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v7771)
  t161 = zext<?>(v7780)
  t162 = zext<?>(v7783)
  t163 = zext<?>(v7791)
  t164 = zext<?>(v7801)
  t165 = zext<?>(v7812)
  t166 = zext<?>(v7821)
  t167 = (v7822 << 0x2a)
  t168 = (v7617 & v7839)
  t169 = (v7841 | v7832)
  t170 = zext<?>(v7857)
  t171 = zext<?>(v7865)
  t172 = (v7873 >> 0x3f)
  t173 = concat(0x374, ((v7886 == 1) ? 0x1 : 0x0))
  t174 = concat(0x0, (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))
  t175 = concat(0x0, (((v7704 == 1) ? 0x1 : 0x0) | (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0))))
  t176 = concat(0x0, ((v7913 == 1) ? 0x1 : 0x0))
  t177 = concat(0x0, (((v7913 == 1) ? 0x1 : 0x0) & (((v7704 == 1) ? 0x1 : 0x0) | (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))))
  t178 = concat(0x0, ((((v7913 == 1) ? 0x1 : 0x0) & (((v7704 == 1) ? 0x1 : 0x0) | (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))) | ((v7886 == 1) ? 0x1 : 0x0)))
  t179 = concat(0x0, (((((v7913 == 1) ? 0x1 : 0x0) & (((v7704 == 1) ? 0x1 : 0x0) | (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))) | ((v7886 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7875)))
  t180 = concat(extract<63:8>(v7875), (((~(v7940) & ~(v7944)) == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v7767 == 1) ? 0x1 : 0x0) & (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) | (((v7767 == 1) ? 0x1 : 0x0) & (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0))))
  t183 = zext<?>(v7962)
  t184 = concat(0x0, ((v7969 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, (((v7969 == 1) ? 0x1 : 0x0) & ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) | (((v7767 == 1) ? 0x1 : 0x0) & (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0)))))
  t186 = concat(0x0, ((((v7969 == 1) ? 0x1 : 0x0) & ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) | (((v7767 == 1) ? 0x1 : 0x0) & (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0)))) | (((~(v7940) & ~(v7944)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, (((((v7969 == 1) ? 0x1 : 0x0) & ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) | (((v7767 == 1) ? 0x1 : 0x0) & (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0)))) | (((~(v7940) & ~(v7944)) == 1) ? 0x1 : 0x0)) ^ (((((v7913 == 1) ? 0x1 : 0x0) & (((v7704 == 1) ? 0x1 : 0x0) | (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))) | ((v7886 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7875))))
  t188 = zext<?>(v7995)
  t189 = (v7996 << 0x3f)
  t190 = ((extract<0:0>((v7848 >> 0x3f)) == 0) ? v7848 : (v7848 & (v7848 - 0x8000000000000000)))
  t191 = (v8006 | v7998)
  t192 = (v8017 | v6739)
  t193 = (v8039 | v7326)
  t194 = (v8053 - v8008)
  t195 = (v8055 * v8046)
  t196 = (v8063 + v8008)
  t197 = (v8086 | v5240)
  t198 = (v8095 | v5736)
  t199 = (v8088 | v8097)
  t200 = (v8113 * v8115)
  t201 = (v8104 * v8115)
  t202 = (v8127 * v8125)
  t203 = (v8129 + v8117)
  t204 = (v8121 * v8111)
  t205 = (v8254 * v8115)
  t206 = (v8262 + v8256)
  t207 = (v8277 + v8269)
  t208 = (v8279 + v8250)
  t209 = (v8319 + v8256)
  t210 = (v8334 + v8326)
  t211 = (v8115 * v8125)
  t212 = (v8336 + v8307)
  t213 = (v8299 + v8360)
  t214 = (v8348 - v8360)
  t215 = (v8380 + v8372)
  t216 = (v8364 + v8392)
  t217 = (v8372 - v8392)
  t218 = (v8404 * v8412)
  t219 = (v8414 + v8396)
  t220 = (v8446 - v8439)
  t221 = (v8456 + v8448)
  t222 = (v8542 | v8358)
  t223 = (v8535 | v8544)
  t224 = (v8458 * v8564)
  t225 = (v8525 + v8571)
  t226 = (v8649 | v8651)
  t227 = (v8653 | v8642)
  t228 = (v8660 * v8605)
  t229 = (v8681 + v8667)
  t230 = (v8720 * v8651)
  t231 = (v8728 - v8736)
  t232 = (v8766 + v8736)
  t233 = (v8768 + v8762)
  t234 = (v8786 - v8776)
  t235 = (v8788 + v8796)
  t236 = (v8800 + v8788)
  t237 = (v8736 + v3704)
  t238 = (v8812 + v8784)
  t239 = (v8804 - v8828)
  t240 = (v8820 + v8828)
  t241 = (v8832 * v8412)
  t242 = (v8840 + v8848)
  t243 = concat(extract<63:8>(v8848), 0xd0)
  t244 = zext<?>(v8871)
  t245 = zext<?>(v8881)
  t246 = concat(extract<63:8>(v8788), 0x0)
  t247 = concat(extract<63:8>(v8872), 0xd0)
  t248 = concat(extract<63:8>(v8848), 0x1)
  t249 = zext<?>(v8927)
  t250 = zext<?>(v8935)
  t251 = zext<?>(v8952)
  t252 = zext<?>(v8960)
  t253 = zext<?>(v8970)
  t254 = (v8978 * v8980)
  t255 = (v8982 * v8971)
  t256 = (v8986 + v8980)
  t257 = (v9009 * v9011)
  t258 = (v9013 - v9017)
  t259 = (v9029 * v9019)
  t260 = (v9011 - v9017)
  t261 = (v9035 - v9031)
  t262 = (v9017 + v9031)
  t263 = (v9019 - v9031)
  t264 = (v9055 + v9051)
  t265 = (v9063 - v9051)
  t266 = (v9079 * v8968)
  t267 = (v9087 + v9071)
  t268 = (v9108 - v9101)
  t269 = (v9118 + v9110)
  t270 = (v9120 * v8564)
  t271 = (v9134 + v9128)
  t272 = (v9172 - v9165)
  t273 = (v9174 + v9182)
  t274 = (v9184 * v9027)
  t275 = (v9182 - v9188)
  t276 = (v9232 - v9165)
  t277 = (v9217 + v9234)
  t278 = (v9234 + v9213)
  t279 = (v9224 + v9186)
  t280 = (v9250 - v9266)
  t281 = (v9258 - v9266)
  t282 = (v9290 * v8544)
  t283 = (v9188 + v9165)
  t284 = (v9302 + v9266)
  t285 = (v9326 + v9318)
  t286 = (v9328 + v9298)
  t287 = (v9408 + v5067)
  t288 = (v9416 * v9192)
  t289 = (v9914 - v9912)
  t290 = (v9916 + v9910)
  t291 = (v9934 + v9932)
  t292 = (v9936 + v9946)
  t293 = (v9970 - v9912)
  t294 = (v10000 + v9992)
  t295 = (v10022 - v10014)
  t296 = (v10024 + v6790)
  t297 = (v10032 - v10010)
  t298 = (v10050 + v10048)
  t299 = (v10062 + v10014)
  t300 = (v10070 + v10010)
  t301 = (v10086 + v10078)
  t302 = (v10052 * v10096)
  t303 = (v10088 + v10098)
  t304 = (v10250 * v10252)
  t305 = (v10258 + v10254)
  t306 = (v10254 - v10268)
  t307 = (v10280 + v10272)
  t308 = (v10302 + v10294)
  t309 = (v10294 - v10312)
  t310 = (v10324 + v10316)
  t311 = (v10346 + v10338)
  t312 = (v10252 * v10360)
  t313 = (v10338 - v10356)
  t314 = (v10366 + v10360)
  t315 = (v10374 * v10096)
  t316 = (v10362 + v10060)
  t317 = (v10386 + v10268)
  t318 = (v10402 + v10312)
  t319 = (v10418 + v10356)
  t320 = (v10426 + v10382)
  t321 = (v10442 + v10434)
  t322 = (v10444 + v6895)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v2818)
  t408 = extract<55:48>(v2818)
  t409 = extract<47:40>(v2818)
  t410 = extract<39:32>(v2818)
  t411 = extract<31:24>(v2818)
  t412 = extract<23:16>(v2818)
  t413 = extract<15:8>(v2818)
  t414 = extract<63:56>(v2831)
  t415 = extract<55:48>(v2831)
  t416 = extract<47:40>(v2831)
  t417 = extract<39:32>(v2831)
  t418 = extract<31:24>(v2831)
  t419 = extract<23:16>(v2831)
  t420 = extract<15:8>(v2831)
  t421 = extract<63:56>(v2936)
  t422 = extract<55:48>(v2936)
  t423 = extract<47:40>(v2936)
  t424 = extract<39:32>(v2936)
  t425 = extract<31:24>(v2936)
  t426 = extract<23:16>(v2936)
  t427 = extract<15:8>(v2936)
  t428 = extract<63:56>(v2969)
  t429 = extract<55:48>(v2969)
  t430 = extract<47:40>(v2969)
  t431 = extract<39:32>(v2969)
  t432 = extract<31:24>(v2969)
  t433 = extract<23:16>(v2969)
  t434 = extract<15:8>(v2969)
  t435 = extract<63:56>(v3008)
  t436 = extract<55:48>(v3008)
  t437 = extract<47:40>(v3008)
  t438 = extract<39:32>(v3008)
  t439 = extract<31:24>(v3008)
  t440 = extract<23:16>(v3008)
  t441 = extract<15:8>(v3008)
  t442 = extract<63:56>(v3021)
  t443 = extract<55:48>(v3021)
  t444 = extract<47:40>(v3021)
  t445 = extract<39:32>(v3021)
  t446 = extract<31:24>(v3021)
  t447 = extract<23:16>(v3021)
  t448 = extract<15:8>(v3021)
  t449 = extract<63:56>(v3034)
  t450 = extract<55:48>(v3034)
  t451 = extract<47:40>(v3034)
  t452 = extract<39:32>(v3034)
  t453 = extract<31:24>(v3034)
  t454 = extract<23:16>(v3034)
  t455 = extract<15:8>(v3034)
  t456 = extract<63:56>(v3047)
  t457 = extract<55:48>(v3047)
  t458 = extract<47:40>(v3047)
  t459 = extract<39:32>(v3047)
  t460 = extract<31:24>(v3047)
  t461 = extract<23:16>(v3047)
  t462 = extract<15:8>(v3047)
  t463 = extract<63:56>(v3815)
  t464 = extract<55:48>(v3815)
  t465 = extract<47:40>(v3815)
  t466 = extract<39:32>(v3815)
  t467 = extract<31:24>(v3815)
  t468 = extract<23:16>(v3815)
  t469 = extract<15:8>(v3815)
  t470 = extract<63:56>(v5067)
  t471 = extract<55:48>(v5067)
  t472 = extract<47:40>(v5067)
  t473 = extract<39:32>(v5067)
  t474 = extract<31:24>(v5067)
  t475 = extract<23:16>(v5067)
  t476 = extract<15:8>(v5067)
  t477 = (v5095 - v5102)
  t478 = extract<63:56>(v5183)
  t479 = extract<55:48>(v5183)
  t480 = extract<47:40>(v5183)
  t481 = extract<39:32>(v5183)
  t482 = extract<31:24>(v5183)
  t483 = extract<23:16>(v5183)
  t484 = extract<15:8>(v5183)
  t485 = (v5209 - v5216)
  t486 = extract<31:0>(v5253)
  t487 = extract<63:56>(v5300)
  t488 = extract<55:48>(v5300)
  t489 = extract<47:40>(v5300)
  t490 = extract<39:32>(v5300)
  t491 = extract<31:24>(v5300)
  t492 = extract<23:16>(v5300)
  t493 = extract<15:8>(v5300)
  t494 = (v5255 & extract<31:0>(v5139))
  t495 = extract<31:24>(v5315)
  t496 = extract<23:16>(v5315)
  t497 = extract<15:8>(v5315)
  t498 = extract<7:0>(v5315)
  t499 = (v5341 - v5348)
  t500 = extract<31:0>(v5385)
  t501 = ((v5370 == 1) ? 0x1 : 0x0)
  t502 = extract<63:56>(v5441)
  t503 = extract<55:48>(v5441)
  t504 = extract<47:40>(v5441)
  t505 = extract<39:32>(v5441)
  t506 = extract<31:24>(v5441)
  t507 = extract<23:16>(v5441)
  t508 = extract<15:8>(v5441)
  t509 = (v5315 & v5387)
  t510 = extract<63:56>(v5708)
  t511 = extract<55:48>(v5708)
  t512 = extract<47:40>(v5708)
  t513 = extract<39:32>(v5708)
  t514 = extract<31:24>(v5707)
  t515 = extract<23:16>(v5707)
  t516 = extract<15:8>(v5707)
  t517 = (extract<31:0>(v6729) & 0x1)
  t518 = extract<63:56>(v6790)
  t519 = extract<55:48>(v6790)
  t520 = extract<47:40>(v6790)
  t521 = extract<39:32>(v6790)
  t522 = extract<31:24>(v6790)
  t523 = extract<23:16>(v6790)
  t524 = extract<15:8>(v6790)
  t525 = extract<63:56>(v6739)
  t526 = extract<55:48>(v6739)
  t527 = extract<47:40>(v6739)
  t528 = extract<39:32>(v6739)
  t529 = extract<31:24>(v6731)
  t530 = extract<23:16>(v6731)
  t531 = extract<15:8>(v6731)
  t532 = extract<63:56>(v6895)
  t533 = extract<55:48>(v6895)
  t534 = extract<47:40>(v6895)
  t535 = extract<39:32>(v6895)
  t536 = extract<31:24>(v6895)
  t537 = extract<23:16>(v6895)
  t538 = extract<15:8>(v6895)
  t539 = extract<63:56>(v7423)
  t540 = extract<55:48>(v7423)
  t541 = extract<47:40>(v7423)
  t542 = extract<39:32>(v7423)
  t543 = extract<31:24>(v7423)
  t544 = extract<23:16>(v7423)
  t545 = extract<15:8>(v7423)
  t546 = extract<31:0>(v7442)
  t547 = (v7444 & 0x46182)
  t548 = (v7447 + v7447)
  t549 = extract<31:0>((v7442 + v7464))
  t550 = (v7466 & 0x1fffff)
  t551 = -(v7455)
  t552 = (v7479 + extract<31:0>(v7442))
  t553 = (v7488 + 0x146182)
  t554 = (v7497 & 0x1fffff)
  t555 = (extract<31:0>(v7525) & 0x14aca1)
  t556 = (v7471 - 0x146182)
  t557 = (v7506 - v7471)
  t558 = (extract<31:0>(v7516) + extract<31:0>(v7555))
  t559 = extract<31:0>((v7575 + v7583))
  t560 = (v7585 - v7532)
  t561 = (v7590 - extract<31:0>(v7572))
  t562 = (v7585 & 0x1fffff)
  t563 = (v7599 & 0x1fffff)
  t564 = (extract<31:0>(v7653) & 0x6e8ef)
  t565 = (v7574 & 0x1fffff)
  t566 = extract<31:0>(v7682)
  t567 = (v7684 & extract<31:0>(v7555))
  t568 = (v7626 - 0x1a5650)
  t569 = (v7687 | extract<31:0>(v7710))
  t570 = (v7634 - v7626)
  t571 = (v7532 + extract<31:0>(v7572))
  t572 = -(v7737)
  t573 = (v7746 & 0x1fffff)
  t574 = (v7712 + extract<31:0>(v7646))
  t575 = extract<31:0>(v7769)
  t576 = (v7780 & extract<31:0>(v7572))
  t577 = (v7783 | extract<31:0>(v7735))
  t578 = (0x37477 + v7771)
  t579 = (v7801 - v7660)
  t580 = (v7812 - v7791)
  t581 = (v7801 & 0x1fffff)
  t582 = (v7821 & 0x1fffff)
  t583 = (v7857 - 0x37477)
  t584 = (v7771 & 0x1fffff)
  t585 = (v7865 - v7857)
  t586 = (v7791 + v7660)
  t587 = (((((v7969 == 1) ? 0x1 : 0x0) & ((((~(v7729) & ~(v7733)) == 1) ? 0x1 : 0x0) | (((v7767 == 1) ? 0x1 : 0x0) & (((~(v7566) & ~(v7570)) == 1) ? 0x1 : 0x0)))) | (((~(v7940) & ~(v7944)) == 1) ? 0x1 : 0x0)) ^ (((((v7913 == 1) ? 0x1 : 0x0) & (((v7704 == 1) ? 0x1 : 0x0) | (((v7680 == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))) | ((v7886 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7875)))
  t588 = zext<?>(v7994)
  t589 = extract<63:56>(v8019)
  t590 = extract<55:48>(v8019)
  t591 = extract<47:40>(v8019)
  t592 = extract<39:32>(v8019)
  t593 = extract<31:24>(v8019)
  t594 = extract<23:16>(v8019)
  t595 = extract<15:8>(v8019)
  t596 = extract<63:56>(v8067)
  t597 = extract<55:48>(v8067)
  t598 = extract<47:40>(v8067)
  t599 = extract<39:32>(v8067)
  t600 = extract<31:24>(v8067)
  t601 = extract<23:16>(v8067)
  t602 = extract<15:8>(v8067)
  t603 = extract<63:56>(v8418)
  t604 = extract<55:48>(v8418)
  t605 = extract<47:40>(v8418)
  t606 = extract<39:32>(v8418)
  t607 = extract<31:24>(v8418)
  t608 = extract<23:16>(v8418)
  t609 = extract<15:8>(v8418)
  t610 = extract<63:56>(v8544)
  t611 = extract<55:48>(v8544)
  t612 = extract<47:40>(v8544)
  t613 = extract<39:32>(v8544)
  t614 = extract<31:24>(v8544)
  t615 = extract<23:16>(v8544)
  t616 = extract<15:8>(v8544)
  t617 = extract<63:56>(v8575)
  t618 = extract<55:48>(v8575)
  t619 = extract<47:40>(v8575)
  t620 = extract<39:32>(v8575)
  t621 = extract<31:24>(v8575)
  t622 = extract<23:16>(v8575)
  t623 = extract<15:8>(v8575)
  t624 = extract<63:56>(v8689)
  t625 = extract<55:48>(v8689)
  t626 = extract<47:40>(v8689)
  t627 = extract<39:32>(v8689)
  t628 = extract<31:24>(v8689)
  t629 = extract<23:16>(v8689)
  t630 = extract<15:8>(v8689)
  t631 = extract<31:0>(v8869)
  t632 = extract<31:0>(v8874)
  t633 = (0xd0 & v5315)
  t634 = (v8927 & extract<31:0>(v5385))
  t635 = (v8935 & 0x1)
  t636 = (v8952 & 0x1)
  t637 = (v8960 | v6731)
  t638 = extract<63:56>(v8990)
  t639 = extract<55:48>(v8990)
  t640 = extract<47:40>(v8990)
  t641 = extract<39:32>(v8990)
  t642 = extract<31:24>(v8990)
  t643 = extract<23:16>(v8990)
  t644 = extract<15:8>(v8990)
  t645 = extract<63:56>(v9142)
  t646 = extract<55:48>(v9142)
  t647 = extract<47:40>(v9142)
  t648 = extract<39:32>(v9142)
  t649 = extract<31:24>(v9142)
  t650 = extract<23:16>(v9142)
  t651 = extract<15:8>(v9142)
  t652 = extract<63:56>(v9336)
  t653 = extract<55:48>(v9336)
  t654 = extract<47:40>(v9336)
  t655 = extract<39:32>(v9336)
  t656 = extract<31:24>(v9336)
  t657 = extract<23:16>(v9336)
  t658 = extract<15:8>(v9336)
  t659 = extract<63:56>(v9443)
  t660 = extract<55:48>(v9443)
  t661 = extract<47:40>(v9443)
  t662 = extract<39:32>(v9443)
  t663 = extract<31:24>(v9443)
  t664 = extract<23:16>(v9443)
  t665 = extract<15:8>(v9443)
  t666 = extract<63:56>(v9722)
  t667 = extract<55:48>(v9722)
  t668 = extract<47:40>(v9722)
  t669 = extract<39:32>(v9722)
  t670 = extract<31:24>(v9722)
  t671 = extract<23:16>(v9722)
  t672 = extract<15:8>(v9722)
  t673 = extract<63:56>(v9735)
  t674 = extract<55:48>(v9735)
  t675 = extract<47:40>(v9735)
  t676 = extract<39:32>(v9735)
  t677 = extract<31:24>(v9735)
  t678 = extract<23:16>(v9735)
  t679 = extract<15:8>(v9735)
  t680 = extract<63:56>(v9748)
  t681 = extract<55:48>(v9748)
  t682 = extract<47:40>(v9748)
  t683 = extract<39:32>(v9748)
  t684 = extract<31:24>(v9748)
  t685 = extract<23:16>(v9748)
  t686 = extract<15:8>(v9748)
  t687 = extract<63:56>(v9761)
  t688 = extract<55:48>(v9761)
  t689 = extract<47:40>(v9761)
  t690 = extract<39:32>(v9761)
  t691 = extract<31:24>(v9761)
  t692 = extract<23:16>(v9761)
  t693 = extract<15:8>(v9761)
  t694 = extract<63:56>(v9774)
  t695 = extract<55:48>(v9774)
  t696 = extract<47:40>(v9774)
  t697 = extract<39:32>(v9774)
  t698 = extract<31:24>(v9774)
  t699 = extract<23:16>(v9774)
  t700 = extract<15:8>(v9774)
  t701 = extract<63:56>(v9787)
  t702 = extract<55:48>(v9787)
  t703 = extract<47:40>(v9787)
  t704 = extract<39:32>(v9787)
  t705 = extract<31:24>(v9787)
  t706 = extract<23:16>(v9787)
  t707 = extract<15:8>(v9787)
  t708 = extract<63:56>(v8852)
  t709 = extract<55:48>(v8852)
  t710 = extract<47:40>(v8852)
  t711 = extract<39:32>(v8852)
  t712 = extract<31:24>(v8852)
  t713 = extract<23:16>(v8852)
  t714 = extract<15:8>(v8852)
  t715 = extract<63:56>(v9811)
  t716 = extract<55:48>(v9811)
  t717 = extract<47:40>(v9811)
  t718 = extract<39:32>(v9811)
  t719 = extract<31:24>(v9811)
  t720 = extract<23:16>(v9811)
  t721 = extract<15:8>(v9811)
  t722 = extract<63:56>(v9091)
  t723 = extract<55:48>(v9091)
  t724 = extract<47:40>(v9091)
  t725 = extract<39:32>(v9091)
  t726 = extract<31:24>(v9091)
  t727 = extract<23:16>(v9091)
  t728 = extract<15:8>(v9091)
  t729 = extract<63:56>(v9835)
  t730 = extract<55:48>(v9835)
  t731 = extract<47:40>(v9835)
  t732 = extract<39:32>(v9835)
  t733 = extract<31:24>(v9835)
  t734 = extract<23:16>(v9835)
  t735 = extract<15:8>(v9835)
  t736 = extract<63:56>(v9850)
  t737 = extract<55:48>(v9850)
  t738 = extract<47:40>(v9850)
  t739 = extract<39:32>(v9850)
  t740 = extract<31:24>(v9850)
  t741 = extract<23:16>(v9850)
  t742 = extract<15:8>(v9850)
  t743 = extract<63:56>(v10102)
  t744 = extract<55:48>(v10102)
  t745 = extract<47:40>(v10102)
  t746 = extract<39:32>(v10102)
  t747 = extract<31:24>(v10102)
  t748 = extract<23:16>(v10102)
  t749 = extract<15:8>(v10102)
  t750 = extract<7:0>(v10520)
  t751 = (0x2 * extract<7:0>(v10520))
  t752 = (0x3 * extract<7:0>(v10520))
  t753 = (0x4 * extract<7:0>(v10520))
  t754 = (0x5 * extract<7:0>(v10520))
  t755 = (0x6 * extract<7:0>(v10520))
  t756 = (0x7 * extract<7:0>(v10520))
  t757 = (0x8 * extract<7:0>(v10520))
  t758 = (0x9 * extract<7:0>(v10520))
  t759 = (0xa * extract<7:0>(v10520))
  t760 = (0xb * extract<7:0>(v10520))
  t761 = (0xc * extract<7:0>(v10520))
  t762 = (0xd * extract<7:0>(v10520))
  t763 = (0xe * extract<7:0>(v10520))
  t764 = (0xf * extract<7:0>(v10520))
  t765 = (0x10 * extract<7:0>(v10520))
  t766 = (0x11 * extract<7:0>(v10520))
  t767 = (0x12 * extract<7:0>(v10520))
  t768 = (0x13 * extract<7:0>(v10520))
  t769 = (0x14 * extract<7:0>(v10520))
  t770 = (0x15 * extract<7:0>(v10520))
  t771 = (0x16 * extract<7:0>(v10520))
  t772 = (0x17 * extract<7:0>(v10520))
  t773 = (0x18 * extract<7:0>(v10520))
  t774 = (0x19 * extract<7:0>(v10520))
  t775 = (0x1a * extract<7:0>(v10520))
  t776 = (0x1b * extract<7:0>(v10520))
  t777 = (0x1c * extract<7:0>(v10520))
  t778 = (0x1d * extract<7:0>(v10520))
  t779 = (0x1e * extract<7:0>(v10520))
  t780 = (0x1f * extract<7:0>(v10520))
  t781 = (0x20 * extract<7:0>(v10520))
  t782 = (0x21 * extract<7:0>(v10520))
  t783 = (0x22 * extract<7:0>(v10520))
  t784 = (0x23 * extract<7:0>(v10520))
  t785 = (0x24 * extract<7:0>(v10520))
  t786 = (0x25 * extract<7:0>(v10520))
  t787 = (0x26 * extract<7:0>(v10520))
  t788 = (0x27 * extract<7:0>(v10520))
  t789 = (0x28 * extract<7:0>(v10520))
  t790 = (0x29 * extract<7:0>(v10520))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ac3145: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421e3d3d: mov rbp, rsp
    rbp = v2783;

    // 0x1421e3d47: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421e3d52: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421e3d5e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421e3d6a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1421e3d72: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1421e3dbb: mov rcx, rbx
    rcx = v2908;

    // 0x1421e3dce: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1421e3dd7: imul rdx, rsi
    rdx = v2928;

    // 0x1421e3de1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1421e3df0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1421e3dff: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1421e3e0b: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1421e3e1a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1421e3e26: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1421e3e35: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1421e3e44: mov r13, qword ptr [r12 + 0x198]
    r13 = v2729;

    // 0x1421e3e67: mov rax, rbx
    rax = v2908;

    // 0x1421e3e7a: imul rcx, rsi
    rcx = v3096;

    // 0x1421e3e91: mov rax, rbx
    rax = v2908;

    // 0x1421e3ea4: imul rcx, rsi
    rcx = v3145;

    // 0x1421e3ebf: mov rax, rbx
    rax = v2908;

    // 0x1421e3ed2: imul rcx, rsi
    rcx = v3205;

    // 0x1421e3ef1: mov rax, rbx
    rax = v2908;

    // 0x1421e3f04: imul rcx, rsi
    rcx = v3276;

    // 0x1421e3f6b: mov rdx, r13
    rdx = v3060;

    // 0x1421e3f75: mov rcx, rdx
    rcx = v3404;

    // 0x1421e3f7c: mov rsi, rdx
    rsi = v3404;

    // 0x1421e3f93: mov r9, r13
    r9 = v3060;

    // 0x1421e3f9d: mov rcx, r9
    rcx = v3451;

    // 0x1421e3fa4: mov rdx, r9
    rdx = v3451;

    // 0x1421e3fc6: mov rdi, r13
    rdi = v3060;

    // 0x1421e3fd4: mov rcx, rdi
    rcx = v3524;

    // 0x1421e3fdb: mov r9, rdi
    r9 = v3524;

    // 0x1421e3ff2: mov rdx, rcx
    rdx = v3555;

    // 0x1421e4017: mov rdi, rax
    rdi = v3606;

    // 0x1421e4032: mov r8, rbx
    r8 = v2908;

    // 0x1421e4038: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2844;

    // 0x1421e4053: imul r8, qword ptr [rbp - 0x10]
    r8 = v3679;

    // 0x1421e4080: mov rax, qword ptr [rbp - 0x88]
    rax = v2982;

    // 0x1421e408a: mov r15, rax
    r15 = v3734;

    // 0x1421e4096: mov rcx, rdi
    rcx = v3613;

    // 0x1421e40a9: mov rdi, r13
    rdi = v3060;

    // 0x1421e40b3: mov rcx, rdi
    rcx = v3784;

    // 0x1421e40ba: mov r9, rdi
    r9 = v3784;

    // 0x1421e40ce: mov r13, qword ptr [rbp - 0x68]
    r13 = v2936;

    // 0x1421e40fe: mov rdx, rcx
    rdx = v3870;

    // 0x1421e4108: mov rdi, r15
    rdi = v3742;

    // 0x1421e4126: add rax, r14
    rax = v3912;

    // 0x1421e4129: mov r10, qword ptr [rbp - 0x10]
    r10 = v2904;

    // 0x1421e412d: imul rax, r10
    rax = v3924;

    // 0x1421e413b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2846;

    // 0x1421e4177: imul rdx, rsi
    rdx = v4004;

    // 0x1421e41c6: mov r11, qword ptr [rbp - 0x88]
    r11 = v2982;

    // 0x1421e41d6: imul rcx, rdi
    rcx = v4095;

    // 0x1421e41fe: mov rax, r11
    rax = v4103;

    // 0x1421e4208: mov rdx, rcx
    rdx = v4181;

    // 0x1421e4210: mov r8, qword ptr [rbp - 0x48]
    r8 = v2995;

    // 0x1421e4214: mov r15, r8
    r15 = v4193;

    // 0x1421e4228: mov rax, r11
    rax = v4218;

    // 0x1421e4236: mov rsi, r9
    rsi = v4231;

    // 0x1421e424b: add rsi, rcx
    rsi = v4244;

    // 0x1421e424e: mov rcx, rsi
    rcx = v4259;

    // 0x1421e4251: add rsi, rax
    rsi = v4224;

    // 0x1421e4254: imul rdx, r10
    rdx = v4189;

    // 0x1421e42a2: mov rcx, rdi
    rcx = v4312;

    // 0x1421e4306: mov r15, qword ptr [rbp - 0x48]
    r15 = v2995;

    // 0x1421e430a: mov rcx, r15
    rcx = v4559;

    // 0x1421e4330: mov rdx, rdi
    rdx = v4312;

    // 0x1421e4339: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4294;

    // 0x1421e43c0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4277;

    // 0x1421e43ca: imul rax, qword ptr [rbp - 0x20]
    rax = v4871;

    // 0x1421e43e7: mov rax, qword ptr [rbp - 0xf8]
    rax = v3047;

    // 0x1421e43ee: mov rsi, rax
    rsi = v4912;

    // 0x1421e43f1: xor rsi, rdx
    rsi = t1;

    // 0x1421e43f4: imul rsi, rdx
    rsi = t2;

    // 0x1421e43f8: mov rcx, rsi
    rcx = v4923;

    // 0x1421e43fb: shr rcx, 0x3c
    rcx = t3;

    // 0x1421e43ff: mov r9, rsi
    r9 = v4923;

    // 0x1421e4402: shr r9, 0x20
    r9 = t4;

    // 0x1421e4406: shr r9, cl
    r9 = t5;

    // 0x1421e4413: mov r8, rax
    r8 = v4912;

    // 0x1421e4416: mov r10, rax
    r10 = v4912;

    // 0x1421e4419: xor r8, rdi
    r8 = t6;

    // 0x1421e441c: imul r8, rdi
    r8 = t7;

    // 0x1421e4420: mov rcx, r8
    rcx = v4965;

    // 0x1421e4423: shr rcx, 0x3c
    rcx = t8;

    // 0x1421e4427: mov rax, r8
    rax = v4965;

    // 0x1421e442a: shr rax, 0x20
    rax = t9;

    // 0x1421e442e: shr rax, cl
    rax = t10;

    // 0x1421e4431: xor r9, rsi
    r9 = t11;

    // 0x1421e4434: imul r9, rdx
    r9 = t12;

    // 0x1421e4438: xor rax, r8
    rax = t13;

    // 0x1421e443b: imul rax, rdi
    rax = t14;

    // 0x1421e4449: mov rsi, r10
    rsi = v4956;

    // 0x1421e444c: xor rsi, rdx
    rsi = t15;

    // 0x1421e444f: imul rsi, rdx
    rsi = t16;

    // 0x1421e4453: mov rcx, rsi
    rcx = v5027;

    // 0x1421e4456: shr rcx, 0x3c
    rcx = t17;

    // 0x1421e445a: mov rdi, rsi
    rdi = v5027;

    // 0x1421e445d: shr rdi, 0x20
    rdi = t18;

    // 0x1421e4461: shr rdi, cl
    rdi = t19;

    // 0x1421e4464: xor rdi, rsi
    rdi = t20;

    // 0x1421e4467: imul rdi, rdx
    rdi = t21;

    // 0x1421e446b: xor r9, rax
    r9 = t22;

    // 0x1421e447f: add rsi, r9
    rsi = t23;

    // 0x1421e4482: xor rdi, rax
    rdi = t24;

    // 0x1421e4497: setne r8b
    r8 = t25;

    // 0x1421e44a2: sete dl
    rdx = t26;

    // 0x1421e44af: mov r8, r10
    r8 = v4956;

    // 0x1421e44b2: xor r8, rdi
    r8 = t27;

    // 0x1421e44b5: imul r8, rdi
    r8 = t28;

    // 0x1421e44b9: mov rcx, r8
    rcx = v5152;

    // 0x1421e44bc: shr rcx, 0x3c
    rcx = t29;

    // 0x1421e44c0: mov r9, r8
    r9 = v5152;

    // 0x1421e44c3: shr r9, 0x20
    r9 = t30;

    // 0x1421e44c7: shr r9, cl
    r9 = t31;

    // 0x1421e44d4: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2969;

    // 0x1421e44db: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3165;

    // 0x1421e44e3: xor r9, r8
    r9 = t32;

    // 0x1421e44e6: imul r9, rdi
    r9 = t33;

    // 0x1421e44ea: xor r9, rax
    r9 = t34;

    // 0x1421e44ff: setne r8b
    r8 = t35;

    // 0x1421e450a: sete dil
    rdi = t36;

    // 0x1421e450e: mov ebx, edi
    rbx = t37;

    // 0x1421e451a: mov r8, r10
    r8 = v4956;

    // 0x1421e451d: xor r8, rdi
    r8 = t38;

    // 0x1421e4520: imul r8, rdi
    r8 = t39;

    // 0x1421e4524: mov rcx, r8
    rcx = v5269;

    // 0x1421e4527: shr rcx, 0x3c
    rcx = t40;

    // 0x1421e452b: mov r9, r8
    r9 = v5269;

    // 0x1421e452e: shr r9, 0x20
    r9 = t41;

    // 0x1421e4532: shr r9, cl
    r9 = t42;

    // 0x1421e453f: mov r10, qword ptr [rbp - 0x100]
    r10 = v3034;

    // 0x1421e4546: mov r14, qword ptr [rbp - 0x60]
    r14 = v3236;

    // 0x1421e454e: and ebx, edx
    rbx = t43;

    // 0x1421e4556: xor r9, r8
    r9 = t44;

    // 0x1421e4559: imul r9, rdi
    r9 = t45;

    // 0x1421e455d: xor r9, rax
    r9 = t46;

    // 0x1421e4571: setne dl
    rdx = t47;

    // 0x1421e4578: sete cl
    rcx = t48;

    // 0x1421e457b: mov r10d, ecx
    r10 = t49;

    // 0x1421e458e: mov r14, qword ptr [rbp - 0x28]
    r14 = v3060;

    // 0x1421e4592: mov rdi, r14
    rdi = v5399;

    // 0x1421e459c: mov rcx, rdi
    rcx = v5410;

    // 0x1421e45a3: mov rax, rdi
    rax = v5410;

    // 0x1421e45aa: shr rax, cl
    rax = v5425;

    // 0x1421e45b7: mov r8, qword ptr [rbp - 0x38]
    r8 = v3021;

    // 0x1421e45bb: mov r9, qword ptr [rbp - 0x30]
    r9 = v3307;

    // 0x1421e45d4: mov rdi, r14
    rdi = v5399;

    // 0x1421e45de: mov rcx, rdi
    rcx = v5478;

    // 0x1421e45e5: mov r8, rdi
    r8 = v5478;

    // 0x1421e4606: mov r12, rcx
    r12 = v5527;

    // 0x1421e461a: mov r8, r14
    r8 = v5399;

    // 0x1421e4624: mov rcx, r8
    rcx = v5558;

    // 0x1421e462b: mov rdx, r8
    rdx = v5558;

    // 0x1421e4649: mov r8, r14
    r8 = v5399;

    // 0x1421e4653: mov rcx, r8
    rcx = v5616;

    // 0x1421e465a: mov r9, r8
    r9 = v5616;

    // 0x1421e468f: mov rdi, rax
    rdi = v5685;

    // 0x1421e4699: mov eax, ebx
    rax = t43;

    // 0x1421e469b: and eax, r10d
    rax = t50;

    // 0x1421e46a2: imul rsi, rax
    rsi = t51;

    // 0x1421e46a6: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2846;

    // 0x1421e46ac: mov r10, qword ptr [rbp - 0x10]
    r10 = v2904;

    // 0x1421e46c1: sub rdx, rsi
    rdx = t52;

    // 0x1421e46c4: imul rdx, rax
    rdx = v5756;

    // 0x1421e46c8: mov rax, rcx
    rax = v5647;

    // 0x1421e46df: mov r8, rax
    r8 = v5788;

    // 0x1421e46ec: mov rdi, r14
    rdi = v5399;

    // 0x1421e46f6: mov rcx, rdi
    rcx = v5808;

    // 0x1421e46fd: mov r9, rdi
    r9 = v5808;

    // 0x1421e4720: add rdx, rsi
    rdx = t53;

    // 0x1421e4723: mov rcx, r9
    rcx = v5866;

    // 0x1421e4726: sub rcx, rdx
    rcx = t54;

    // 0x1421e4733: add r14, rcx
    r14 = t55;

    // 0x1421e473a: add r14, rdx
    r14 = v5884;

    // 0x1421e4747: mov rsi, r15
    rsi = v4559;

    // 0x1421e474a: xor rsi, rdi
    rsi = v5924;

    // 0x1421e4751: mov rcx, rsi
    rcx = v5935;

    // 0x1421e4758: mov rdx, rsi
    rdx = v5935;

    // 0x1421e476f: mov r9, r15
    r9 = v4559;

    // 0x1421e4772: mov r13, r15
    r13 = v4559;

    // 0x1421e4775: xor r9, r8
    r9 = v5971;

    // 0x1421e477c: mov rcx, r9
    rcx = v5984;

    // 0x1421e4783: mov rsi, r9
    rsi = v5984;

    // 0x1421e47a5: mov r8, r15
    r8 = v4559;

    // 0x1421e47a8: xor r8, rdi
    r8 = v6035;

    // 0x1421e47af: mov rcx, r8
    rcx = v6046;

    // 0x1421e47b6: mov r9, r8
    r9 = v6046;

    // 0x1421e47cd: mov r10, rcx
    r10 = v6077;

    // 0x1421e47f5: mov r15, rbx
    r15 = v5730;

    // 0x1421e4806: mov rax, qword ptr [rbp - 0x40]
    rax = v3971;

    // 0x1421e4816: sub r12, r14
    r12 = t56;

    // 0x1421e4820: imul r12, rcx
    r12 = v6163;

    // 0x1421e4824: mov rcx, r10
    rcx = v6084;

    // 0x1421e4839: mov r10, r13
    r10 = v5975;

    // 0x1421e483c: mov r8, r13
    r8 = v5975;

    // 0x1421e483f: xor r8, rdi
    r8 = v6206;

    // 0x1421e4846: mov rcx, r8
    rcx = v6219;

    // 0x1421e484d: mov r9, r8
    r9 = v6219;

    // 0x1421e4883: mov r13, rdi
    r13 = v6292;

    // 0x1421e4890: mov r8, r10
    r8 = v6208;

    // 0x1421e4893: xor r8, rdi
    r8 = v6301;

    // 0x1421e489a: mov rcx, r8
    rcx = v6312;

    // 0x1421e48a1: mov r9, r8
    r9 = v6312;

    // 0x1421e48bc: mov rcx, r9
    rcx = v6352;

    // 0x1421e48bf: sub rcx, r14
    rcx = t57;

    // 0x1421e48c2: sub rcx, r12
    rcx = t58;

    // 0x1421e48cf: add rsi, rcx
    rsi = t59;

    // 0x1421e48dc: mov rdx, r11
    rdx = v5183;

    // 0x1421e48df: mov r9, r11
    r9 = v5183;

    // 0x1421e48e2: xor r9, r8
    r9 = t60;

    // 0x1421e48e5: imul r9, r8
    r9 = t61;

    // 0x1421e48e9: mov rcx, r9
    rcx = v6411;

    // 0x1421e48ec: shr rcx, 0x3c
    rcx = t62;

    // 0x1421e48f0: mov rdi, r9
    rdi = v6411;

    // 0x1421e48f3: shr rdi, 0x20
    rdi = t63;

    // 0x1421e48f7: shr rdi, cl
    rdi = t64;

    // 0x1421e4904: xor r11, r10
    r11 = t65;

    // 0x1421e4907: imul r11, r10
    r11 = t66;

    // 0x1421e490b: mov rcx, r11
    rcx = v6449;

    // 0x1421e490e: shr rcx, 0x3c
    rcx = t67;

    // 0x1421e4912: mov rbx, r11
    rbx = v6449;

    // 0x1421e4915: shr rbx, 0x20
    rbx = t68;

    // 0x1421e4919: shr rbx, cl
    rbx = t69;

    // 0x1421e491c: xor rdi, r9
    rdi = t70;

    // 0x1421e491f: imul rdi, r8
    rdi = t71;

    // 0x1421e4923: xor rbx, r11
    rbx = t72;

    // 0x1421e4926: imul rbx, r10
    rbx = t73;

    // 0x1421e492a: xor rbx, rdi
    rbx = t74;

    // 0x1421e4937: xor r8, rbx
    r8 = t75;

    // 0x1421e4944: mov r10, rdx
    r10 = v6400;

    // 0x1421e4947: xor r10, r9
    r10 = t76;

    // 0x1421e494a: imul r10, r9
    r10 = t77;

    // 0x1421e494e: mov rcx, r10
    rcx = v6527;

    // 0x1421e4951: shr rcx, 0x3c
    rcx = t78;

    // 0x1421e4955: mov r11, r10
    r11 = v6527;

    // 0x1421e4958: shr r11, 0x20
    r11 = t79;

    // 0x1421e495c: shr r11, cl
    r11 = t80;

    // 0x1421e495f: xor r11, r10
    r11 = t81;

    // 0x1421e4962: imul r11, r9
    r11 = t82;

    // 0x1421e4966: xor r11, rdi
    r11 = t83;

    // 0x1421e4973: xor r10, r11
    r10 = t84;

    // 0x1421e4980: mov r11, rdx
    r11 = v6400;

    // 0x1421e4983: xor r11, r9
    r11 = t85;

    // 0x1421e4986: imul r11, r9
    r11 = t86;

    // 0x1421e498a: mov rcx, r11
    rcx = v6594;

    // 0x1421e498d: shr rcx, 0x3c
    rcx = t87;

    // 0x1421e4991: mov rbx, r11
    rbx = v6594;

    // 0x1421e4994: shr rbx, 0x20
    rbx = t88;

    // 0x1421e4998: shr rbx, cl
    rbx = t89;

    // 0x1421e499b: or r10, r8
    r10 = t90;

    // 0x1421e499e: xor rbx, r11
    rbx = t91;

    // 0x1421e49a1: imul rbx, r9
    rbx = t92;

    // 0x1421e49a5: xor rbx, rdi
    rbx = t93;

    // 0x1421e49b2: xor rcx, rbx
    rcx = t94;

    // 0x1421e49c0: mov rax, qword ptr [rbp - 0x20]
    rax = v4047;

    // 0x1421e49c9: lea r8, [r12 + rsi]
    r8 = v6184;

    // 0x1421e49cd: add r8, r14
    r8 = t95;

    // 0x1421e49da: sub r9, r8
    r9 = t96;

    // 0x1421e49e5: imul r9, r11
    r9 = v6695;

    // 0x1421e49e9: or rcx, r10
    rcx = t97;

    // 0x1421e49f1: sete cl
    rcx = t98;

    // 0x1421e49f4: and ecx, eax
    rcx = t99;

    // 0x1421e49f6: mov r15, rcx
    r15 = v6732;

    // 0x1421e4a03: xor rdx, r10
    rdx = t100;

    // 0x1421e4a06: imul rdx, r10
    rdx = t101;

    // 0x1421e4a0a: mov rcx, rdx
    rcx = v6750;

    // 0x1421e4a0d: shr rcx, 0x3c
    rcx = t102;

    // 0x1421e4a11: mov rbx, rdx
    rbx = v6750;

    // 0x1421e4a14: shr rbx, 0x20
    rbx = t103;

    // 0x1421e4a18: shr rbx, cl
    rbx = t104;

    // 0x1421e4a1b: xor rbx, rdx
    rbx = t105;

    // 0x1421e4a1e: imul rbx, r10
    rbx = t106;

    // 0x1421e4a22: xor rbx, rdi
    rbx = t107;

    // 0x1421e4a2c: mov rcx, rbx
    rcx = v6790;

    // 0x1421e4a2f: sub rcx, r14
    rcx = t108;

    // 0x1421e4a32: sub rcx, r12
    rcx = t109;

    // 0x1421e4a35: sub rcx, rsi
    rcx = v6818;

    // 0x1421e4a38: sub rcx, r9
    rcx = t110;

    // 0x1421e4a45: add rax, rcx
    rax = t111;

    // 0x1421e4a48: add r8, qword ptr [rbp - 0xe0]
    r8 = t112;

    // 0x1421e4a4f: add r8, r9
    r8 = t113;

    // 0x1421e4a5c: add rcx, r8
    rcx = t114;

    // 0x1421e4a5f: imul rax, r15
    rax = t115;

    // 0x1421e4a63: mov r12, r15
    r12 = v6739;

    // 0x1421e4a6a: add rcx, rax
    rcx = t116;

    // 0x1421e4a74: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3060;

    // 0x1421e4a8f: mov rdi, rdx
    rdi = v6914;

    // 0x1421e4aa9: mov rsi, r9
    rsi = v6999;

    // 0x1421e4ab0: or rcx, rsi
    rcx = v6956;

    // 0x1421e4ad4: mov r9, qword ptr [rbp - 0x90]
    r9 = v3337;

    // 0x1421e4adb: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3687;

    // 0x1421e4ae2: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3704;

    // 0x1421e4b09: mov r14, r11
    r14 = v7131;

    // 0x1421e4b1d: or rcx, r14
    rcx = v7150;

    // 0x1421e4b4c: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4133;

    // 0x1421e4b53: mov r8, qword ptr [rbp - 0x18]
    r8 = v4891;

    // 0x1421e4b66: btr rcx, 0x3f
    rcx = v7157;

    // 0x1421e4b6b: or rcx, rax
    rcx = v7268;

    // 0x1421e4b6e: mov rax, qword ptr [rbp - 0x78]
    rax = v2874;

    // 0x1421e4b87: or r13, qword ptr [rbp - 0x50]
    r13 = v6171;

    // 0x1421e4b92: or rdx, r13
    rdx = v7308;

    // 0x1421e4b9c: or rdx, qword ptr [rbp - 0x10]
    rdx = v7326;

    // 0x1421e4ba0: mov rax, qword ptr [rbp - 0x108]
    rax = v2818;

    // 0x1421e4ba7: sub rax, rcx
    rax = t117;

    // 0x1421e4baa: imul rdx, rax
    rdx = v7353;

    // 0x1421e4bae: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2936;

    // 0x1421e4bb2: sub rsi, rcx
    rsi = t118;

    // 0x1421e4bb5: add rcx, rdx
    rcx = t119;

    // 0x1421e4bb8: sub rsi, rdx
    rsi = t120;

    // 0x1421e4bbb: sub rax, rdx
    rax = t121;

    // 0x1421e4bbe: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7383;

    // 0x1421e4bc3: add rcx, rsi
    rcx = t122;

    // 0x1421e4bc6: sub rax, rsi
    rax = t123;

    // 0x1421e4bc9: imul rax, r12
    rax = t124;

    // 0x1421e4bcd: add rax, rcx
    rax = t125;

    // 0x1421e4bd7: mov rax, qword ptr [rbp - 0x38]
    rax = v3021;

    // 0x1421e4bdb: mov ecx, eax
    rcx = t126;

    // 0x1421e4bdd: and ecx, 0x46182
    rcx = t127;

    // 0x1421e4be3: add ecx, ecx
    rcx = t128;

    // 0x1421e4bea: lea edi, [rax + rdx]
    rdi = t129;

    // 0x1421e4bf2: and edi, esi
    rdi = t130;

    // 0x1421e4bf4: neg ecx
    rcx = t131;

    // 0x1421e4bf6: add ecx, eax
    rcx = t132;

    // 0x1421e4bf8: add ecx, 0x146182
    rcx = t133;

    // 0x1421e4bfe: and ecx, esi
    rcx = t134;

    // 0x1421e4c00: mov r10, rax
    r10 = v7442;

    // 0x1421e4c03: shr r10, 0x15
    r10 = t135;

    // 0x1421e4c07: mov r8, rax
    r8 = v7442;

    // 0x1421e4c0a: shr r8, 0x14
    r8 = t136;

    // 0x1421e4c0e: and r8d, 0x14aca1
    r8 = t137;

    // 0x1421e4c19: setb sil
    rsi = t138;

    // 0x1421e4c21: seta dl
    rdx = t139;

    // 0x1421e4c24: add r10d, esi
    r10 = t140;

    // 0x1421e4c2c: lea edi, [r10 + rbx]
    rdi = t141;

    // 0x1421e4c30: mov r15d, edi
    r15 = t141;

    // 0x1421e4c33: sub edi, r8d
    rdi = t142;

    // 0x1421e4c36: sub edi, edx
    rdi = t143;

    // 0x1421e4c38: mov r12d, edi
    r12 = t143;

    // 0x1421e4c3b: shl rdi, 0x15
    rdi = t144;

    // 0x1421e4c3f: or rcx, rdi
    rcx = t145;

    // 0x1421e4c47: and r15d, edi
    r15 = t146;

    // 0x1421e4c4a: and r12d, edi
    r12 = t147;

    // 0x1421e4c4d: mov rdi, rax
    rdi = v7442;

    // 0x1421e4c50: mov r14, rax
    r14 = v7442;

    // 0x1421e4c53: shr r14, 0x2a
    r14 = t148;

    // 0x1421e4c57: shr rdi, 0x29
    rdi = t149;

    // 0x1421e4c5b: and edi, 0x6e8ef
    rdi = t150;

    // 0x1421e4c6b: sete r9b
    r9 = t151;

    // 0x1421e4c6f: mov r11d, r9d
    r11 = t152;

    // 0x1421e4c72: and r11d, esi
    r11 = t153;

    // 0x1421e4c7b: setb r10b
    r10 = t154;

    // 0x1421e4c7f: or r11d, r10d
    r11 = t155;

    // 0x1421e4c87: seta bl
    rbx = t156;

    // 0x1421e4c8a: add r8d, edx
    r8 = t157;

    // 0x1421e4c8d: neg r8d
    r8 = t158;

    // 0x1421e4c9a: sete r12b
    r12 = t159;

    // 0x1421e4c9e: add r11d, r14d
    r11 = t160;

    // 0x1421e4ca1: mov r8d, r12d
    r8 = t161;

    // 0x1421e4ca4: and r8d, edx
    r8 = t162;

    // 0x1421e4ca7: or r8d, ebx
    r8 = t163;

    // 0x1421e4caf: add eax, r11d
    rax = t164;

    // 0x1421e4cb2: mov r14d, eax
    r14 = t164;

    // 0x1421e4cb5: sub eax, edi
    rax = t165;

    // 0x1421e4cb7: sub eax, r8d
    rax = t166;

    // 0x1421e4cba: mov r15d, eax
    r15 = t166;

    // 0x1421e4cbd: shl rax, 0x2a
    rax = t167;

    // 0x1421e4ccb: and rcx, r13
    rcx = t168;

    // 0x1421e4cce: or rcx, rax
    rcx = t169;

    // 0x1421e4cd6: and r14d, eax
    r14 = t170;

    // 0x1421e4cd9: and r15d, eax
    r15 = t171;

    // 0x1421e4cdc: mov rax, qword ptr [rbp - 0x38]
    rax = v3021;

    // 0x1421e4ce0: shr rax, 0x3f
    rax = t172;

    // 0x1421e4ced: setb r13b
    r13 = t173;

    // 0x1421e4cf1: and r9b, sil
    r9 = t174;

    // 0x1421e4cf4: or r10b, r9b
    r10 = t175;

    // 0x1421e4cfe: sete sil
    rsi = t176;

    // 0x1421e4d02: and sil, r10b
    rsi = t177;

    // 0x1421e4d05: or sil, r13b
    rsi = t178;

    // 0x1421e4d08: xor sil, al
    rsi = t179;

    // 0x1421e4d0e: seta al
    rax = t180;

    // 0x1421e4d11: and r12b, dl
    r12 = t181;

    // 0x1421e4d14: or bl, r12b
    rbx = t182;

    // 0x1421e4d17: add r8d, edi
    r8 = t183;

    // 0x1421e4d1a: sete dl
    rdx = t184;

    // 0x1421e4d1d: and dl, bl
    rdx = t185;

    // 0x1421e4d1f: or dl, al
    rdx = t186;

    // 0x1421e4d21: xor dl, sil
    rdx = t187;

    // 0x1421e4d24: movzx eax, dl
    rax = t188;

    // 0x1421e4d27: shl rax, 0x3f
    rax = t189;

    // 0x1421e4d2b: btr rcx, 0x3f
    rcx = t190;

    // 0x1421e4d30: or rcx, rax
    rcx = t191;

    // 0x1421e4d33: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6703;

    // 0x1421e4d37: mov rax, rdi
    rax = v8015;

    // 0x1421e4d3a: or rax, qword ptr [rbp - 0x20]
    rax = t192;

    // 0x1421e4d42: mov r13, qword ptr [rbp - 0x10]
    r13 = v5837;

    // 0x1421e4d46: or rax, r13
    rax = v8019;

    // 0x1421e4d49: or rax, qword ptr [rbp - 0x110]
    rax = t193;

    // 0x1421e4d50: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2831;

    // 0x1421e4d57: sub rdx, rcx
    rdx = t194;

    // 0x1421e4d5a: imul rdx, rax
    rdx = t195;

    // 0x1421e4d5e: add rdx, rcx
    rdx = t196;

    // 0x1421e4d68: mov r12, qword ptr [rbp - 0x58]
    r12 = v5372;

    // 0x1421e4d6c: or r12, qword ptr [rbp - 0x148]
    r12 = t197;

    // 0x1421e4d73: mov rax, qword ptr [rbp - 0x150]
    rax = v5126;

    // 0x1421e4d7a: or rax, qword ptr [rbp - 0x30]
    rax = t198;

    // 0x1421e4d7e: or r12, rax
    r12 = t199;

    // 0x1421e4d8f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2936;

    // 0x1421e4d93: imul rcx, r15
    rcx = t200;

    // 0x1421e4d97: imul r12, r15
    r12 = t201;

    // 0x1421e4da5: mov rax, r12
    rax = v8121;

    // 0x1421e4da8: imul rax, rdx
    rax = t202;

    // 0x1421e4dac: add rax, rcx
    rax = t203;

    // 0x1421e4db9: mov r14, qword ptr [rbp - 0x28]
    r14 = v3060;

    // 0x1421e4dbd: mov r11, r14
    r11 = v8143;

    // 0x1421e4dc7: mov rcx, r11
    rcx = v8154;

    // 0x1421e4dce: mov r10, r11
    r10 = v8154;

    // 0x1421e4de9: mov rcx, r14
    rcx = v8192;

    // 0x1421e4df0: mov r8, r14
    r8 = v8192;

    // 0x1421e4e0b: imul r12, rsi
    r12 = t204;

    // 0x1421e4e13: imul rcx, r15
    rcx = t205;

    // 0x1421e4e24: add rsi, rcx
    rsi = t206;

    // 0x1421e4e31: add r9, rsi
    r9 = t207;

    // 0x1421e4e34: add r9, r12
    r9 = t208;

    // 0x1421e4e3b: add rax, r9
    rax = v8133;

    // 0x1421e4e3e: sub r12, r9
    r12 = v8250;

    // 0x1421e4e4b: mov r11, qword ptr [rbp - 0x80]
    r11 = v2846;

    // 0x1421e4e52: add rsi, rcx
    rsi = t209;

    // 0x1421e4e5f: add rcx, rsi
    rcx = t210;

    // 0x1421e4e62: imul r15, rdx
    r15 = t211;

    // 0x1421e4e66: mov rdx, r12
    rdx = v8307;

    // 0x1421e4e69: add rcx, r12
    rcx = t212;

    // 0x1421e4e6c: mov r14, qword ptr [rbp - 0x90]
    r14 = v7308;

    // 0x1421e4e73: imul rcx, r14
    rcx = v8350;

    // 0x1421e4e77: add rax, rcx
    rax = t213;

    // 0x1421e4e7a: sub rdx, rcx
    rdx = t214;

    // 0x1421e4e7d: mov rcx, r15
    rcx = v8344;

    // 0x1421e4e80: add rcx, rdx
    rcx = t215;

    // 0x1421e4e83: mov r10, rdi
    r10 = v8015;

    // 0x1421e4e86: imul rcx, rdi
    rcx = v8382;

    // 0x1421e4e8a: add rax, rcx
    rax = t216;

    // 0x1421e4e8d: sub rdx, rcx
    rdx = t217;

    // 0x1421e4e90: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6739;

    // 0x1421e4e94: imul rdx, rdi
    rdx = t218;

    // 0x1421e4e98: add rdx, rax
    rdx = t219;

    // 0x1421e4eac: mov rax, qword ptr [rbp - 0xf0]
    rax = v2969;

    // 0x1421e4eb3: sub rax, rcx
    rax = t220;

    // 0x1421e4ec0: add rdx, rax
    rdx = t221;

    // 0x1421e4ec3: mov rax, qword ptr [rbp - 0x188]
    rax = v3848;

    // 0x1421e4ede: mov r9, qword ptr [rbp - 0x130]
    r9 = v5685;

    // 0x1421e4f07: mov r12, rax
    r12 = v8516;

    // 0x1421e4f0a: or r12, qword ptr [rbp - 0x78]
    r12 = v8533;

    // 0x1421e4f0e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8019;

    // 0x1421e4f12: or rsi, r14
    rsi = t222;

    // 0x1421e4f19: mov rcx, r14
    rcx = v8358;

    // 0x1421e4f1c: or r12, rsi
    r12 = t223;

    // 0x1421e4f1f: imul rdx, r12
    rdx = t224;

    // 0x1421e4f23: add r9, rdx
    r9 = t225;

    // 0x1421e4f44: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6171;

    // 0x1421e4f4b: mov r11, r10
    r11 = v8390;

    // 0x1421e4f4e: mov r14, qword ptr [rbp - 0x30]
    r14 = v5736;

    // 0x1421e4f55: or rsi, qword ptr [rbp - 0xa0]
    rsi = v8626;

    // 0x1421e4f5c: mov r15, r13
    r15 = v8037;

    // 0x1421e4f5f: or rsi, r13
    rsi = v8633;

    // 0x1421e4f62: mov r10, rdi
    r10 = v8412;

    // 0x1421e4f65: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5708;

    // 0x1421e4f69: or r10, rbx
    r10 = t226;

    // 0x1421e4f6c: or r10, rsi
    r10 = t227;

    // 0x1421e4f6f: imul r10, r9
    r10 = t228;

    // 0x1421e4f87: add r9, r10
    r9 = t229;

    // 0x1421e4f9b: mov r9, qword ptr [rbp - 0x48]
    r9 = v2995;

    // 0x1421e4f9f: mov r13, r9
    r13 = v8710;

    // 0x1421e4fa6: mov r10, qword ptr [rbp - 0x168]
    r10 = v4842;

    // 0x1421e4fad: add r13, r10
    r13 = v8718;

    // 0x1421e4fb0: add r10, r9
    r10 = v8718;

    // 0x1421e4fb3: imul r13, rbx
    r13 = t230;

    // 0x1421e4fba: or rcx, r15
    rcx = v8740;

    // 0x1421e4fbd: sub r10, r13
    r10 = t231;

    // 0x1421e4fc0: imul r10, rcx
    r10 = v8754;

    // 0x1421e4fc4: mov r9, qword ptr [rbp - 0x70]
    r9 = v3658;

    // 0x1421e4fc8: add r9, r13
    r9 = t232;

    // 0x1421e4fcb: add r9, r10
    r9 = t233;

    // 0x1421e4fce: mov r14, r10
    r14 = v8762;

    // 0x1421e4fdb: sub r10, r9
    r10 = t234;

    // 0x1421e4fde: mov rbx, qword ptr [rbp - 0x170]
    rbx = v4822;

    // 0x1421e4fe5: lea r9, [r10 + rbx]
    r9 = t235;

    // 0x1421e4fed: add rbx, r10
    rbx = t236;

    // 0x1421e4ff0: add r13, qword ptr [rbp - 0xc8]
    r13 = t237;

    // 0x1421e4ff7: add r13, r14
    r13 = t238;

    // 0x1421e4ffa: imul r9, r11
    r9 = v8798;

    // 0x1421e4ffe: sub rbx, r9
    rbx = t239;

    // 0x1421e5001: add r13, r9
    r13 = t240;

    // 0x1421e5004: imul rbx, rdi
    rbx = t241;

    // 0x1421e5008: add r13, rbx
    r13 = t242;

    // 0x1421e500b: mov r14, qword ptr [rbp - 0x118]
    r14 = v6268;

    // 0x1421e5019: mov bl, byte ptr [rbp - 0x98]
    rbx = t243;

    // 0x1421e501f: mov edx, ebx
    rdx = t244;

    // 0x1421e5021: or bl, byte ptr [rbp - 1]
    rbx = t243;

    // 0x1421e5024: mov r9d, ebx
    r9 = t245;

    // 0x1421e5027: mov r10b, byte ptr [rbp - 2]
    r10 = t246;

    // 0x1421e502b: or dl, r10b
    rdx = t247;

    // 0x1421e5035: setne bl
    rbx = t248;

    // 0x1421e504b: and r9d, dword ptr [rbp - 0xe4]
    r9 = t249;

    // 0x1421e5052: and r9d, dword ptr [rbp - 0xe8]
    r9 = t250;

    // 0x1421e5059: or bl, r10b
    rbx = t248;

    // 0x1421e505f: and r9d, edx
    r9 = t251;

    // 0x1421e5062: and r9d, eax
    r9 = t252;

    // 0x1421e5065: mov rcx, rdi
    rcx = v8412;

    // 0x1421e5068: or r9d, ecx
    r9 = t253;

    // 0x1421e5075: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3008;

    // 0x1421e507c: imul rdx, rax
    rdx = t254;

    // 0x1421e5080: imul rdx, r9
    rdx = t255;

    // 0x1421e5084: add rdx, rax
    rdx = t256;

    // 0x1421e5095: mov r9, qword ptr [rbp - 0x38]
    r9 = v3021;

    // 0x1421e5099: imul r11, r9
    r11 = t257;

    // 0x1421e509d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2818;

    // 0x1421e50a4: sub r11, rdx
    r11 = t258;

    // 0x1421e50a7: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5708;

    // 0x1421e50ab: mov rax, rdi
    rax = v9027;

    // 0x1421e50ae: imul rax, r11
    rax = t259;

    // 0x1421e50b2: sub r9, rdx
    r9 = t260;

    // 0x1421e50b5: sub r9, rax
    r9 = t261;

    // 0x1421e50b8: imul r9, rsi
    r9 = v9043;

    // 0x1421e50bc: add rdx, rax
    rdx = t262;

    // 0x1421e50bf: sub r11, rax
    r11 = t263;

    // 0x1421e50c2: add rdx, r9
    rdx = t264;

    // 0x1421e50c5: sub r11, r9
    r11 = t265;

    // 0x1421e50c8: imul r11, rcx
    r11 = t266;

    // 0x1421e50cc: add r11, rdx
    r11 = t267;

    // 0x1421e50dc: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3034;

    // 0x1421e50e3: sub rsi, rax
    rsi = t268;

    // 0x1421e50f0: add rdx, rsi
    rdx = t269;

    // 0x1421e50f3: imul rdx, r12
    rdx = t270;

    // 0x1421e5104: add rcx, rdx
    rcx = t271;

    // 0x1421e5115: mov r10, qword ptr [rbp - 0x80]
    r10 = v2846;

    // 0x1421e511c: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3047;

    // 0x1421e5123: sub rcx, rsi
    rcx = t272;

    // 0x1421e5130: lea rdx, [rcx + rax]
    rdx = t273;

    // 0x1421e5134: mov r9, rcx
    r9 = v9174;

    // 0x1421e5137: imul rdx, rdi
    rdx = t274;

    // 0x1421e513b: mov rbx, rdi
    rbx = v9027;

    // 0x1421e5141: mov r14, r10
    r14 = v9163;

    // 0x1421e514a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3060;

    // 0x1421e514e: mov r10, rdi
    r10 = v9213;

    // 0x1421e5154: sub rax, rdx
    rax = t275;

    // 0x1421e5157: mov rcx, rax
    rcx = v9224;

    // 0x1421e515a: sub rcx, rsi
    rcx = t276;

    // 0x1421e515d: add r10, rcx
    r10 = t277;

    // 0x1421e5160: add rcx, rdi
    rcx = t278;

    // 0x1421e5163: add rax, r9
    rax = t279;

    // 0x1421e5166: imul r10, qword ptr [rbp - 0x30]
    r10 = v9242;

    // 0x1421e516b: sub rcx, r10
    rcx = t280;

    // 0x1421e5173: sub rax, r10
    rax = t281;

    // 0x1421e5176: sub rax, rcx
    rax = v9282;

    // 0x1421e5179: imul rax, qword ptr [rbp - 0x18]
    rax = t282;

    // 0x1421e517e: add rdx, rsi
    rdx = t283;

    // 0x1421e5181: add rdx, r10
    rdx = t284;

    // 0x1421e5184: add rdx, rcx
    rdx = v9310;

    // 0x1421e5191: add rcx, rdx
    rcx = t285;

    // 0x1421e5194: add rcx, rax
    rcx = t286;

    // 0x1421e51a8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3734;

    // 0x1421e51b9: mov rax, qword ptr [rbp - 0xe0]
    rax = v2805;

    // 0x1421e51d4: add rcx, qword ptr [rbp - 0x180]
    rcx = t287;

    // 0x1421e51f5: imul rcx, rbx
    rcx = t288;

    // 0x1421e51fd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2982;

    // 0x1421e5214: mov rdi, rcx
    rdi = v9458;

    // 0x1421e5217: mov rsi, rcx
    rsi = v9458;

    // 0x1421e5228: mov rcx, r9
    rcx = v9435;

    // 0x1421e524a: mov rax, rsi
    rax = v9482;

    // 0x1421e5257: mov rsi, r9
    rsi = v9435;

    // 0x1421e5293: mov rax, qword ptr [rbp - 0x88]
    rax = v2982;

    // 0x1421e52a8: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v2673;

    // 0x1421e52af: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6895;

    // 0x1421e52b9: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7423;

    // 0x1421e52c4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8067;

    // 0x1421e52cf: mov r9, qword ptr [rbp - 0x58]
    r9 = v8418;

    // 0x1421e52d7: mov r9, qword ptr [rbp - 0x68]
    r9 = v8575;

    // 0x1421e52e2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8689;

    // 0x1421e52f7: mov r9, qword ptr [rbp - 0x78]
    r9 = v8990;

    // 0x1421e5309: mov r9, qword ptr [rbp - 0x38]
    r9 = v9142;

    // 0x1421e5317: mov r9, qword ptr [rbp - 0x48]
    r9 = v9336;

    // 0x1421e5322: mov r11, rsi
    r11 = v9720;

    // 0x1421e5340: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9443;

    // 0x1421e5344: mov rax, qword ptr [rbp - 0xd8]
    rax = v9366;

    // 0x1421e534b: sub rax, rsi
    rax = t289;

    // 0x1421e534e: add rax, r8
    rax = t290;

    // 0x1421e5351: mov rdx, rax
    rdx = v9924;

    // 0x1421e535e: add rax, rdx
    rax = t291;

    // 0x1421e5368: add rax, rcx
    rax = t292;

    // 0x1421e537c: sub rcx, rsi
    rcx = t293;

    // 0x1421e537f: mov r9, qword ptr [rbp - 0x10]
    r9 = v5837;

    // 0x1421e5387: sub rcx, rax
    rcx = v9978;

    // 0x1421e5394: add rdx, rcx
    rdx = t294;

    // 0x1421e5397: imul rdx, qword ptr [rbp - 0x90]
    rdx = v10002;

    // 0x1421e539f: add rax, rsi
    rax = v9912;

    // 0x1421e53a2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9387;

    // 0x1421e53a6: sub rcx, rax
    rcx = t295;

    // 0x1421e53a9: add rcx, qword ptr [rbp - 0x158]
    rcx = t296;

    // 0x1421e53b0: sub rcx, rdx
    rcx = t297;

    // 0x1421e53b3: mov rsi, rcx
    rsi = v10040;

    // 0x1421e53c0: add rcx, rsi
    rcx = t298;

    // 0x1421e53c3: mov r14, qword ptr [rbp - 0x88]
    r14 = v2982;

    // 0x1421e53cd: add r15, rax
    r15 = t299;

    // 0x1421e53d0: add r15, rdx
    r15 = t300;

    // 0x1421e53dd: add rax, r15
    rax = t301;

    // 0x1421e53e0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6739;

    // 0x1421e53e4: imul rcx, rbx
    rcx = t302;

    // 0x1421e53e8: add rax, rcx
    rax = t303;

    // 0x1421e540e: sub rcx, rax
    rcx = v10135;

    // 0x1421e5411: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6171;

    // 0x1421e5415: imul rcx, rdi
    rcx = v10137;

    // 0x1421e5419: mov rdx, qword ptr [rbp - 0x160]
    rdx = v6352;

    // 0x1421e5423: sub rdx, rax
    rdx = v10153;

    // 0x1421e5429: mov rsi, rdx
    rsi = v10169;

    // 0x1421e5439: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2805;

    // 0x1421e5443: add rsi, rax
    rsi = v10191;

    // 0x1421e5456: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6299;

    // 0x1421e5461: add rax, rdx
    rax = v10217;

    // 0x1421e5475: mov r10, qword ptr [rbp - 0x60]
    r10 = v5708;

    // 0x1421e5479: imul rax, r10
    rax = t304;

    // 0x1421e5487: add rcx, rax
    rcx = t305;

    // 0x1421e548a: imul rcx, qword ptr [rbp - 0x30]
    rcx = v10260;

    // 0x1421e548f: sub rax, rcx
    rax = t306;

    // 0x1421e549c: add rdx, rax
    rdx = t307;

    // 0x1421e54a3: sub rax, rdx
    rax = v10272;

    // 0x1421e54b0: add rsi, rax
    rsi = t308;

    // 0x1421e54b3: imul rsi, rdi
    rsi = v10304;

    // 0x1421e54b7: sub rax, rsi
    rax = t309;

    // 0x1421e54c4: add rdi, rax
    rdi = t310;

    // 0x1421e54cb: sub rax, rdi
    rax = v10316;

    // 0x1421e54d8: add r8, rax
    r8 = t311;

    // 0x1421e54db: imul r8, qword ptr [rbp - 0x40]
    r8 = v10348;

    // 0x1421e54ea: imul r10, r9
    r10 = t312;

    // 0x1421e54ee: sub rax, r8
    rax = t313;

    // 0x1421e54f1: add rax, r9
    rax = t314;

    // 0x1421e54f4: imul rax, rbx
    rax = t315;

    // 0x1421e54f8: add r10, r14
    r10 = t316;

    // 0x1421e54fb: add r10, rcx
    r10 = t317;

    // 0x1421e54fe: add r10, rdx
    r10 = v10394;

    // 0x1421e5501: add r10, rsi
    r10 = t318;

    // 0x1421e5504: add r10, rdi
    r10 = v10410;

    // 0x1421e5507: add r10, r8
    r10 = t319;

    // 0x1421e550a: add r10, rax
    r10 = t320;

    // 0x1421e5517: add rax, r10
    rax = t321;

    // 0x1421e551a: add rax, qword ptr [rbp - 0xa8]
    rax = t322;

    // 0x1421e5521: mov r12, r11
    r12 = v9863;

    // 0x1421e552b: pop rbp
    rbp = v2057;

    // 0x140429145: mov rsp, r12
    rsp = v10460;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9748;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9761;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9774;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8852;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9811;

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
    rbx = v9091;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9835;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9850;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140429155: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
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
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x14049557b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ac3156: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ac3164: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142ac3179: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1421e3d3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421e3d4b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x74;
    *(uint8_t*)0x7fff001fed56 = 0x1a;
    *(uint8_t*)0x7fff001fed55 = 0x6a;
    *(uint8_t*)0x7fff001fed54 = 0x16;
    *(uint8_t*)0x7fff001fed53 = 0x44;
    *(uint8_t*)0x7fff001fed52 = 0xc6;
    *(uint8_t*)0x7fff001fed51 = 0x8;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1421e3d57: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t407;
    *(uint8_t*)0x7fff001fed2e = t408;
    *(uint8_t*)0x7fff001fed2d = t409;
    *(uint8_t*)0x7fff001fed2c = t410;
    *(uint8_t*)0x7fff001fed2b = t411;
    *(uint8_t*)0x7fff001fed2a = t412;
    *(uint8_t*)0x7fff001fed29 = t413;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x1421e3d63: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t414;
    *(uint8_t*)0x7fff001fed66 = t415;
    *(uint8_t*)0x7fff001fed65 = t416;
    *(uint8_t*)0x7fff001fed64 = t417;
    *(uint8_t*)0x7fff001fed63 = t418;
    *(uint8_t*)0x7fff001fed62 = t419;
    *(uint8_t*)0x7fff001fed61 = t420;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x1421e3d93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x43c3a73db1b5845d;

    // 0x1421e3d9a: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2874;

    // 0x1421e3daa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x43c3a73db1b5845e;

    // 0x1421e3dd3: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t421;
    *(uint8_t*)0x7fff001fedce = t422;
    *(uint8_t*)0x7fff001fedcd = t423;
    *(uint8_t*)0x7fff001fedcc = t424;
    *(uint8_t*)0x7fff001fedcb = t425;
    *(uint8_t*)0x7fff001fedca = t426;
    *(uint8_t*)0x7fff001fedc9 = t427;
    *(uint64_t*)0x7fff001fedc8 = v2936;

    // 0x1421e3de9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t428;
    *(uint8_t*)0x7fff001fed46 = t429;
    *(uint8_t*)0x7fff001fed45 = t430;
    *(uint8_t*)0x7fff001fed44 = t431;
    *(uint8_t*)0x7fff001fed43 = t432;
    *(uint8_t*)0x7fff001fed42 = t433;
    *(uint8_t*)0x7fff001fed41 = t434;
    *(uint64_t*)0x7fff001fed40 = v2969;

    // 0x1421e3df8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2982;

    // 0x1421e3e07: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2995;

    // 0x1421e3e13: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t435;
    *(uint8_t*)0x7fff001fec8e = t436;
    *(uint8_t*)0x7fff001fec8d = t437;
    *(uint8_t*)0x7fff001fec8c = t438;
    *(uint8_t*)0x7fff001fec8b = t439;
    *(uint8_t*)0x7fff001fec8a = t440;
    *(uint8_t*)0x7fff001fec89 = t441;
    *(uint64_t*)0x7fff001fec88 = v3008;

    // 0x1421e3e22: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t442;
    *(uint8_t*)0x7fff001fedfe = t443;
    *(uint8_t*)0x7fff001fedfd = t444;
    *(uint8_t*)0x7fff001fedfc = t445;
    *(uint8_t*)0x7fff001fedfb = t446;
    *(uint8_t*)0x7fff001fedfa = t447;
    *(uint8_t*)0x7fff001fedf9 = t448;
    *(uint64_t*)0x7fff001fedf8 = v3021;

    // 0x1421e3e2e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t449;
    *(uint8_t*)0x7fff001fed36 = t450;
    *(uint8_t*)0x7fff001fed35 = t451;
    *(uint8_t*)0x7fff001fed34 = t452;
    *(uint8_t*)0x7fff001fed33 = t453;
    *(uint8_t*)0x7fff001fed32 = t454;
    *(uint8_t*)0x7fff001fed31 = t455;
    *(uint64_t*)0x7fff001fed30 = v3034;

    // 0x1421e3e3d: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t456;
    *(uint8_t*)0x7fff001fed3e = t457;
    *(uint8_t*)0x7fff001fed3d = t458;
    *(uint8_t*)0x7fff001fed3c = t459;
    *(uint8_t*)0x7fff001fed3b = t460;
    *(uint8_t*)0x7fff001fed3a = t461;
    *(uint8_t*)0x7fff001fed39 = t462;
    *(uint64_t*)0x7fff001fed38 = v3047;

    // 0x1421e3e56: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec87 = t435;
    *(uint8_t*)0x7fff001fec86 = t436;
    *(uint8_t*)0x7fff001fec85 = t437;
    *(uint8_t*)0x7fff001fec84 = t438;
    *(uint8_t*)0x7fff001fec83 = t439;
    *(uint8_t*)0x7fff001fec82 = t440;
    *(uint8_t*)0x7fff001fec81 = t441;
    *(uint64_t*)0x7fff001fec80 = v3008;

    // 0x1421e3eae: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3165;

    // 0x1421e3ed6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2904;

    // 0x1421e3ee0: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3236;

    // 0x1421e3f0b: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x1421e3f15: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3307;

    // 0x1421e3f33: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3337;

    // 0x1421e3fc9: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x1421e3ff5: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x51;
    *(uint8_t*)0x7fff001feca6 = 0x95;
    *(uint8_t*)0x7fff001feca5 = 0xd6;
    *(uint8_t*)0x7fff001feca4 = 0x13;
    *(uint8_t*)0x7fff001feca3 = 0xa7;
    *(uint8_t*)0x7fff001feca2 = 0x96;
    *(uint8_t*)0x7fff001feca1 = 0xd3;
    *(uint64_t*)0x7fff001feca0 = v3555;

    // 0x1421e4006: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3480;

    // 0x1421e401a: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xa8;
    *(uint8_t*)0x7fff001fec9e = 0x5c;
    *(uint8_t*)0x7fff001fec9d = 0x44;
    *(uint8_t*)0x7fff001fec9c = 0x55;
    *(uint8_t*)0x7fff001fec9b = 0xea;
    *(uint8_t*)0x7fff001fec9a = 0xf3;
    *(uint8_t*)0x7fff001fec99 = 0xd4;
    *(uint64_t*)0x7fff001fec98 = v3606;

    // 0x1421e402b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xf0;
    *(uint8_t*)0x7fff001fedb6 = 0x84;
    *(uint8_t*)0x7fff001fedb5 = 0xab;
    *(uint8_t*)0x7fff001fedb4 = 0xdb;
    *(uint8_t*)0x7fff001fedb3 = 0x4f;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0x6f;
    *(uint64_t*)0x7fff001fedb0 = v2846;

    // 0x1421e4042: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3658;

    // 0x1421e4058: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v3687;

    // 0x1421e406c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xcc;
    *(uint8_t*)0x7fff001fed6e = 0x14;
    *(uint8_t*)0x7fff001fed6d = 0x16;
    *(uint8_t*)0x7fff001fed6c = 0xb5;
    *(uint8_t*)0x7fff001fed6b = 0xdc;
    *(uint8_t*)0x7fff001fed6a = 0xd5;
    *(uint8_t*)0x7fff001fed69 = 0xf9;
    *(uint64_t*)0x7fff001fed68 = v3704;

    // 0x1421e408d: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3734;

    // 0x1421e40d2: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001fec87 = t463;
    *(uint8_t*)0x7fff001fec86 = t464;
    *(uint8_t*)0x7fff001fec85 = t465;
    *(uint8_t*)0x7fff001fec84 = t466;
    *(uint8_t*)0x7fff001fec83 = t467;
    *(uint8_t*)0x7fff001fec82 = t468;
    *(uint8_t*)0x7fff001fec81 = t469;
    *(uint64_t*)0x7fff001fec80 = v3815;

    // 0x1421e40ed: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x56;
    *(uint8_t*)0x7fff001fecae = 0xef;
    *(uint8_t*)0x7fff001fecad = 0xb9;
    *(uint8_t*)0x7fff001fecac = 0xef;
    *(uint8_t*)0x7fff001fecab = 0x10;
    *(uint8_t*)0x7fff001fecaa = 0x9e;
    *(uint8_t*)0x7fff001feca9 = 0xe0;
    *(uint64_t*)0x7fff001feca8 = v3848;

    // 0x1421e4101: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3870;

    // 0x1421e413f: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x3158c6108c2ac36f;

    // 0x1421e4142: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1421e4152: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x3158c6108c2ac370;

    // 0x1421e4159: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3971;

    // 0x1421e4185: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x17b185d491a134c9;

    // 0x1421e4188: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1421e4198: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x17b185d491a134ca;

    // 0x1421e419f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4047;

    // 0x1421e41dd: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v4133;

    // 0x1421e4244: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4244;

    // 0x1421e4258: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4277;

    // 0x1421e4269: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4294;

    // 0x1421e4282: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1421e42b5: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e42be: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e42e5: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e42f7: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e4340: cmp qword ptr [rbp - 0xa0], rcx
    *(bytes<0>*)<sym> = v4244;

    // 0x1421e434a: cmp rdi, rcx
    *(bytes<0>*)<sym> = v4312;

    // 0x1421e436b: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e4379: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e43a4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x8;
    *(uint8_t*)0x7fff001fecc6 = 0x51;
    *(uint8_t*)0x7fff001fecc5 = 0x5b;
    *(uint8_t*)0x7fff001fecc4 = 0xed;
    *(uint8_t*)0x7fff001fecc3 = 0x47;
    *(uint8_t*)0x7fff001fecc2 = 0x45;
    *(uint8_t*)0x7fff001fecc1 = 0x87;
    *(uint64_t*)0x7fff001fecc0 = v4822;

    // 0x1421e43b9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x33;
    *(uint8_t*)0x7fff001fecce = 0xeb;
    *(uint8_t*)0x7fff001feccd = 0xe9;
    *(uint8_t*)0x7fff001feccc = 0x4a;
    *(uint8_t*)0x7fff001feccb = 0x23;
    *(uint8_t*)0x7fff001fecca = 0x2a;
    *(uint8_t*)0x7fff001fecc9 = 0x6;
    *(uint64_t*)0x7fff001fecc8 = v4842;

    // 0x1421e43d9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4891;

    // 0x1421e446e: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t470;
    *(uint8_t*)0x7fff001fecb6 = t471;
    *(uint8_t*)0x7fff001fecb5 = t472;
    *(uint8_t*)0x7fff001fecb4 = t473;
    *(uint8_t*)0x7fff001fecb3 = t474;
    *(uint8_t*)0x7fff001fecb2 = t475;
    *(uint8_t*)0x7fff001fecb1 = t476;
    *(uint64_t*)0x7fff001fecb0 = v5067;

    // 0x1421e4494: cmp rdi, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1421e449b: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5126;

    // 0x1421e44df: mov qword ptr [rcx + rbx], r11
    *(uint8_t*)0x7fff001fec87 = t478;
    *(uint8_t*)0x7fff001fec86 = t479;
    *(uint8_t*)0x7fff001fec85 = t480;
    *(uint8_t*)0x7fff001fec84 = t481;
    *(uint8_t*)0x7fff001fec83 = t482;
    *(uint8_t*)0x7fff001fec82 = t483;
    *(uint8_t*)0x7fff001fec81 = t484;
    *(uint64_t*)0x7fff001fec80 = v5183;

    // 0x1421e44fc: cmp r9, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x1421e4503: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5240;

    // 0x1421e450e: mov ebx, edi
    *(bytes<0>*)<sym> = t486;

    // 0x1421e454a: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fec87 = t487;
    *(uint8_t*)0x7fff001fec86 = t488;
    *(uint8_t*)0x7fff001fec85 = t489;
    *(uint8_t*)0x7fff001fec84 = t490;
    *(uint8_t*)0x7fff001fec83 = t491;
    *(uint8_t*)0x7fff001fec82 = t492;
    *(uint8_t*)0x7fff001fec81 = t493;
    *(uint64_t*)0x7fff001fec80 = v5300;

    // 0x1421e454e: and ebx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x1421e4550: mov dword ptr [rbp - 0xe4], ebx
    *(uint8_t*)0x7fff001fed4f = t495;
    *(uint8_t*)0x7fff001fed4e = t496;
    *(uint8_t*)0x7fff001fed4d = t497;
    *(uint8_t*)0x7fff001fed4c = t498;
    *(uint32_t*)0x7fff001fed4c = v5315;

    // 0x1421e456e: cmp r9, rax
    *(bytes<0>*)<sym> = t499;

    // 0x1421e4574: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5372;

    // 0x1421e457b: mov r10d, ecx
    *(bytes<0>*)<sym> = t500;

    // 0x1421e457e: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t501;
    *(uint32_t*)0x7fff001fed48 = t500;

    // 0x1421e45bf: mov qword ptr [rcx + r9], r8
    *(uint8_t*)0x7fff001fec87 = t502;
    *(uint8_t*)0x7fff001fec86 = t503;
    *(uint8_t*)0x7fff001fec85 = t504;
    *(uint8_t*)0x7fff001fec84 = t505;
    *(uint8_t*)0x7fff001fec83 = t506;
    *(uint8_t*)0x7fff001fec82 = t507;
    *(uint8_t*)0x7fff001fec81 = t508;
    *(uint64_t*)0x7fff001fec80 = v5441;

    // 0x1421e4609: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x23;
    *(uint8_t*)0x7fff001fecfe = 0x64;
    *(uint8_t*)0x7fff001fecfd = 0x22;
    *(uint8_t*)0x7fff001fecfc = 0x84;
    *(uint8_t*)0x7fff001fecfb = 0x97;
    *(uint8_t*)0x7fff001fecfa = 0x48;
    *(uint8_t*)0x7fff001fecf9 = 0x79;
    *(uint64_t*)0x7fff001fecf8 = v5527;

    // 0x1421e4671: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xb7;
    *(uint8_t*)0x7fff001fecf6 = 0x90;
    *(uint8_t*)0x7fff001fecf5 = 0xb0;
    *(uint8_t*)0x7fff001fecf4 = 0x15;
    *(uint8_t*)0x7fff001fecf3 = 0x66;
    *(uint8_t*)0x7fff001fecf2 = 0x8a;
    *(uint8_t*)0x7fff001fecf1 = 0xc5;
    *(uint64_t*)0x7fff001fecf0 = v5647;

    // 0x1421e4692: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x6;
    *(uint8_t*)0x7fff001fed06 = 0x55;
    *(uint8_t*)0x7fff001fed05 = 0xf7;
    *(uint8_t*)0x7fff001fed04 = 0x1b;
    *(uint8_t*)0x7fff001fed03 = 0x41;
    *(uint8_t*)0x7fff001fed02 = 0x34;
    *(uint8_t*)0x7fff001fed01 = 0xad;
    *(uint64_t*)0x7fff001fed00 = v5685;

    // 0x1421e469b: and eax, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x1421e469e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t510;
    *(uint8_t*)0x7fff001fedd6 = t511;
    *(uint8_t*)0x7fff001fedd5 = t512;
    *(uint8_t*)0x7fff001fedd4 = t513;
    *(uint8_t*)0x7fff001fedd3 = t514;
    *(uint8_t*)0x7fff001fedd2 = t515;
    *(uint8_t*)0x7fff001fedd1 = t516;
    *(uint64_t*)0x7fff001fedd0 = v5708;

    // 0x1421e46b3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5736;

    // 0x1421e470a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5837;

    // 0x1421e4719: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x8f;
    *(uint8_t*)0x7fff001fecbe = 0x94;
    *(uint8_t*)0x7fff001fecbd = 0xd8;
    *(uint8_t*)0x7fff001fecbc = 0x9e;
    *(uint8_t*)0x7fff001fecbb = 0x5c;
    *(uint8_t*)0x7fff001fecba = 0x9a;
    *(uint8_t*)0x7fff001fecb9 = 0x66;
    *(uint64_t*)0x7fff001fecb8 = v5866;

    // 0x1421e47d0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x7e;
    *(uint8_t*)0x7fff001fed0e = 0x55;
    *(uint8_t*)0x7fff001fed0d = 0xb2;
    *(uint8_t*)0x7fff001fed0c = 0x1f;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0x8;
    *(uint8_t*)0x7fff001fed09 = 0xb4;
    *(uint64_t*)0x7fff001fed08 = v6077;

    // 0x1421e47ee: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x41;
    *(uint8_t*)0x7fff001fed16 = 0x20;
    *(uint8_t*)0x7fff001fed15 = 0x4e;
    *(uint8_t*)0x7fff001fed14 = 0xe2;
    *(uint8_t*)0x7fff001fed13 = 0x9d;
    *(uint8_t*)0x7fff001fed12 = 0xc;
    *(uint8_t*)0x7fff001fed11 = 0x82;
    *(uint64_t*)0x7fff001fed10 = v6117;

    // 0x1421e481c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6171;

    // 0x1421e486e: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe;
    *(uint8_t*)0x7fff001fed1e = 0x38;
    *(uint8_t*)0x7fff001fed1d = 0x7b;
    *(uint8_t*)0x7fff001fed1c = 0x21;
    *(uint8_t*)0x7fff001fed1b = 0x1b;
    *(uint8_t*)0x7fff001fed1a = 0xb6;
    *(uint8_t*)0x7fff001fed19 = 0x28;
    *(uint64_t*)0x7fff001fed18 = v6268;

    // 0x1421e48b5: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x12;
    *(uint8_t*)0x7fff001fecd6 = 0x4a;
    *(uint8_t*)0x7fff001fecd5 = 0x52;
    *(uint8_t*)0x7fff001fecd4 = 0xf0;
    *(uint8_t*)0x7fff001fecd3 = 0x7b;
    *(uint8_t*)0x7fff001fecd2 = 0x23;
    *(uint8_t*)0x7fff001fecd1 = 0x20;
    *(uint64_t*)0x7fff001fecd0 = v6352;

    // 0x1421e49b9: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6299;

    // 0x1421e49e1: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6703;

    // 0x1421e49f4: and ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x1421e4a25: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t518;
    *(uint8_t*)0x7fff001fecde = t519;
    *(uint8_t*)0x7fff001fecdd = t520;
    *(uint8_t*)0x7fff001fecdc = t521;
    *(uint8_t*)0x7fff001fecdb = t522;
    *(uint8_t*)0x7fff001fecda = t523;
    *(uint8_t*)0x7fff001fecd9 = t524;
    *(uint64_t*)0x7fff001fecd8 = v6790;

    // 0x1421e4a66: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t525;
    *(uint8_t*)0x7fff001fee16 = t526;
    *(uint8_t*)0x7fff001fee15 = t527;
    *(uint8_t*)0x7fff001fee14 = t528;
    *(uint8_t*)0x7fff001fee13 = t529;
    *(uint8_t*)0x7fff001fee12 = t530;
    *(uint8_t*)0x7fff001fee11 = t531;
    *(uint64_t*)0x7fff001fee10 = v6739;

    // 0x1421e4a6d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t532;
    *(uint8_t*)0x7fff001fed8e = t533;
    *(uint8_t*)0x7fff001fed8d = t534;
    *(uint8_t*)0x7fff001fed8c = t535;
    *(uint8_t*)0x7fff001fed8b = t536;
    *(uint8_t*)0x7fff001fed8a = t537;
    *(uint8_t*)0x7fff001fed89 = t538;
    *(uint64_t*)0x7fff001fed88 = v6895;

    // 0x1421e4a96: cmp esi, 0x1f
    *(bytes<0>*)<sym> = 0x20965;

    // 0x1421e4a9e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffdf681;

    // 0x1421e4aca: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xfffffe6d;

    // 0x1421e4ae9: mov qword ptr [r11 + r14], r9
    *(uint8_t*)0x7fff001fec87 = 0x33;
    *(uint8_t*)0x7fff001fec86 = 0xeb;
    *(uint8_t*)0x7fff001fec85 = 0x87;
    *(uint8_t*)0x7fff001fec84 = 0x49;
    *(uint8_t*)0x7fff001fec83 = 0x49;
    *(uint8_t*)0x7fff001fec82 = 0x62;
    *(uint8_t*)0x7fff001fec81 = 0xd5;
    *(uint64_t*)0x7fff001fec80 = v7077;

    // 0x1421e4b33: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e4b3c: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e4b57: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x8;
    *(uint8_t*)0x7fff001ff00e = 0x51;
    *(uint8_t*)0x7fff001ff00d = 0x5b;
    *(uint8_t*)0x7fff001ff00c = 0xed;
    *(uint8_t*)0x7fff001ff00b = 0x47;
    *(uint8_t*)0x7fff001ff00a = 0x45;
    *(uint8_t*)0x7fff001ff009 = 0x87;
    *(uint64_t*)0x7fff001ff008 = v7231;

    // 0x1421e4b7b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7286;

    // 0x1421e4b8b: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7308;

    // 0x1421e4b95: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7326;

    // 0x1421e4bd0: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t539;
    *(uint8_t*)0x7fff001fed76 = t540;
    *(uint8_t*)0x7fff001fed75 = t541;
    *(uint8_t*)0x7fff001fed74 = t542;
    *(uint8_t*)0x7fff001fed73 = t543;
    *(uint8_t*)0x7fff001fed72 = t544;
    *(uint8_t*)0x7fff001fed71 = t545;
    *(uint64_t*)0x7fff001fed70 = v7423;

    // 0x1421e4bdb: mov ecx, eax
    *(bytes<0>*)<sym> = t546;

    // 0x1421e4bdd: and ecx, 0x46182
    *(bytes<0>*)<sym> = t547;

    // 0x1421e4be3: add ecx, ecx
    *(bytes<0>*)<sym> = t548;

    // 0x1421e4bea: lea edi, [rax + rdx]
    *(bytes<0>*)<sym> = t549;

    // 0x1421e4bf2: and edi, esi
    *(bytes<0>*)<sym> = t550;

    // 0x1421e4bf4: neg ecx
    *(bytes<0>*)<sym> = t551;

    // 0x1421e4bf6: add ecx, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1421e4bf8: add ecx, 0x146182
    *(bytes<0>*)<sym> = t553;

    // 0x1421e4bfe: and ecx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x1421e4c0e: and r8d, 0x14aca1
    *(bytes<0>*)<sym> = t555;

    // 0x1421e4c17: cmp edi, edx
    *(bytes<0>*)<sym> = t556;

    // 0x1421e4c1f: cmp ecx, edi
    *(bytes<0>*)<sym> = t557;

    // 0x1421e4c24: add r10d, esi
    *(bytes<0>*)<sym> = t558;

    // 0x1421e4c2c: lea edi, [r10 + rbx]
    *(bytes<0>*)<sym> = t559;

    // 0x1421e4c33: sub edi, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x1421e4c36: sub edi, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1421e4c47: and r15d, edi
    *(bytes<0>*)<sym> = t562;

    // 0x1421e4c4a: and r12d, edi
    *(bytes<0>*)<sym> = t563;

    // 0x1421e4c5b: and edi, 0x6e8ef
    *(bytes<0>*)<sym> = t564;

    // 0x1421e4c64: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t565;

    // 0x1421e4c6f: mov r11d, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x1421e4c72: and r11d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1421e4c78: cmp r15d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1421e4c7f: or r11d, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x1421e4c84: cmp r12d, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x1421e4c8a: add r8d, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1421e4c8d: neg r8d
    *(bytes<0>*)<sym> = t572;

    // 0x1421e4c93: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t573;

    // 0x1421e4c9e: add r11d, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x1421e4ca1: mov r8d, r12d
    *(bytes<0>*)<sym> = t575;

    // 0x1421e4ca4: and r8d, edx
    *(bytes<0>*)<sym> = t576;

    // 0x1421e4ca7: or r8d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x1421e4caf: add eax, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x1421e4cb5: sub eax, edi
    *(bytes<0>*)<sym> = t579;

    // 0x1421e4cb7: sub eax, r8d
    *(bytes<0>*)<sym> = t580;

    // 0x1421e4cd6: and r14d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1421e4cd9: and r15d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1421e4cea: cmp r14d, r13d
    *(bytes<0>*)<sym> = t583;

    // 0x1421e4cf7: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t584;

    // 0x1421e4d0b: cmp r15d, r14d
    *(bytes<0>*)<sym> = t585;

    // 0x1421e4d17: add r8d, edi
    *(bytes<0>*)<sym> = t586;

    // 0x1421e4d24: movzx eax, dl
    *(bytes<0>*)<sym> = t587;
    *(bytes<0>*)<sym> = t588;

    // 0x1421e4d3e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v8019;

    // 0x1421e4d61: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t596;
    *(uint8_t*)0x7fff001fed66 = t597;
    *(uint8_t*)0x7fff001fed65 = t598;
    *(uint8_t*)0x7fff001fed64 = t599;
    *(uint8_t*)0x7fff001fed63 = t600;
    *(uint8_t*)0x7fff001fed62 = t601;
    *(uint8_t*)0x7fff001fed61 = t602;
    *(uint64_t*)0x7fff001fed60 = v8067;

    // 0x1421e4e9b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v8418;

    // 0x1421e4f15: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t610;
    *(uint8_t*)0x7fff001fee1e = t611;
    *(uint8_t*)0x7fff001fee1d = t612;
    *(uint8_t*)0x7fff001fee1c = t613;
    *(uint8_t*)0x7fff001fee1b = t614;
    *(uint8_t*)0x7fff001fee1a = t615;
    *(uint8_t*)0x7fff001fee19 = t616;
    *(uint64_t*)0x7fff001fee18 = v8544;

    // 0x1421e4f26: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t617;
    *(uint8_t*)0x7fff001fedce = t618;
    *(uint8_t*)0x7fff001fedcd = t619;
    *(uint8_t*)0x7fff001fedcc = t620;
    *(uint8_t*)0x7fff001fedcb = t621;
    *(uint8_t*)0x7fff001fedca = t622;
    *(uint8_t*)0x7fff001fedc9 = t623;
    *(uint64_t*)0x7fff001fedc8 = v8575;

    // 0x1421e4f8a: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t624;
    *(uint8_t*)0x7fff001fed86 = t625;
    *(uint8_t*)0x7fff001fed85 = t626;
    *(uint8_t*)0x7fff001fed84 = t627;
    *(uint8_t*)0x7fff001fed83 = t628;
    *(uint8_t*)0x7fff001fed82 = t629;
    *(uint8_t*)0x7fff001fed81 = t630;
    *(uint64_t*)0x7fff001fed80 = v8689;

    // 0x1421e501f: mov edx, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x1421e5024: mov r9d, ebx
    *(bytes<0>*)<sym> = t632;

    // 0x1421e504b: and r9d, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t633;

    // 0x1421e5052: and r9d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t634;

    // 0x1421e505f: and r9d, edx
    *(bytes<0>*)<sym> = t635;

    // 0x1421e5062: and r9d, eax
    *(bytes<0>*)<sym> = t636;

    // 0x1421e5068: or r9d, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x1421e5087: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t638;
    *(uint8_t*)0x7fff001fedbe = t639;
    *(uint8_t*)0x7fff001fedbd = t640;
    *(uint8_t*)0x7fff001fedbc = t641;
    *(uint8_t*)0x7fff001fedbb = t642;
    *(uint8_t*)0x7fff001fedba = t643;
    *(uint8_t*)0x7fff001fedb9 = t644;
    *(uint64_t*)0x7fff001fedb8 = v8990;

    // 0x1421e5107: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t645;
    *(uint8_t*)0x7fff001fedfe = t646;
    *(uint8_t*)0x7fff001fedfd = t647;
    *(uint8_t*)0x7fff001fedfc = t648;
    *(uint8_t*)0x7fff001fedfb = t649;
    *(uint8_t*)0x7fff001fedfa = t650;
    *(uint8_t*)0x7fff001fedf9 = t651;
    *(uint64_t*)0x7fff001fedf8 = v9142;

    // 0x1421e5197: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t652;
    *(uint8_t*)0x7fff001fedee = t653;
    *(uint8_t*)0x7fff001feded = t654;
    *(uint8_t*)0x7fff001fedec = t655;
    *(uint8_t*)0x7fff001fedeb = t656;
    *(uint8_t*)0x7fff001fedea = t657;
    *(uint8_t*)0x7fff001fede9 = t658;
    *(uint64_t*)0x7fff001fede8 = v9336;

    // 0x1421e51b2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x1d;
    *(uint8_t*)0x7fff001fed5e = 0xf4;
    *(uint8_t*)0x7fff001fed5d = 0xbc;
    *(uint8_t*)0x7fff001fed5c = 0x2b;
    *(uint8_t*)0x7fff001fed5b = 0x12;
    *(uint8_t*)0x7fff001fed5a = 0xe5;
    *(uint8_t*)0x7fff001fed59 = 0x9b;
    *(uint64_t*)0x7fff001fed58 = v9366;

    // 0x1421e51c3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x92;
    *(uint8_t*)0x7fff001fee0e = 0xf;
    *(uint8_t*)0x7fff001fee0d = 0x26;
    *(uint8_t*)0x7fff001fee0c = 0x41;
    *(uint8_t*)0x7fff001fee0b = 0x57;
    *(uint8_t*)0x7fff001fee0a = 0xab;
    *(uint8_t*)0x7fff001fee09 = 0xa3;
    *(uint64_t*)0x7fff001fee08 = v9387;

    // 0x1421e51f9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t659;
    *(uint8_t*)0x7fff001fedc6 = t660;
    *(uint8_t*)0x7fff001fedc5 = t661;
    *(uint8_t*)0x7fff001fedc4 = t662;
    *(uint8_t*)0x7fff001fedc3 = t663;
    *(uint8_t*)0x7fff001fedc2 = t664;
    *(uint8_t*)0x7fff001fedc1 = t665;
    *(uint64_t*)0x7fff001fedc0 = v9443;

    // 0x1421e5232: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfff7e566;

    // 0x1421e5260: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffed3f1d;

    // 0x1421e5268: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x12c0e3;

    // 0x1421e52a5: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xffe09994;

    // 0x1421e52b6: mov qword ptr [rsi], r9
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v9722;

    // 0x1421e52c0: mov qword ptr [rsi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v9735;

    // 0x1421e52cb: mov qword ptr [rsi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t680;
    *(uint8_t*)0x7fff001fee76 = t681;
    *(uint8_t*)0x7fff001fee75 = t682;
    *(uint8_t*)0x7fff001fee74 = t683;
    *(uint8_t*)0x7fff001fee73 = t684;
    *(uint8_t*)0x7fff001fee72 = t685;
    *(uint8_t*)0x7fff001fee71 = t686;
    *(uint64_t*)0x7fff001fee70 = v9748;

    // 0x1421e52d3: mov qword ptr [rsi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t687;
    *(uint8_t*)0x7fff001fee96 = t688;
    *(uint8_t*)0x7fff001fee95 = t689;
    *(uint8_t*)0x7fff001fee94 = t690;
    *(uint8_t*)0x7fff001fee93 = t691;
    *(uint8_t*)0x7fff001fee92 = t692;
    *(uint8_t*)0x7fff001fee91 = t693;
    *(uint64_t*)0x7fff001fee90 = v9761;

    // 0x1421e52db: mov qword ptr [rsi + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t694;
    *(uint8_t*)0x7fff001feece = t695;
    *(uint8_t*)0x7fff001feecd = t696;
    *(uint8_t*)0x7fff001feecc = t697;
    *(uint8_t*)0x7fff001feecb = t698;
    *(uint8_t*)0x7fff001feeca = t699;
    *(uint8_t*)0x7fff001feec9 = t700;
    *(uint64_t*)0x7fff001feec8 = v9774;

    // 0x1421e52e9: mov qword ptr [rsi + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t701;
    *(uint8_t*)0x7fff001feeee = t702;
    *(uint8_t*)0x7fff001feeed = t703;
    *(uint8_t*)0x7fff001feeec = t704;
    *(uint8_t*)0x7fff001feeeb = t705;
    *(uint8_t*)0x7fff001feeea = t706;
    *(uint8_t*)0x7fff001feee9 = t707;
    *(uint64_t*)0x7fff001feee8 = v9787;

    // 0x1421e52f0: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t708;
    *(uint8_t*)0x7fff001fef36 = t709;
    *(uint8_t*)0x7fff001fef35 = t710;
    *(uint8_t*)0x7fff001fef34 = t711;
    *(uint8_t*)0x7fff001fef33 = t712;
    *(uint8_t*)0x7fff001fef32 = t713;
    *(uint8_t*)0x7fff001fef31 = t714;
    *(uint64_t*)0x7fff001fef30 = v8852;

    // 0x1421e52fb: mov qword ptr [rsi + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t715;
    *(uint8_t*)0x7fff001fef46 = t716;
    *(uint8_t*)0x7fff001fef45 = t717;
    *(uint8_t*)0x7fff001fef44 = t718;
    *(uint8_t*)0x7fff001fef43 = t719;
    *(uint8_t*)0x7fff001fef42 = t720;
    *(uint8_t*)0x7fff001fef41 = t721;
    *(uint64_t*)0x7fff001fef40 = v9811;

    // 0x1421e5302: mov qword ptr [rsi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t722;
    *(uint8_t*)0x7fff001fef96 = t723;
    *(uint8_t*)0x7fff001fef95 = t724;
    *(uint8_t*)0x7fff001fef94 = t725;
    *(uint8_t*)0x7fff001fef93 = t726;
    *(uint8_t*)0x7fff001fef92 = t727;
    *(uint8_t*)0x7fff001fef91 = t728;
    *(uint64_t*)0x7fff001fef90 = v9091;

    // 0x1421e530d: mov qword ptr [rsi + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t729;
    *(uint8_t*)0x7fff001fef9e = t730;
    *(uint8_t*)0x7fff001fef9d = t731;
    *(uint8_t*)0x7fff001fef9c = t732;
    *(uint8_t*)0x7fff001fef9b = t733;
    *(uint8_t*)0x7fff001fef9a = t734;
    *(uint8_t*)0x7fff001fef99 = t735;
    *(uint64_t*)0x7fff001fef98 = v9835;

    // 0x1421e531b: mov qword ptr [rsi + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t736;
    *(uint8_t*)0x7fff001fefb6 = t737;
    *(uint8_t*)0x7fff001fefb5 = t738;
    *(uint8_t*)0x7fff001fefb4 = t739;
    *(uint8_t*)0x7fff001fefb3 = t740;
    *(uint8_t*)0x7fff001fefb2 = t741;
    *(uint8_t*)0x7fff001fefb1 = t742;
    *(uint64_t*)0x7fff001fefb0 = v9850;

    // 0x1421e532b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1f666c;

    // 0x1421e53eb: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t743;
    *(uint8_t*)0x7fff001fefde = t744;
    *(uint8_t*)0x7fff001fefdd = t745;
    *(uint8_t*)0x7fff001fefdc = t746;
    *(uint8_t*)0x7fff001fefdb = t747;
    *(uint8_t*)0x7fff001fefda = t748;
    *(uint8_t*)0x7fff001fefd9 = t749;
    *(uint64_t*)0x7fff001fefd8 = v10102;

    // 0x1421e5464: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x47;
    *(uint64_t*)0x7fff001fefe0 = v10231;

    // 0x140429148: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x14042914d;

    // 0x140429155: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x140429159;

    // 0x8515bed474587ac: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t750;
    *(uint8_t*)0x8515bed474587ac = t750;

    // 0x8515bed474587ae: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t751;
    *(uint8_t*)0x8515bed474587ac = t751;

    // 0x8515bed474587b0: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t752;
    *(uint8_t*)0x8515bed474587ac = t752;

    // 0x8515bed474587b2: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t753;
    *(uint8_t*)0x8515bed474587ac = t753;

    // 0x8515bed474587b4: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t754;
    *(uint8_t*)0x8515bed474587ac = t754;

    // 0x8515bed474587b6: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t755;
    *(uint8_t*)0x8515bed474587ac = t755;

    // 0x8515bed474587b8: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t756;
    *(uint8_t*)0x8515bed474587ac = t756;

    // 0x8515bed474587ba: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t757;
    *(uint8_t*)0x8515bed474587ac = t757;

    // 0x8515bed474587bc: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t758;
    *(uint8_t*)0x8515bed474587ac = t758;

    // 0x8515bed474587be: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t759;
    *(uint8_t*)0x8515bed474587ac = t759;

    // 0x8515bed474587c0: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t760;
    *(uint8_t*)0x8515bed474587ac = t760;

    // 0x8515bed474587c2: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t761;
    *(uint8_t*)0x8515bed474587ac = t761;

    // 0x8515bed474587c4: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t762;
    *(uint8_t*)0x8515bed474587ac = t762;

    // 0x8515bed474587c6: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t763;
    *(uint8_t*)0x8515bed474587ac = t763;

    // 0x8515bed474587c8: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t764;
    *(uint8_t*)0x8515bed474587ac = t764;

    // 0x8515bed474587ca: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t765;
    *(uint8_t*)0x8515bed474587ac = t765;

    // 0x8515bed474587cc: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t766;
    *(uint8_t*)0x8515bed474587ac = t766;

    // 0x8515bed474587ce: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t767;
    *(uint8_t*)0x8515bed474587ac = t767;

    // 0x8515bed474587d0: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t768;
    *(uint8_t*)0x8515bed474587ac = t768;

    // 0x8515bed474587d2: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t769;
    *(uint8_t*)0x8515bed474587ac = t769;

    // 0x8515bed474587d4: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t770;
    *(uint8_t*)0x8515bed474587ac = t770;

    // 0x8515bed474587d6: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t771;
    *(uint8_t*)0x8515bed474587ac = t771;

    // 0x8515bed474587d8: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t772;
    *(uint8_t*)0x8515bed474587ac = t772;

    // 0x8515bed474587da: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t773;
    *(uint8_t*)0x8515bed474587ac = t773;

    // 0x8515bed474587dc: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t774;
    *(uint8_t*)0x8515bed474587ac = t774;

    // 0x8515bed474587de: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t775;
    *(uint8_t*)0x8515bed474587ac = t775;

    // 0x8515bed474587e0: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t776;
    *(uint8_t*)0x8515bed474587ac = t776;

    // 0x8515bed474587e2: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t777;
    *(uint8_t*)0x8515bed474587ac = t777;

    // 0x8515bed474587e4: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t778;
    *(uint8_t*)0x8515bed474587ac = t778;

    // 0x8515bed474587e6: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t779;
    *(uint8_t*)0x8515bed474587ac = t779;

    // 0x8515bed474587e8: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t780;
    *(uint8_t*)0x8515bed474587ac = t780;

    // 0x8515bed474587ea: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t781;
    *(uint8_t*)0x8515bed474587ac = t781;

    // 0x8515bed474587ec: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t782;
    *(uint8_t*)0x8515bed474587ac = t782;

    // 0x8515bed474587ee: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t783;
    *(uint8_t*)0x8515bed474587ac = t783;

    // 0x8515bed474587f0: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t784;
    *(uint8_t*)0x8515bed474587ac = t784;

    // 0x8515bed474587f2: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t785;
    *(uint8_t*)0x8515bed474587ac = t785;

    // 0x8515bed474587f4: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t786;
    *(uint8_t*)0x8515bed474587ac = t786;

    // 0x8515bed474587f6: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t787;
    *(uint8_t*)0x8515bed474587ac = t787;

    // 0x8515bed474587f8: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t788;
    *(uint8_t*)0x8515bed474587ac = t788;

    // 0x8515bed474587fa: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t789;
    *(uint8_t*)0x8515bed474587ac = t789;

    // 0x8515bed474587fc: add byte ptr [rax], al
    *(uint8_t*)0x8515bed474587ac = t790;
    *(uint8_t*)0x8515bed474587ac = t790;
```
