# Devirtualized pseudocode — chain driver_14045e2ed

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e2ed` |
| seed | `0x13ad96233bd56301` |
| insns_emulated | `3887` |
| expected_insns | `1193` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x21c72caf89830914` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1130 |
| raw mem_writes | 6673 |
| stmts after lifting | 2677 |
| constant-only writes before fold | 1127 |
| constant-only writes after fold  | 1127 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 645 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xab3e5c18ab408ef8
   rcx = 0xcffb921d5ffea57f
   rdx = 0x21c72caf8982f4ba
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x21c72caf89830916
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = concat(extract<63:8>(v2403), 0x1)
    t4 = (v3185 + v3364)
    t5 = zext<?>(v3442)
    t6 = concat(extract<63:8>(v3443), 0x1)
    t7 = (v3474 * v3172)
    t8 = zext<?>(v3922)
    t9 = (v4185 ^ v4181)
   t10 = (v4187 * v4181)
   t11 = (v4198 >> 0x3c)
   t12 = (v4207 >> 0x20)
   t13 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t14 = (v4236 ^ v4234)
   t15 = (v4238 * v4234)
   t16 = (v4249 >> 0x3c)
   t17 = (v4258 >> 0x20)
   t18 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t19 = (v4216 ^ v4194)
   t20 = (v4274 * v4181)
   t21 = (v4267 ^ v4245)
   t22 = (v4285 * v4234)
   t23 = (v4292 ^ v4281)
   t24 = (v4303 ^ v4296)
   t25 = (v4314 ^ v4312)
   t26 = (v4316 * v4312)
   t27 = (v4327 >> 0x3c)
   t28 = (v4336 >> 0x20)
   t29 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t30 = (v4345 ^ v4323)
   t31 = (v4352 * v4312)
   t32 = (v4359 ^ v4281)
   t33 = (v4370 ^ v4363)
   t34 = (v4372 | v4305)
   t35 = concat(0x0, ((v4391 == 1) ? 0x1 : 0x0))
   t36 = (v4183 ^ v4395)
   t37 = (v4397 * v4395)
   t38 = (v4408 >> 0x3c)
   t39 = (v4417 >> 0x20)
   t40 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t41 = (v4426 ^ v4404)
   t42 = (v4433 * v4395)
   t43 = (v4440 ^ v4281)
   t44 = concat(0x0, ((v4466 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4515)
   t46 = (v4740 + v4742)
   t47 = (v4740 ^ v4757)
   t48 = (v4759 * v4757)
   t49 = (v4770 >> 0x3c)
   t50 = (v4779 >> 0x20)
   t51 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
   t52 = (v4788 ^ v4766)
   t53 = (v4799 * v4757)
   t54 = (v4806 ^ v4281)
   t55 = (v4832 ^ v4830)
   t56 = (v4834 * v4830)
   t57 = (v4845 >> 0x3c)
   t58 = (v4854 >> 0x20)
   t59 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t60 = (v4872 ^ v4870)
   t61 = (v4874 * v4870)
   t62 = (v4885 >> 0x3c)
   t63 = (v4894 >> 0x20)
   t64 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t65 = (v4863 ^ v4841)
   t66 = (v4910 * v4830)
   t67 = (v4903 ^ v4881)
   t68 = (v4921 * v4870)
   t69 = (v4943 * v4744)
   t70 = (v4960 - v4945)
   t71 = (v4525 + v4962)
   t72 = (v5000 + v4817)
   t73 = (v5002 * v4516)
   t74 = (v5036 - v5010)
   t75 = (v4928 ^ v4917)
   t76 = (v5057 ^ v5050)
   t77 = (v5072 ^ v5070)
   t78 = (v5074 * v5070)
   t79 = (v5085 >> 0x3c)
   t80 = (v5094 >> 0x20)
   t81 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
   t82 = (v5103 ^ v5081)
   t83 = (v5110 * v5070)
   t84 = (v5117 ^ v4917)
   t85 = (v5128 ^ v5121)
   t86 = (v5130 | v5059)
   t87 = concat(extract<63:8>(v5059), ((v5146 == 1) ? 0x1 : 0x0))
   t88 = (v5152 ^ v5150)
   t89 = (v5165 * v5150)
   t90 = (v5176 >> 0x3c)
   t91 = (v5185 >> 0x20)
   t92 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t93 = (v5194 ^ v5172)
   t94 = (v5201 * v5150)
   t95 = concat(0x0, (0x1 & ((v5146 == 1) ? 0x1 : 0x0)))
   t96 = (v5208 ^ v4917)
   t97 = concat(0x0, ((v5236 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5243)
   t99 = zext<?>(v5250)
  t100 = (v5273 ^ v5271)
  t101 = (v5275 * v5271)
  t102 = (v5286 >> 0x3c)
  t103 = (v5295 >> 0x20)
  t104 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
  t105 = (v5304 ^ v5282)
  t106 = (v5311 * v5271)
  t107 = (v5318 ^ v4917)
  t108 = (v5046 + v5010)
  t109 = (v5348 - v5340)
  t110 = (v5358 + v5350)
  t111 = (v5372 ^ v5368)
  t112 = (v5374 * v5368)
  t113 = (v5385 >> 0x3c)
  t114 = (v5394 >> 0x20)
  t115 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t116 = (v5360 * v5258)
  t117 = (v5410 + v5340)
  t118 = (v5403 ^ v5381)
  t119 = (v5422 * v5368)
  t120 = (v5435 ^ v5433)
  t121 = (v5437 * v5433)
  t122 = (v5448 >> 0x3c)
  t123 = (v5457 >> 0x20)
  t124 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
  t125 = (v5466 ^ v5444)
  t126 = (v5473 * v5433)
  t127 = (v5429 ^ v5480)
  t128 = (v5370 ^ v5491)
  t129 = (v5495 * v5491)
  t130 = (v5506 >> 0x3c)
  t131 = (v5515 >> 0x20)
  t132 = (v5517 >> (zext<64>(extract<7:0>(v5508)) & 0x3f))
  t133 = (v5531 ^ v5484)
  t134 = (v5524 ^ v5502)
  t135 = (v5553 * v5491)
  t136 = (v5560 ^ v5480)
  t137 = (v5573 ^ v5571)
  t138 = (v5577 * v5571)
  t139 = (v5588 >> 0x3c)
  t140 = (v5597 >> 0x20)
  t141 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
  t142 = (v5613 ^ v5564)
  t143 = (v5606 ^ v5584)
  t144 = (v5635 * v5571)
  t145 = (v5642 ^ v5480)
  t146 = (v5653 ^ v5646)
  t147 = (v5703 - v5414)
  t148 = (v5730 | v5540)
  t149 = (v5732 | v5662)
  t150 = concat(0x0, ((v5751 == 1) ? 0x1 : 0x0))
  t151 = (v5757 ^ v5755)
  t152 = (v5759 * v5755)
  t153 = (v5770 >> 0x3c)
  t154 = (v5779 >> 0x20)
  t155 = (v5781 >> (zext<64>(extract<7:0>(v5772)) & 0x3f))
  t156 = (v5788 ^ v5766)
  t157 = (v5795 * v5755)
  t158 = (v5802 ^ v5480)
  t159 = (v5824 - v5414)
  t160 = (v5826 - v5726)
  t161 = (v5884 + v5834)
  t162 = zext<?>(v5958)
  t163 = (v5886 * v5959)
  t164 = (v5726 + v5977)
  t165 = (v5992 + v5414)
  t166 = (v6002 - v5994)
  t167 = concat(extract<63:8>(v5575), 0x0)
  t168 = (v6249 - v5414)
  t169 = (v6256 - v5726)
  t170 = (v6264 - v5977)
  t171 = (v6272 - v6025)
  t172 = (v6288 + v6280)
  t173 = (v5994 + v2792)
  t174 = (v6298 + v6025)
  t175 = (v6314 + v6306)
  t176 = zext<?>(v6324)
  t177 = concat(extract<63:8>(v6325), 0x0)
  t178 = (v6388 & v6384)
  t179 = (v6386 >> 0x1a)
  t180 = (v6426 & v6384)
  t181 = (v6544 >> 0x34)
  t182 = (v6777 | v6779)
  t183 = (v6799 - v6768)
  t184 = (v6781 * v6801)
  t185 = (v6768 + v6809)
  t186 = (v6815 - v6822)
  t187 = (v6832 + v6824)
  t188 = (v6809 + v6844)
  t189 = (v6801 - v6848)
  t190 = (v6866 - v6822)
  t191 = (v6868 - v6844)
  t192 = (v6844 + v6822)
  t193 = (v6892 * v6894)
  t194 = (v6876 - v6896)
  t195 = (v6856 - v6896)
  t196 = (v6884 + v6896)
  t197 = (v6908 - v6926)
  t198 = (v6916 + v6926)
  t199 = (v6977 | v6984)
  t200 = (v6984 | v6970)
  t201 = concat(0x0, ((v5236 == 0) ? 0x1 : 0x0))
  t202 = concat(0x0, (((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v6926), ((v5064 == 0) ? 0x1 : 0x0))
  t204 = concat(0x0, ((((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)) | ((v5064 == 0) ? 0x1 : 0x0)))
  t205 = concat(0x0, (0x74 & ((((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)) | ((v5064 == 0) ? 0x1 : 0x0))))
  t206 = (v7048 - v7050)
  t207 = zext<?>(v7061)
  t208 = (v6998 | v7062)
  t209 = (v7052 * v7075)
  t210 = (v7082 + v7050)
  t211 = (v7105 - v7107)
  t212 = (v7109 * v7075)
  t213 = (v7117 + v7107)
  t214 = (v7140 * v6781)
  t215 = (v7148 - v7146)
  t216 = (v7150 - v7142)
  t217 = (v6991 | v6775)
  t218 = (v7194 * v7176)
  t219 = (v7196 + v6962)
  t220 = (v6962 + v7146)
  t221 = (v6894 | v6842)
  t222 = (v7234 * v7158)
  t223 = (v7168 - v7236)
  t224 = (v7240 - v7142)
  t225 = (v7219 + v7142)
  t226 = (v7158 - v7236)
  t227 = (v7256 + v7236)
  t228 = (v7264 - v7282)
  t229 = (v7272 + v7282)
  t230 = (v7318 | v5533)
  t231 = concat(extract<63:8>(v7142), 0x0)
  t232 = (v7320 | v5615)
  t233 = concat(extract<63:8>(v7345), ((v7350 == 0) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v7345), (((v7350 == 0) ? 0x1 : 0x0) & 0x74))
  t235 = zext<?>(v7382)
  t236 = (v7383 | v7327)
  t237 = (v7363 * v7385)
  t238 = (v7392 + v3406)
  t239 = zext<?>(v7415)
  t240 = extract<63:0>(v3922)
  t241 = -(v7418)
  t242 = extract<63:0>(v7415)
  t243 = -((v7430 + zext<?>(v7424)))
  t244 = concat(extract<63:8>(v7385), 0x0)
  t245 = zext<?>(v7458)
  t246 = zext<?>(v7499)
  t247 = (v7507 | v7500)
  t248 = (v7434 * v7509)
  t249 = (v7509 * v7422)
  t250 = extract<127:64>((zext<?>(v7509) * zext<?>(v7422)))
  t251 = (v7521 + v7516)
  t252 = (v7520 + v7418)
  t253 = ((v7525 + v7430) + zext<?>(v7535))
  t254 = (v7571 * v7075)
  t255 = (v7577 + v7573)
  t256 = (v7579 * v3081)
  t257 = (v7612 * v7616)
  t258 = (v7610 - v7618)
  t259 = zext<?>(v7630)
  t260 = (v7631 + v7622)
  t261 = (v7622 + v7614)
  t262 = (v7635 - v7593)
  t263 = (v7661 * v6781)
  t264 = (v7645 - v7593)
  t265 = (v7673 - v7669)
  t266 = (v7681 * v7227)
  t267 = (v7653 - v7669)
  t268 = (v7693 - v7689)
  t269 = (v7618 + v7593)
  t270 = (v7713 + v7669)
  t271 = (v7721 + v7689)
  t272 = (v7737 + v7729)
  t273 = (v7739 + v7709)
  t274 = (v7755 - v7757)
  t275 = (v7759 * v7075)
  t276 = (v7767 + v7757)
  t277 = (v7790 | v7616)
  t278 = (v7799 - v6768)
  t279 = (v7801 * v7792)
  t280 = (v7809 + v6768)
  t281 = (v7832 - v7834)
  t282 = (v7836 * v7075)
  t283 = (v7844 + v7834)
  t284 = (v7856 - v7858)
  t285 = (v7860 * v7075)
  t286 = (v7868 + v7858)
  t287 = (v7227 | v7062)
  t288 = (v7962 - v7964)
  t289 = (v7891 * v7966)
  t290 = (v8258 - v7964)
  t291 = (v7974 + v7964)
  t292 = (v8260 - v7974)
  t293 = (v7966 - v7974)
  t294 = (v8268 + v8286)
  t295 = (v8278 - v8286)
  t296 = (v8329 + v4797)
  t297 = (v8348 + v2792)
  t298 = (v8341 - v8350)
  t299 = (v8377 + v8369)
  t300 = (v8387 - v8389)
  t301 = (v8331 * v8399)
  t302 = (v8379 * v8399)
  t303 = (v8409 * v8411)
  t304 = (v8417 + v8413)
  t305 = (v8419 * v8399)
  t306 = (v8399 * v8391)
  t307 = (v8389 + v8431)
  t308 = (v8443 - v8435)
  t309 = (v8459 - v8435)
  t310 = (v8251 - v8435)
  t311 = (v8435 + v8455)
  t312 = (v8461 - v8455)
  t313 = (v8469 - v8455)
  t314 = (v8455 + v8431)
  t315 = (v8509 - v8501)
  t316 = (v8485 * v8519)
  t317 = (v8477 + v8521)
  t318 = (v8493 - v8521)
  t319 = (v8511 - v8521)
  t320 = (v8525 + v8551)
  t321 = (v8541 - v8551)
  t322 = (v8600 - v8401)
  t323 = (v8610 + v8602)
  t324 = (v8602 + v5806)
  t325 = (v8620 - v8628)
  t326 = (v8640 + v8632)
  t327 = (v8628 + v8401)
  t328 = (v8658 + v8650)
  t329 = (v8642 * v8519)
  t330 = (v8660 + v8668)
  t331 = (v8691 + v8350)
  t332 = (v8693 + v8405)
  t333 = (v8720 + v5322)
  t334 = (v8722 * v5251)
  t335 = (v8748 + v8730)
  t336 = (v8775 * v8411)
  t337 = (v8413 - v8427)
  t338 = (v8789 + v8781)
  t339 = (v8781 - v8799)
  t340 = (v8811 + v8803)
  t341 = (v8813 * v8519)
  t342 = (v8803 - v8821)
  t343 = (v8833 + v8825)
  t344 = (v8825 - v8843)
  t345 = (v8855 + v8847)
  t346 = (v8777 + v8736)
  t347 = (v8869 + v8427)
  t348 = (v8877 + v8799)
  t349 = (v8885 + v8821)
  t350 = (v8893 + v8843)
  t351 = (v8909 + v6365)
  t352 = (v8925 + v8917)
  t353 = zext<?>(v8991)
  t354 = (v9078 * v9076)
  t355 = (v9084 >> 0x20)
  t356 = (v9093 >> 0x3c)
  t357 = (v9086 >> (zext<64>(extract<7:0>(v9095)) & 0x3f))
  t358 = (v9102 ^ v9080)
  t359 = (v9109 * v9076)
  t360 = (v9116 ^ v9020)
  t361 = concat(extract<63:8>(v9014), 0x0)
  t362 = (v9131 * v9120)
  t363 = (v9137 ^ v9020)
  t364 = (v9139 ^ v9133)
  t365 = (v9153 * v9120)
  t366 = (v9159 - v9155)
  t367 = extract<63:56>(v2048)
  t368 = extract<55:48>(v2048)
  t369 = extract<47:40>(v2048)
  t370 = extract<39:32>(v2048)
  t371 = extract<31:24>(v2048)
  t372 = extract<23:16>(v2048)
  t373 = extract<15:8>(v2048)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2054)
  t382 = extract<55:48>(v2054)
  t383 = extract<47:40>(v2054)
  t384 = extract<39:32>(v2054)
  t385 = extract<31:24>(v2054)
  t386 = extract<23:16>(v2054)
  t387 = extract<15:8>(v2054)
  t388 = extract<63:56>(v2058)
  t389 = extract<55:48>(v2058)
  t390 = extract<47:40>(v2058)
  t391 = extract<39:32>(v2058)
  t392 = extract<31:24>(v2058)
  t393 = extract<23:16>(v2058)
  t394 = extract<15:8>(v2058)
  t395 = extract<63:56>(v2056)
  t396 = extract<55:48>(v2056)
  t397 = extract<47:40>(v2056)
  t398 = extract<39:32>(v2056)
  t399 = extract<31:24>(v2056)
  t400 = extract<23:16>(v2056)
  t401 = extract<15:8>(v2056)
  t402 = extract<63:56>(v2051)
  t403 = extract<55:48>(v2051)
  t404 = extract<47:40>(v2051)
  t405 = extract<39:32>(v2051)
  t406 = extract<31:24>(v2051)
  t407 = extract<23:16>(v2051)
  t408 = extract<15:8>(v2051)
  t409 = extract<63:56>(v2053)
  t410 = extract<55:48>(v2053)
  t411 = extract<47:40>(v2053)
  t412 = extract<39:32>(v2053)
  t413 = extract<31:24>(v2053)
  t414 = extract<23:16>(v2053)
  t415 = extract<15:8>(v2053)
  t416 = extract<63:56>(v2055)
  t417 = extract<55:48>(v2055)
  t418 = extract<47:40>(v2055)
  t419 = extract<39:32>(v2055)
  t420 = extract<31:24>(v2055)
  t421 = extract<23:16>(v2055)
  t422 = extract<15:8>(v2055)
  t423 = extract<63:56>(v2057)
  t424 = extract<55:48>(v2057)
  t425 = extract<47:40>(v2057)
  t426 = extract<39:32>(v2057)
  t427 = extract<31:24>(v2057)
  t428 = extract<23:16>(v2057)
  t429 = extract<15:8>(v2057)
  t430 = extract<63:56>(v2403)
  t431 = extract<55:48>(v2403)
  t432 = extract<47:40>(v2403)
  t433 = extract<39:32>(v2403)
  t434 = extract<31:24>(v2403)
  t435 = extract<23:16>(v2403)
  t436 = extract<15:8>(v2403)
  t437 = extract<63:56>(v2059)
  t438 = extract<55:48>(v2059)
  t439 = extract<47:40>(v2059)
  t440 = extract<39:32>(v2059)
  t441 = extract<31:24>(v2059)
  t442 = extract<23:16>(v2059)
  t443 = extract<15:8>(v2059)
  t444 = extract<63:56>(v2049)
  t445 = extract<55:48>(v2049)
  t446 = extract<47:40>(v2049)
  t447 = extract<39:32>(v2049)
  t448 = extract<31:24>(v2049)
  t449 = extract<23:16>(v2049)
  t450 = extract<15:8>(v2049)
  t451 = extract<63:56>(v2805)
  t452 = extract<55:48>(v2805)
  t453 = extract<47:40>(v2805)
  t454 = extract<39:32>(v2805)
  t455 = extract<31:24>(v2805)
  t456 = extract<23:16>(v2805)
  t457 = extract<15:8>(v2805)
  t458 = extract<63:56>(v3014)
  t459 = extract<55:48>(v3014)
  t460 = extract<47:40>(v3014)
  t461 = extract<39:32>(v3014)
  t462 = extract<31:24>(v3014)
  t463 = extract<23:16>(v3014)
  t464 = extract<15:8>(v3014)
  t465 = extract<63:56>(v3029)
  t466 = extract<55:48>(v3029)
  t467 = extract<47:40>(v3029)
  t468 = extract<39:32>(v3029)
  t469 = extract<31:24>(v3029)
  t470 = extract<23:16>(v3029)
  t471 = extract<15:8>(v3029)
  t472 = extract<63:56>(v3081)
  t473 = extract<55:48>(v3081)
  t474 = extract<47:40>(v3081)
  t475 = extract<39:32>(v3081)
  t476 = extract<31:24>(v3081)
  t477 = extract<23:16>(v3081)
  t478 = extract<15:8>(v3081)
  t479 = extract<63:56>(v3107)
  t480 = extract<55:48>(v3107)
  t481 = extract<47:40>(v3107)
  t482 = extract<39:32>(v3107)
  t483 = extract<31:24>(v3107)
  t484 = extract<23:16>(v3107)
  t485 = extract<15:8>(v3107)
  t486 = extract<63:56>(v3120)
  t487 = extract<55:48>(v3120)
  t488 = extract<47:40>(v3120)
  t489 = extract<39:32>(v3120)
  t490 = extract<31:24>(v3120)
  t491 = extract<23:16>(v3120)
  t492 = extract<15:8>(v3120)
  t493 = extract<63:56>(v3133)
  t494 = extract<55:48>(v3133)
  t495 = extract<47:40>(v3133)
  t496 = extract<39:32>(v3133)
  t497 = extract<31:24>(v3133)
  t498 = extract<23:16>(v3133)
  t499 = extract<15:8>(v3133)
  t500 = extract<63:56>(v3146)
  t501 = extract<55:48>(v3146)
  t502 = extract<47:40>(v3146)
  t503 = extract<39:32>(v3146)
  t504 = extract<31:24>(v3146)
  t505 = extract<23:16>(v3146)
  t506 = extract<15:8>(v3146)
  t507 = extract<63:56>(v3159)
  t508 = extract<55:48>(v3159)
  t509 = extract<47:40>(v3159)
  t510 = extract<39:32>(v3159)
  t511 = extract<31:24>(v3159)
  t512 = extract<23:16>(v3159)
  t513 = extract<15:8>(v3159)
  t514 = extract<63:56>(v3172)
  t515 = extract<55:48>(v3172)
  t516 = extract<47:40>(v3172)
  t517 = extract<39:32>(v3172)
  t518 = extract<31:24>(v3172)
  t519 = extract<23:16>(v3172)
  t520 = extract<15:8>(v3172)
  t521 = extract<63:56>(v3383)
  t522 = extract<55:48>(v3383)
  t523 = extract<47:40>(v3383)
  t524 = extract<39:32>(v3383)
  t525 = extract<31:24>(v3383)
  t526 = extract<23:16>(v3383)
  t527 = extract<15:8>(v3383)
  t528 = extract<31:0>(v2897)
  t529 = extract<63:56>(v3476)
  t530 = extract<55:48>(v3476)
  t531 = extract<47:40>(v3476)
  t532 = extract<39:32>(v3476)
  t533 = extract<31:24>(v3476)
  t534 = extract<23:16>(v3476)
  t535 = extract<15:8>(v3476)
  t536 = concat(v3190, v3191, v3192, v3193, v3194, v3195, v3196, v3197, v3494, v3495, v3496, v3497, v3498, v3499, v3500, v3501)
  t537 = (v4444 - v4451)
  t538 = extract<63:56>(v4470)
  t539 = extract<55:48>(v4470)
  t540 = extract<47:40>(v4470)
  t541 = extract<39:32>(v4470)
  t542 = extract<31:24>(v4470)
  t543 = extract<23:16>(v4470)
  t544 = extract<15:8>(v4470)
  t545 = extract<63:56>(v4485)
  t546 = extract<55:48>(v4485)
  t547 = extract<47:40>(v4485)
  t548 = extract<39:32>(v4485)
  t549 = extract<31:24>(v4485)
  t550 = extract<23:16>(v4485)
  t551 = extract<15:8>(v4485)
  t552 = extract<63:56>(v4500)
  t553 = extract<55:48>(v4500)
  t554 = extract<47:40>(v4500)
  t555 = extract<39:32>(v4500)
  t556 = extract<31:24>(v4500)
  t557 = extract<23:16>(v4500)
  t558 = extract<15:8>(v4500)
  t559 = (extract<31:0>(v4513) & extract<31:0>(v4393))
  t560 = extract<63:56>(v4529)
  t561 = extract<55:48>(v4529)
  t562 = extract<47:40>(v4529)
  t563 = extract<39:32>(v4529)
  t564 = extract<31:24>(v4529)
  t565 = extract<23:16>(v4529)
  t566 = extract<15:8>(v4529)
  t567 = extract<63:56>(v4601)
  t568 = extract<55:48>(v4601)
  t569 = extract<47:40>(v4601)
  t570 = extract<39:32>(v4601)
  t571 = extract<31:24>(v4601)
  t572 = extract<23:16>(v4601)
  t573 = extract<15:8>(v4601)
  t574 = extract<63:56>(v4678)
  t575 = extract<55:48>(v4678)
  t576 = extract<47:40>(v4678)
  t577 = extract<39:32>(v4678)
  t578 = extract<31:24>(v4678)
  t579 = extract<23:16>(v4678)
  t580 = extract<15:8>(v4678)
  t581 = extract<63:56>(v4744)
  t582 = extract<55:48>(v4744)
  t583 = extract<47:40>(v4744)
  t584 = extract<39:32>(v4744)
  t585 = extract<31:24>(v4744)
  t586 = extract<23:16>(v4744)
  t587 = extract<15:8>(v4744)
  t588 = extract<63:56>(v4810)
  t589 = extract<55:48>(v4810)
  t590 = extract<47:40>(v4810)
  t591 = extract<39:32>(v4810)
  t592 = extract<31:24>(v4810)
  t593 = extract<23:16>(v4810)
  t594 = extract<15:8>(v4810)
  t595 = extract<63:56>(v4516)
  t596 = extract<55:48>(v4516)
  t597 = extract<47:40>(v4516)
  t598 = extract<39:32>(v4516)
  t599 = extract<31:24>(v4515)
  t600 = extract<23:16>(v4515)
  t601 = extract<15:8>(v4515)
  t602 = extract<63:56>(v4945)
  t603 = extract<55:48>(v4945)
  t604 = extract<47:40>(v4945)
  t605 = extract<39:32>(v4945)
  t606 = extract<31:24>(v4945)
  t607 = extract<23:16>(v4945)
  t608 = extract<15:8>(v4945)
  t609 = extract<63:56>(v4962)
  t610 = extract<55:48>(v4962)
  t611 = extract<47:40>(v4962)
  t612 = extract<39:32>(v4962)
  t613 = extract<31:24>(v4962)
  t614 = extract<23:16>(v4962)
  t615 = extract<15:8>(v4962)
  t616 = extract<63:56>(v4981)
  t617 = extract<55:48>(v4981)
  t618 = extract<47:40>(v4981)
  t619 = extract<39:32>(v4981)
  t620 = extract<31:24>(v4981)
  t621 = extract<23:16>(v4981)
  t622 = extract<15:8>(v4981)
  t623 = ((v5064 == 0) ? 0x1 : 0x0)
  t624 = ((v5135 == 0) ? 0x1 : 0x0)
  t625 = extract<63:56>(v4797)
  t626 = extract<55:48>(v4797)
  t627 = extract<47:40>(v4797)
  t628 = extract<39:32>(v4797)
  t629 = extract<31:24>(v4797)
  t630 = extract<23:16>(v4797)
  t631 = extract<15:8>(v4797)
  t632 = (v5221 - v5228)
  t633 = (0x1 & ((v5146 == 1) ? 0x1 : 0x0))
  t634 = zext<?>(v5242)
  t635 = ((v5236 == 0) ? 0x1 : 0x0)
  t636 = (extract<31:0>(v5240) & v5243)
  t637 = extract<63:56>(v5251)
  t638 = extract<55:48>(v5251)
  t639 = extract<47:40>(v5251)
  t640 = extract<39:32>(v5251)
  t641 = extract<31:24>(v5250)
  t642 = extract<23:16>(v5250)
  t643 = extract<15:8>(v5250)
  t644 = extract<63:56>(v5322)
  t645 = extract<55:48>(v5322)
  t646 = extract<47:40>(v5322)
  t647 = extract<39:32>(v5322)
  t648 = extract<31:24>(v5322)
  t649 = extract<23:16>(v5322)
  t650 = extract<15:8>(v5322)
  t651 = extract<63:56>(v5533)
  t652 = extract<55:48>(v5533)
  t653 = extract<47:40>(v5533)
  t654 = extract<39:32>(v5533)
  t655 = extract<31:24>(v5533)
  t656 = extract<23:16>(v5533)
  t657 = extract<15:8>(v5533)
  t658 = extract<63:56>(v5615)
  t659 = extract<55:48>(v5615)
  t660 = extract<47:40>(v5615)
  t661 = extract<39:32>(v5615)
  t662 = extract<31:24>(v5615)
  t663 = extract<23:16>(v5615)
  t664 = extract<15:8>(v5615)
  t665 = extract<63:56>(v5655)
  t666 = extract<55:48>(v5655)
  t667 = extract<47:40>(v5655)
  t668 = extract<39:32>(v5655)
  t669 = extract<31:24>(v5655)
  t670 = extract<23:16>(v5655)
  t671 = extract<15:8>(v5655)
  t672 = extract<63:56>(v5806)
  t673 = extract<55:48>(v5806)
  t674 = extract<47:40>(v5806)
  t675 = extract<39:32>(v5806)
  t676 = extract<31:24>(v5806)
  t677 = extract<23:16>(v5806)
  t678 = extract<15:8>(v5806)
  t679 = (extract<31:0>(v5753) & 0x1)
  t680 = extract<63:56>(v5959)
  t681 = extract<55:48>(v5959)
  t682 = extract<47:40>(v5959)
  t683 = extract<39:32>(v5959)
  t684 = extract<31:24>(v5958)
  t685 = extract<23:16>(v5958)
  t686 = extract<15:8>(v5958)
  t687 = extract<31:0>(v6118)
  t688 = extract<63:56>(v6365)
  t689 = extract<55:48>(v6365)
  t690 = extract<47:40>(v6365)
  t691 = extract<39:32>(v6365)
  t692 = extract<31:24>(v6365)
  t693 = extract<23:16>(v6365)
  t694 = extract<15:8>(v6365)
  t695 = extract<63:56>(v6781)
  t696 = extract<55:48>(v6781)
  t697 = extract<47:40>(v6781)
  t698 = extract<39:32>(v6781)
  t699 = extract<31:24>(v6781)
  t700 = extract<23:16>(v6781)
  t701 = extract<15:8>(v6781)
  t702 = (0x74 & ((((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)) | ((v5064 == 0) ? 0x1 : 0x0)))
  t703 = zext<?>(v7060)
  t704 = extract<63:56>(v7062)
  t705 = extract<55:48>(v7062)
  t706 = extract<47:40>(v7062)
  t707 = extract<39:32>(v7062)
  t708 = extract<31:24>(v7061)
  t709 = extract<23:16>(v7061)
  t710 = extract<15:8>(v7061)
  t711 = extract<63:56>(v7086)
  t712 = extract<55:48>(v7086)
  t713 = extract<47:40>(v7086)
  t714 = extract<39:32>(v7086)
  t715 = extract<31:24>(v7086)
  t716 = extract<23:16>(v7086)
  t717 = extract<15:8>(v7086)
  t718 = extract<63:56>(v7121)
  t719 = extract<55:48>(v7121)
  t720 = extract<47:40>(v7121)
  t721 = extract<39:32>(v7121)
  t722 = extract<31:24>(v7121)
  t723 = extract<23:16>(v7121)
  t724 = extract<15:8>(v7121)
  t725 = extract<63:56>(v7176)
  t726 = extract<55:48>(v7176)
  t727 = extract<47:40>(v7176)
  t728 = extract<39:32>(v7176)
  t729 = extract<31:24>(v7176)
  t730 = extract<23:16>(v7176)
  t731 = extract<15:8>(v7176)
  t732 = extract<63:56>(v7200)
  t733 = extract<55:48>(v7200)
  t734 = extract<47:40>(v7200)
  t735 = extract<39:32>(v7200)
  t736 = extract<31:24>(v7200)
  t737 = extract<23:16>(v7200)
  t738 = extract<15:8>(v7200)
  t739 = (((v7350 == 0) ? 0x1 : 0x0) & 0x74)
  t740 = zext<?>(v7381)
  t741 = extract<63:56>(v7396)
  t742 = extract<55:48>(v7396)
  t743 = extract<47:40>(v7396)
  t744 = extract<39:32>(v7396)
  t745 = extract<31:24>(v7396)
  t746 = extract<23:16>(v7396)
  t747 = extract<15:8>(v7396)
  t748 = concat(extract<31:0>((v3922 >> 0x60)), extract<31:0>((v3922 >> 0x40)), extract<31:0>((v3922 >> 0x60)), extract<31:0>((v3922 >> 0x40)))
  t749 = extract<31:0>(v7451)
  t750 = (0x1 | v5958)
  t751 = extract<63:56>(v7533)
  t752 = extract<55:48>(v7533)
  t753 = extract<47:40>(v7533)
  t754 = extract<39:32>(v7533)
  t755 = extract<31:24>(v7533)
  t756 = extract<23:16>(v7533)
  t757 = extract<15:8>(v7533)
  t758 = extract<63:56>(v7552)
  t759 = extract<55:48>(v7552)
  t760 = extract<47:40>(v7552)
  t761 = extract<39:32>(v7552)
  t762 = extract<31:24>(v7552)
  t763 = extract<23:16>(v7552)
  t764 = extract<15:8>(v7552)
  t765 = (extract<31:0>(v3146) * 0xe16e0673)
  t766 = extract<63:56>(v7771)
  t767 = extract<55:48>(v7771)
  t768 = extract<47:40>(v7771)
  t769 = extract<39:32>(v7771)
  t770 = extract<31:24>(v7771)
  t771 = extract<23:16>(v7771)
  t772 = extract<15:8>(v7771)
  t773 = extract<63:56>(v7813)
  t774 = extract<55:48>(v7813)
  t775 = extract<47:40>(v7813)
  t776 = extract<39:32>(v7813)
  t777 = extract<31:24>(v7813)
  t778 = extract<23:16>(v7813)
  t779 = extract<15:8>(v7813)
  t780 = extract<63:56>(v7872)
  t781 = extract<55:48>(v7872)
  t782 = extract<47:40>(v7872)
  t783 = extract<39:32>(v7872)
  t784 = extract<31:24>(v7872)
  t785 = extract<23:16>(v7872)
  t786 = extract<15:8>(v7872)
  t787 = extract<63:56>(v8035)
  t788 = extract<55:48>(v8035)
  t789 = extract<47:40>(v8035)
  t790 = extract<39:32>(v8035)
  t791 = extract<31:24>(v8035)
  t792 = extract<23:16>(v8035)
  t793 = extract<15:8>(v8035)
  t794 = extract<63:56>(v6952)
  t795 = extract<55:48>(v6952)
  t796 = extract<47:40>(v6952)
  t797 = extract<39:32>(v6952)
  t798 = extract<31:24>(v6952)
  t799 = extract<23:16>(v6952)
  t800 = extract<15:8>(v6952)
  t801 = extract<63:56>(v8059)
  t802 = extract<55:48>(v8059)
  t803 = extract<47:40>(v8059)
  t804 = extract<39:32>(v8059)
  t805 = extract<31:24>(v8059)
  t806 = extract<23:16>(v8059)
  t807 = extract<15:8>(v8059)
  t808 = extract<63:56>(v8072)
  t809 = extract<55:48>(v8072)
  t810 = extract<47:40>(v8072)
  t811 = extract<39:32>(v8072)
  t812 = extract<31:24>(v8072)
  t813 = extract<23:16>(v8072)
  t814 = extract<15:8>(v8072)
  t815 = extract<63:56>(v8085)
  t816 = extract<55:48>(v8085)
  t817 = extract<47:40>(v8085)
  t818 = extract<39:32>(v8085)
  t819 = extract<31:24>(v8085)
  t820 = extract<23:16>(v8085)
  t821 = extract<15:8>(v8085)
  t822 = extract<63:56>(v7310)
  t823 = extract<55:48>(v7310)
  t824 = extract<47:40>(v7310)
  t825 = extract<39:32>(v7310)
  t826 = extract<31:24>(v7310)
  t827 = extract<23:16>(v7310)
  t828 = extract<15:8>(v7310)
  t829 = extract<63:56>(v8109)
  t830 = extract<55:48>(v8109)
  t831 = extract<47:40>(v8109)
  t832 = extract<39:32>(v8109)
  t833 = extract<31:24>(v8109)
  t834 = extract<23:16>(v8109)
  t835 = extract<15:8>(v8109)
  t836 = extract<63:56>(v8122)
  t837 = extract<55:48>(v8122)
  t838 = extract<47:40>(v8122)
  t839 = extract<39:32>(v8122)
  t840 = extract<31:24>(v8122)
  t841 = extract<23:16>(v8122)
  t842 = extract<15:8>(v8122)
  t843 = extract<63:56>(v8135)
  t844 = extract<55:48>(v8135)
  t845 = extract<47:40>(v8135)
  t846 = extract<39:32>(v8135)
  t847 = extract<31:24>(v8135)
  t848 = extract<23:16>(v8135)
  t849 = extract<15:8>(v8135)
  t850 = extract<63:56>(v7587)
  t851 = extract<55:48>(v7587)
  t852 = extract<47:40>(v7587)
  t853 = extract<39:32>(v7587)
  t854 = extract<31:24>(v7587)
  t855 = extract<23:16>(v7587)
  t856 = extract<15:8>(v7587)
  t857 = extract<63:56>(v7747)
  t858 = extract<55:48>(v7747)
  t859 = extract<47:40>(v7747)
  t860 = extract<39:32>(v7747)
  t861 = extract<31:24>(v7747)
  t862 = extract<23:16>(v7747)
  t863 = extract<15:8>(v7747)
  t864 = extract<63:56>(v8170)
  t865 = extract<55:48>(v8170)
  t866 = extract<47:40>(v8170)
  t867 = extract<39:32>(v8170)
  t868 = extract<31:24>(v8170)
  t869 = extract<23:16>(v8170)
  t870 = extract<15:8>(v8170)
  t871 = extract<63:56>(v8183)
  t872 = extract<55:48>(v8183)
  t873 = extract<47:40>(v8183)
  t874 = extract<39:32>(v8183)
  t875 = extract<31:24>(v8183)
  t876 = extract<23:16>(v8183)
  t877 = extract<15:8>(v8183)
  t878 = extract<63:56>(v7848)
  t879 = extract<55:48>(v7848)
  t880 = extract<47:40>(v7848)
  t881 = extract<39:32>(v7848)
  t882 = extract<31:24>(v7848)
  t883 = extract<23:16>(v7848)
  t884 = extract<15:8>(v7848)
  t885 = extract<63:56>(v8207)
  t886 = extract<55:48>(v8207)
  t887 = extract<47:40>(v8207)
  t888 = extract<39:32>(v8207)
  t889 = extract<31:24>(v8207)
  t890 = extract<23:16>(v8207)
  t891 = extract<15:8>(v8207)
  t892 = extract<63:56>(v8310)
  t893 = extract<55:48>(v8310)
  t894 = extract<47:40>(v8310)
  t895 = extract<39:32>(v8310)
  t896 = extract<31:24>(v8310)
  t897 = extract<23:16>(v8310)
  t898 = extract<15:8>(v8310)
  t899 = extract<63:56>(v8350)
  t900 = extract<55:48>(v8350)
  t901 = extract<47:40>(v8350)
  t902 = extract<39:32>(v8350)
  t903 = extract<31:24>(v8350)
  t904 = extract<23:16>(v8350)
  t905 = extract<15:8>(v8350)
  t906 = extract<63:56>(v8577)
  t907 = extract<55:48>(v8577)
  t908 = extract<47:40>(v8577)
  t909 = extract<39:32>(v8577)
  t910 = extract<31:24>(v8577)
  t911 = extract<23:16>(v8577)
  t912 = extract<15:8>(v8577)
  t913 = extract<63:56>(v8672)
  t914 = extract<55:48>(v8672)
  t915 = extract<47:40>(v8672)
  t916 = extract<39:32>(v8672)
  t917 = extract<31:24>(v8672)
  t918 = extract<23:16>(v8672)
  t919 = extract<15:8>(v8672)
  t920 = extract<63:56>(v8701)
  t921 = extract<55:48>(v8701)
  t922 = extract<47:40>(v8701)
  t923 = extract<39:32>(v8701)
  t924 = extract<31:24>(v8701)
  t925 = extract<23:16>(v8701)
  t926 = extract<15:8>(v8701)
  t927 = extract<63:56>(v8756)
  t928 = extract<55:48>(v8756)
  t929 = extract<47:40>(v8756)
  t930 = extract<39:32>(v8756)
  t931 = extract<31:24>(v8756)
  t932 = extract<23:16>(v8756)
  t933 = extract<15:8>(v8756)
  t934 = concat(v8138, v8139, v8140, v8141, v8142, v8143, v8144, v8145, v8125, v8126, v8127, v8128, v8129, v8130, v8131, v8132)
  t935 = extract<63:56>(v8983)
  t936 = extract<55:48>(v8983)
  t937 = extract<47:40>(v8983)
  t938 = extract<39:32>(v8983)
  t939 = extract<31:24>(v8983)
  t940 = extract<23:16>(v8983)
  t941 = extract<15:8>(v8983)
  t942 = extract<63:56>(v9014)
  t943 = extract<55:48>(v9014)
  t944 = extract<47:40>(v9014)
  t945 = extract<39:32>(v9014)
  t946 = extract<31:24>(v9014)
  t947 = extract<23:16>(v9014)
  t948 = extract<15:8>(v9014)
  t949 = extract<7:0>(v9155)
  t950 = (0x2 * extract<7:0>(v9155))
  t951 = (0x3 * extract<7:0>(v9155))
  t952 = (0x4 * extract<7:0>(v9155))
  t953 = (0x5 * extract<7:0>(v9155))
  t954 = (0x6 * extract<7:0>(v9155))
  t955 = (0x7 * extract<7:0>(v9155))
  t956 = (0x8 * extract<7:0>(v9155))
  t957 = (0x9 * extract<7:0>(v9155))
  t958 = (0xa * extract<7:0>(v9155))
  t959 = (0xb * extract<7:0>(v9155))
  t960 = (0xc * extract<7:0>(v9155))
  t961 = (0xd * extract<7:0>(v9155))
  t962 = (0xe * extract<7:0>(v9155))
  t963 = (0xf * extract<7:0>(v9155))
  t964 = (0x10 * extract<7:0>(v9155))
  t965 = (0x11 * extract<7:0>(v9155))
  t966 = (0x12 * extract<7:0>(v9155))
  t967 = (0x13 * extract<7:0>(v9155))
  t968 = (0x14 * extract<7:0>(v9155))
  t969 = (0x15 * extract<7:0>(v9155))
  t970 = (0x16 * extract<7:0>(v9155))
  t971 = (0x17 * extract<7:0>(v9155))
  t972 = (0x18 * extract<7:0>(v9155))
  t973 = (0x19 * extract<7:0>(v9155))
  t974 = (0x1a * extract<7:0>(v9155))
  t975 = (0x1b * extract<7:0>(v9155))
  t976 = (0x1c * extract<7:0>(v9155))
  t977 = (0x1d * extract<7:0>(v9155))
  t978 = (0x1e * extract<7:0>(v9155))
  t979 = (0x1f * extract<7:0>(v9155))
  t980 = (0x20 * extract<7:0>(v9155))
  t981 = (0x21 * extract<7:0>(v9155))
  t982 = (0x22 * extract<7:0>(v9155))
  t983 = (0x23 * extract<7:0>(v9155))
  t984 = (0x24 * extract<7:0>(v9155))
  t985 = (0x25 * extract<7:0>(v9155))
  t986 = (0x26 * extract<7:0>(v9155))
  t987 = (0x27 * extract<7:0>(v9155))
  t988 = (0x28 * extract<7:0>(v9155))
  t989 = (0x29 * extract<7:0>(v9155))
  t990 = (0x2a * extract<7:0>(v9155))
  t991 = (0x2b * extract<7:0>(v9155))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426504d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141319800: mov rbp, rsp
    rbp = v2770;

    // 0x14131980a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141319815: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14131982a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141319832: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141319851: mov rax, rdx
    rax = v2846;

    // 0x141319854: mov r15, rdx
    r15 = v2846;

    // 0x141319878: setb r14b
    r14 = t1;

    // 0x141319893: mov rax, rdi
    rax = v2920;

    // 0x1413198bb: mov rdx, r9
    rdx = v2833;

    // 0x1413198be: setb bl
    rbx = t2;

    // 0x1413198c4: or bl, al
    rbx = t3;

    // 0x1413198c9: imul rsi, rax
    rsi = v2879;

    // 0x1413198cd: mov rbx, rax
    rbx = v2979;

    // 0x1413198da: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1413198ef: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413198fb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141319928: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141319937: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141319943: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141319952: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14131995e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14131996d: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141319979: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141319988: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141319997: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x1413199b7: mov rdi, r15
    rdi = v2856;

    // 0x1413199ca: imul r9, rbx
    r9 = v3229;

    // 0x141319a07: mov rdi, r8
    rdi = v2831;

    // 0x141319a50: add r10, rdi
    r10 = t4;

    // 0x141319a6c: mov r13, r10
    r13 = v3406;

    // 0x141319a8a: mov ebx, r14d
    rbx = t5;

    // 0x141319a8d: or bl, r15b
    rbx = t6;

    // 0x141319a94: imul r10, r9
    r10 = v3326;

    // 0x141319aa8: imul r10, rsi
    r10 = t7;

    // 0x141319aeb: mov rbx, r11
    rbx = v2952;

    // 0x141319af2: imul rcx, r11
    rcx = v3532;

    // 0x141319b1d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2920;

    // 0x141319b21: imul r10, rsi
    r10 = v3596;

    // 0x141319b4b: imul r9, r15
    r9 = v3637;

    // 0x141319b84: imul rdi, rbx
    rdi = v3714;

    // 0x141319bc4: imul rbx, rsi
    rbx = v3761;

    // 0x141319beb: imul r10, r15
    r10 = v3808;

    // 0x141319bef: add r9, r10
    r9 = v3842;

    // 0x141319c0d: mov rax, qword ptr [rbp - 0x10]
    rax = v2846;

    // 0x141319c11: mov rdi, rax
    rdi = v3876;

    // 0x141319c24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2979;

    // 0x141319c28: imul r9, rsi
    r9 = v3890;

    // 0x141319c3c: movdqu xmm0, xmmword ptr [rdi + rcx]
    zmm0 = t8;

    // 0x141319c4e: mov rcx, rax
    rcx = v3876;

    // 0x141319c61: imul rdi, rsi
    rdi = v3946;

    // 0x141319c78: mov rcx, rax
    rcx = v3876;

    // 0x141319c8b: imul rdi, rsi
    rdi = v3995;

    // 0x141319ca2: mov rcx, rax
    rcx = v3876;

    // 0x141319cb5: imul rdi, rsi
    rdi = v4044;

    // 0x141319cd0: mov rcx, rax
    rcx = v3876;

    // 0x141319ce3: imul rdi, rsi
    rdi = v4104;

    // 0x141319cfa: mov rcx, rax
    rcx = v3876;

    // 0x141319d0d: imul rdi, rsi
    rdi = v4153;

    // 0x141319d21: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3029;

    // 0x141319d25: mov rbx, rdx
    rbx = v4183;

    // 0x141319d28: xor rbx, r10
    rbx = t9;

    // 0x141319d2b: imul rbx, r10
    rbx = t10;

    // 0x141319d2f: mov rcx, rbx
    rcx = v4194;

    // 0x141319d32: shr rcx, 0x3c
    rcx = t11;

    // 0x141319d36: mov rdi, rbx
    rdi = v4194;

    // 0x141319d39: shr rdi, 0x20
    rdi = t12;

    // 0x141319d3d: shr rdi, cl
    rdi = t13;

    // 0x141319d51: mov rax, rdx
    rax = v4183;

    // 0x141319d54: xor rax, r12
    rax = t14;

    // 0x141319d57: imul rax, r12
    rax = t15;

    // 0x141319d5b: mov rcx, rax
    rcx = v4245;

    // 0x141319d5e: shr rcx, 0x3c
    rcx = t16;

    // 0x141319d62: mov rsi, rax
    rsi = v4245;

    // 0x141319d65: shr rsi, 0x20
    rsi = t17;

    // 0x141319d69: shr rsi, cl
    rsi = t18;

    // 0x141319d6c: xor rdi, rbx
    rdi = t19;

    // 0x141319d6f: imul rdi, r10
    rdi = t20;

    // 0x141319d73: xor rsi, rax
    rsi = t21;

    // 0x141319d76: imul rsi, r12
    rsi = t22;

    // 0x141319d7a: xor rsi, rdi
    rsi = t23;

    // 0x141319d87: xor rax, rsi
    rax = t24;

    // 0x141319d94: mov r10, rdx
    r10 = v4183;

    // 0x141319d97: xor r10, rsi
    r10 = t25;

    // 0x141319d9a: imul r10, rsi
    r10 = t26;

    // 0x141319d9e: mov rcx, r10
    rcx = v4323;

    // 0x141319da1: shr rcx, 0x3c
    rcx = t27;

    // 0x141319da5: mov rbx, r10
    rbx = v4323;

    // 0x141319da8: shr rbx, 0x20
    rbx = t28;

    // 0x141319dac: shr rbx, cl
    rbx = t29;

    // 0x141319daf: xor rbx, r10
    rbx = t30;

    // 0x141319db2: imul rbx, rsi
    rbx = t31;

    // 0x141319db6: xor rbx, rdi
    rbx = t32;

    // 0x141319dc3: xor rcx, rbx
    rcx = t33;

    // 0x141319dc8: or rcx, rax
    rcx = t34;

    // 0x141319dcb: sete bl
    rbx = t35;

    // 0x141319dd8: xor rdx, rax
    rdx = t36;

    // 0x141319ddb: imul rdx, rax
    rdx = t37;

    // 0x141319ddf: mov rcx, rdx
    rcx = v4404;

    // 0x141319de2: shr rcx, 0x3c
    rcx = t38;

    // 0x141319de6: mov r10, rdx
    r10 = v4404;

    // 0x141319de9: shr r10, 0x20
    r10 = t39;

    // 0x141319ded: shr r10, cl
    r10 = t40;

    // 0x141319df0: xor r10, rdx
    r10 = t41;

    // 0x141319df3: imul r10, rax
    r10 = t42;

    // 0x141319df7: xor r10, rdi
    r10 = t43;

    // 0x141319e14: mov rax, qword ptr [rax + r9]
    rax = v3476;

    // 0x141319e29: mov rax, qword ptr [rax + r11]
    rax = v3476;

    // 0x141319e3e: mov rax, qword ptr [rax + r14]
    rax = v3476;

    // 0x141319e49: sete r12b
    r12 = t44;

    // 0x141319e4d: and r12d, ebx
    r12 = t45;

    // 0x141319e5a: mov rbx, qword ptr [rax + r15]
    rbx = v3476;

    // 0x141319e68: mov rax, qword ptr [rax + r13]
    rax = v3476;

    // 0x141319e7d: mov r15, qword ptr [rbp - 0x58]
    r15 = v2964;

    // 0x141319e84: mov r9, qword ptr [rbp - 0x10]
    r9 = v2846;

    // 0x141319e88: mov rcx, r9
    rcx = v4553;

    // 0x141319e9b: mov r10, qword ptr [rbp - 0x20]
    r10 = v2979;

    // 0x141319e9f: imul rsi, r10
    rsi = v4567;

    // 0x141319ea3: mov rdx, r8
    rdx = v2831;

    // 0x141319eb6: mov rax, qword ptr [rcx + rax]
    rax = v3476;

    // 0x141319ece: mov rcx, r9
    rcx = v4553;

    // 0x141319ed1: mov r8, r9
    r8 = v4553;

    // 0x141319ee4: imul rsi, r10
    rsi = v4637;

    // 0x141319eff: mov rax, qword ptr [rcx + rax]
    rax = v3476;

    // 0x141319f17: mov rcx, r8
    rcx = v4625;

    // 0x141319f2a: imul rax, r10
    rax = v4712;

    // 0x141319f34: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3029;

    // 0x141319f38: mov r13, qword ptr [rbp - 0x40]
    r13 = v3364;

    // 0x141319f3c: lea r14, [rsi + r13]
    r14 = t46;

    // 0x141319f51: xor rsi, rax
    rsi = t47;

    // 0x141319f54: imul rsi, rax
    rsi = t48;

    // 0x141319f58: mov rcx, rsi
    rcx = v4766;

    // 0x141319f5b: shr rcx, 0x3c
    rcx = t49;

    // 0x141319f5f: mov rdx, rsi
    rdx = v4766;

    // 0x141319f62: shr rdx, 0x20
    rdx = t50;

    // 0x141319f66: shr rdx, cl
    rdx = t51;

    // 0x141319f73: mov r11, qword ptr [rcx + r9]
    r11 = v3476;

    // 0x141319f77: xor rdx, rsi
    rdx = t52;

    // 0x141319f7a: imul rdx, rax
    rdx = t53;

    // 0x141319f7e: xor rdx, rdi
    rdx = t54;

    // 0x141319f81: mov r10, rdx
    r10 = v4810;

    // 0x141319f92: mov rdi, r11
    rdi = v4797;

    // 0x141319f95: xor rdi, rdx
    rdi = t55;

    // 0x141319f98: imul rdi, rdx
    rdi = t56;

    // 0x141319f9c: mov rcx, rdi
    rcx = v4841;

    // 0x141319f9f: shr rcx, 0x3c
    rcx = t57;

    // 0x141319fa3: mov rsi, rdi
    rsi = v4841;

    // 0x141319fa6: shr rsi, 0x20
    rsi = t58;

    // 0x141319faa: shr rsi, cl
    rsi = t59;

    // 0x141319fb7: mov r8, r11
    r8 = v4797;

    // 0x141319fba: xor r8, rax
    r8 = t60;

    // 0x141319fbd: imul r8, rax
    r8 = t61;

    // 0x141319fc1: mov rcx, r8
    rcx = v4881;

    // 0x141319fc4: shr rcx, 0x3c
    rcx = t62;

    // 0x141319fc8: mov r9, r8
    r9 = v4881;

    // 0x141319fcb: shr r9, 0x20
    r9 = t63;

    // 0x141319fcf: shr r9, cl
    r9 = t64;

    // 0x141319fd2: xor rsi, rdi
    rsi = t65;

    // 0x141319fd5: imul rsi, rdx
    rsi = t66;

    // 0x141319fd9: xor r9, r8
    r9 = t67;

    // 0x141319fdc: imul r9, rax
    r9 = t68;

    // 0x141319fe7: mov rcx, r12
    rcx = v4516;

    // 0x141319fea: imul rcx, r14
    rcx = t69;

    // 0x141319ff5: mov rax, r13
    rax = v4742;

    // 0x141319ff8: sub rax, rcx
    rax = t70;

    // 0x141319fff: add rbx, rax
    rbx = t71;

    // 0x14131a013: add r8, r10
    r8 = t72;

    // 0x14131a016: imul r8, r12
    r8 = t73;

    // 0x14131a01d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2952;

    // 0x14131a031: sub rdi, r8
    rdi = t74;

    // 0x14131a034: imul rdi, rax
    rdi = v5038;

    // 0x14131a038: xor r9, rsi
    r9 = t75;

    // 0x14131a045: xor rax, r9
    rax = t76;

    // 0x14131a056: mov r9, r11
    r9 = v4797;

    // 0x14131a059: xor r9, rdx
    r9 = t77;

    // 0x14131a05c: imul r9, rdx
    r9 = t78;

    // 0x14131a060: mov rcx, r9
    rcx = v5081;

    // 0x14131a063: shr rcx, 0x3c
    rcx = t79;

    // 0x14131a067: mov r10, r9
    r10 = v5081;

    // 0x14131a06a: shr r10, 0x20
    r10 = t80;

    // 0x14131a06e: shr r10, cl
    r10 = t81;

    // 0x14131a071: xor r10, r9
    r10 = t82;

    // 0x14131a074: imul r10, rdx
    r10 = t83;

    // 0x14131a078: xor r10, rsi
    r10 = t84;

    // 0x14131a085: xor rcx, r10
    rcx = t85;

    // 0x14131a08c: or rcx, rax
    rcx = t86;

    // 0x14131a08f: sete al
    rax = t87;

    // 0x14131a09c: mov r9, r11
    r9 = v4797;

    // 0x14131a0a6: xor r9, rdx
    r9 = t88;

    // 0x14131a0a9: imul r9, rdx
    r9 = t89;

    // 0x14131a0ad: mov rcx, r9
    rcx = v5172;

    // 0x14131a0b0: shr rcx, 0x3c
    rcx = t90;

    // 0x14131a0b4: mov r10, r9
    r10 = v5172;

    // 0x14131a0b7: shr r10, 0x20
    r10 = t91;

    // 0x14131a0bb: shr r10, cl
    r10 = t92;

    // 0x14131a0be: xor r10, r9
    r10 = t93;

    // 0x14131a0c1: imul r10, rdx
    r10 = t94;

    // 0x14131a0c5: mov rdx, rbx
    rdx = v5016;

    // 0x14131a0c8: and dl, al
    rdx = t95;

    // 0x14131a0ca: xor r10, rsi
    r10 = t96;

    // 0x14131a0df: sete cl
    rcx = t97;

    // 0x14131a0e2: movzx eax, dl
    rax = t98;

    // 0x14131a0e9: and ecx, eax
    rcx = t99;

    // 0x14131a0eb: mov r10, rcx
    r10 = v5251;

    // 0x14131a0ff: mov rdx, r11
    rdx = v4797;

    // 0x14131a102: xor rdx, rax
    rdx = t100;

    // 0x14131a105: imul rdx, rax
    rdx = t101;

    // 0x14131a109: mov rcx, rdx
    rcx = v5282;

    // 0x14131a10c: shr rcx, 0x3c
    rcx = t102;

    // 0x14131a110: mov r9, rdx
    r9 = v5282;

    // 0x14131a113: shr r9, 0x20
    r9 = t103;

    // 0x14131a117: shr r9, cl
    r9 = t104;

    // 0x14131a11a: xor r9, rdx
    r9 = t105;

    // 0x14131a11d: imul r9, rax
    r9 = t106;

    // 0x14131a121: xor r9, rsi
    r9 = t107;

    // 0x14131a12b: add rdi, r8
    rdi = t108;

    // 0x14131a12e: mov rax, r9
    rax = v5322;

    // 0x14131a131: sub rax, rdi
    rax = t109;

    // 0x14131a13e: add rsi, rax
    rsi = t110;

    // 0x14131a14b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2805;

    // 0x14131a14f: mov r8, r9
    r8 = v5370;

    // 0x14131a152: xor r8, rax
    r8 = t111;

    // 0x14131a155: imul r8, rax
    r8 = t112;

    // 0x14131a159: mov rcx, r8
    rcx = v5381;

    // 0x14131a15c: shr rcx, 0x3c
    rcx = t113;

    // 0x14131a160: mov rdx, r8
    rdx = v5381;

    // 0x14131a163: shr rdx, 0x20
    rdx = t114;

    // 0x14131a167: shr rdx, cl
    rdx = t115;

    // 0x14131a16a: imul rsi, r10
    rsi = t116;

    // 0x14131a16e: add rsi, rdi
    rsi = t117;

    // 0x14131a171: xor rdx, r8
    rdx = t118;

    // 0x14131a174: imul rdx, rax
    rdx = t119;

    // 0x14131a182: mov r8, r9
    r8 = v5370;

    // 0x14131a185: xor r8, rdi
    r8 = t120;

    // 0x14131a188: imul r8, rdi
    r8 = t121;

    // 0x14131a18c: mov rcx, r8
    rcx = v5444;

    // 0x14131a18f: shr rcx, 0x3c
    rcx = t122;

    // 0x14131a193: mov rax, r8
    rax = v5444;

    // 0x14131a196: shr rax, 0x20
    rax = t123;

    // 0x14131a19a: shr rax, cl
    rax = t124;

    // 0x14131a19d: xor rax, r8
    rax = t125;

    // 0x14131a1a0: imul rax, rdi
    rax = t126;

    // 0x14131a1a4: xor rdx, rax
    rdx = t127;

    // 0x14131a1b1: mov r11, r9
    r11 = v5370;

    // 0x14131a1b4: xor r9, r8
    r9 = t128;

    // 0x14131a1b7: imul r9, r8
    r9 = t129;

    // 0x14131a1bb: mov rcx, r9
    rcx = v5502;

    // 0x14131a1be: shr rcx, 0x3c
    rcx = t130;

    // 0x14131a1c2: mov rdi, r9
    rdi = v5502;

    // 0x14131a1c5: shr rdi, 0x20
    rdi = t131;

    // 0x14131a1c9: shr rdi, cl
    rdi = t132;

    // 0x14131a1d6: xor rcx, rdx
    rcx = t133;

    // 0x14131a1d9: mov r10, rcx
    r10 = v5533;

    // 0x14131a1e3: xor rdi, r9
    rdi = t134;

    // 0x14131a1e6: imul rdi, r8
    rdi = t135;

    // 0x14131a1ea: xor rdi, rax
    rdi = t136;

    // 0x14131a1f7: mov r8, r11
    r8 = v5493;

    // 0x14131a1fa: mov r13, r11
    r13 = v5493;

    // 0x14131a1fd: xor r8, rdx
    r8 = t137;

    // 0x14131a200: imul r8, rdx
    r8 = t138;

    // 0x14131a204: mov rcx, r8
    rcx = v5584;

    // 0x14131a207: shr rcx, 0x3c
    rcx = t139;

    // 0x14131a20b: mov r9, r8
    r9 = v5584;

    // 0x14131a20e: shr r9, 0x20
    r9 = t140;

    // 0x14131a212: shr r9, cl
    r9 = t141;

    // 0x14131a21f: xor rcx, rdi
    rcx = t142;

    // 0x14131a222: mov r11, rcx
    r11 = v5615;

    // 0x14131a22c: xor r9, r8
    r9 = t143;

    // 0x14131a22f: imul r9, rdx
    r9 = t144;

    // 0x14131a233: xor r9, rax
    r9 = t145;

    // 0x14131a240: xor rcx, r9
    rcx = t146;

    // 0x14131a243: mov r8, rcx
    r8 = v5655;

    // 0x14131a24d: mov rdx, r15
    rdx = v4544;

    // 0x14131a25a: mov r12, r15
    r12 = v4544;

    // 0x14131a25d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2920;

    // 0x14131a26d: sub rdi, rsi
    rdi = t147;

    // 0x14131a27a: imul rdi, rcx
    rdi = v5705;

    // 0x14131a27e: mov rcx, r11
    rcx = v5622;

    // 0x14131a281: or rcx, r10
    rcx = t148;

    // 0x14131a287: or rcx, r8
    rcx = t149;

    // 0x14131a28a: sete r14b
    r14 = t150;

    // 0x14131a298: mov r8, r13
    r8 = v5575;

    // 0x14131a29b: xor r8, rdx
    r8 = t151;

    // 0x14131a29e: imul r8, rdx
    r8 = t152;

    // 0x14131a2a2: mov rcx, r8
    rcx = v5766;

    // 0x14131a2a5: shr rcx, 0x3c
    rcx = t153;

    // 0x14131a2a9: mov r9, r8
    r9 = v5766;

    // 0x14131a2ac: shr r9, 0x20
    r9 = t154;

    // 0x14131a2b0: shr r9, cl
    r9 = t155;

    // 0x14131a2b3: xor r9, r8
    r9 = t156;

    // 0x14131a2b6: imul r9, rdx
    r9 = t157;

    // 0x14131a2ba: xor r9, rax
    r9 = t158;

    // 0x14131a2c4: mov rax, r9
    rax = v5806;

    // 0x14131a2c7: sub rax, rsi
    rax = t159;

    // 0x14131a2ca: sub rax, rdi
    rax = t160;

    // 0x14131a2d7: mov r11, qword ptr [rbp - 0x88]
    r11 = v2818;

    // 0x14131a2de: mov r10, r11
    r10 = v5844;

    // 0x14131a2e8: mov rcx, r10
    rcx = v5855;

    // 0x14131a2ef: mov r9, r10
    r9 = v5855;

    // 0x14131a303: add r8, rax
    r8 = t161;

    // 0x14131a317: mov rdx, r11
    rdx = v5844;

    // 0x14131a31a: mov r15, r11
    r15 = v5844;

    // 0x14131a324: mov rcx, rdx
    rcx = v5918;

    // 0x14131a32b: mov r10, rdx
    r10 = v5918;

    // 0x14131a33c: and r14d, ebx
    r14 = t162;

    // 0x14131a343: imul r8, r14
    r8 = t163;

    // 0x14131a34a: mov r12, qword ptr [rbp - 0x50]
    r12 = v3440;

    // 0x14131a351: lea r11, [rdi + r8]
    r11 = t164;

    // 0x14131a355: add r11, rsi
    r11 = t165;

    // 0x14131a362: sub r14, r11
    r14 = t166;

    // 0x14131a36c: imul r14, rax
    r14 = v6004;

    // 0x14131a38e: mov rdx, r15
    rdx = v5909;

    // 0x14131a398: mov rcx, rdx
    rcx = v6061;

    // 0x14131a39f: mov r10, rdx
    r10 = v6061;

    // 0x14131a3c0: sete r13b
    r13 = t167;

    // 0x14131a3d2: mov rdx, r15
    rdx = v5909;

    // 0x14131a3dc: mov rcx, rdx
    rcx = v6135;

    // 0x14131a3e3: mov r10, rdx
    r10 = v6135;

    // 0x14131a414: mov rdx, r15
    rdx = v5909;

    // 0x14131a41e: mov rcx, rdx
    rcx = v6209;

    // 0x14131a425: mov r10, rdx
    r10 = v6209;

    // 0x14131a439: sub r10, rsi
    r10 = t168;

    // 0x14131a43c: sub r10, rdi
    r10 = t169;

    // 0x14131a43f: sub r10, r8
    r10 = t170;

    // 0x14131a442: sub r10, r14
    r10 = t171;

    // 0x14131a44f: add rax, r10
    rax = t172;

    // 0x14131a452: add r11, qword ptr [rbp - 0xa8]
    r11 = t173;

    // 0x14131a459: add r11, r14
    r11 = t174;

    // 0x14131a466: add rdx, r11
    rdx = t175;

    // 0x14131a469: mov ecx, r13d
    rcx = t176;

    // 0x14131a46c: and cl, byte ptr [rbp - 1]
    rcx = t177;

    // 0x14131a46f: and cl, bl
    rcx = t177;

    // 0x14131a47f: add rdx, rax
    rdx = v6316;

    // 0x14131a48e: mov r9, qword ptr [rbp - 0x48]
    r9 = v3120;

    // 0x14131a492: mov rsi, r9
    rsi = v6386;

    // 0x14131a495: and rsi, rax
    rsi = t178;

    // 0x14131a498: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3094;

    // 0x14131a49c: mov r13, rdx
    r13 = v6397;

    // 0x14131a4a2: mov rdi, rdx
    rdi = v6397;

    // 0x14131a4a5: mov r11, rdx
    r11 = v6397;

    // 0x14131a4af: shr r9, 0x1a
    r9 = t179;

    // 0x14131a4b3: and r9, rax
    r9 = t180;

    // 0x14131a4be: mov r14, rsi
    r14 = v6390;

    // 0x14131a4c9: mov r8, r14
    r8 = v6457;

    // 0x14131a4d0: mov rcx, r9
    rcx = v6433;

    // 0x14131a4d7: mov r10, rcx
    r10 = v6472;

    // 0x14131a4de: add r10, rsi
    r10 = v6453;

    // 0x14131a4e1: mov r12, r10
    r12 = v6485;

    // 0x14131a4e4: add r10, r8
    r10 = v6463;

    // 0x14131a4f0: add rbx, rbx
    rbx = v6505;

    // 0x14131a4fd: add r8, r10
    r8 = v6520;

    // 0x14131a500: mov r15, r8
    r15 = v6522;

    // 0x14131a503: sub r8, rbx
    r8 = v6522;

    // 0x14131a50a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3120;

    // 0x14131a50e: shr rdx, 0x34
    rdx = t181;

    // 0x14131a536: mov rbx, rdi
    rbx = v6566;

    // 0x14131a58b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5251;

    // 0x14131a592: mov rcx, r15
    rcx = v6775;

    // 0x14131a595: mov r12, qword ptr [rbp - 0x80]
    r12 = v5018;

    // 0x14131a599: or rcx, r12
    rcx = t182;

    // 0x14131a5a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x14131a5a4: sub rsi, rbx
    rsi = t183;

    // 0x14131a5a7: imul rcx, rsi
    rcx = t184;

    // 0x14131a5b9: lea rax, [rbx + rcx]
    rax = t185;

    // 0x14131a5bd: sub rdx, rax
    rdx = t186;

    // 0x14131a5ca: add r13, rdx
    r13 = t187;

    // 0x14131a5cd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5713;

    // 0x14131a5d4: imul r13, rdi
    r13 = v6834;

    // 0x14131a5d8: add rcx, r13
    rcx = t188;

    // 0x14131a5db: sub rsi, rcx
    rsi = t189;

    // 0x14131a5de: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3014;

    // 0x14131a5e5: mov rcx, rdx
    rcx = v6864;

    // 0x14131a5e8: sub rcx, rax
    rcx = t190;

    // 0x14131a5eb: sub rcx, r13
    rcx = t191;

    // 0x14131a5ee: add r13, rax
    r13 = t192;

    // 0x14131a5f1: mov rax, rsi
    rax = v6856;

    // 0x14131a5f4: mov r11, qword ptr [rbp - 0x30]
    r11 = v5959;

    // 0x14131a5f8: imul rax, r11
    rax = t193;

    // 0x14131a5fc: sub rcx, rax
    rcx = t194;

    // 0x14131a5ff: sub rsi, rax
    rsi = t195;

    // 0x14131a602: add r13, rax
    r13 = t196;

    // 0x14131a605: mov rax, qword ptr [rbp - 0x10]
    rax = v6012;

    // 0x14131a609: imul rcx, rax
    rcx = v6900;

    // 0x14131a60d: sub rsi, rcx
    rsi = t197;

    // 0x14131a610: add r13, rcx
    r13 = t198;

    // 0x14131a613: mov r8, qword ptr [rbp - 0x18]
    r8 = v6343;

    // 0x14131a61b: add r13, rsi
    r13 = v6938;

    // 0x14131a62f: or rax, rdi
    rax = v6924;

    // 0x14131a635: or r8, r11
    r8 = v6894;

    // 0x14131a638: or r12, r8
    r12 = t199;

    // 0x14131a63b: or r8, rax
    r8 = t200;

    // 0x14131a63e: mov sil, byte ptr [rbp - 5]
    rsi = t201;

    // 0x14131a642: or sil, byte ptr [rbp - 6]
    rsi = t202;

    // 0x14131a649: mov cl, byte ptr [rbp - 7]
    rcx = t203;

    // 0x14131a64c: or cl, al
    rcx = t203;

    // 0x14131a64e: or sil, cl
    rsi = t204;

    // 0x14131a658: and al, sil
    rax = t205;

    // 0x14131a65b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2818;

    // 0x14131a662: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4529;

    // 0x14131a669: sub rsi, rcx
    rsi = t206;

    // 0x14131a66c: movzx eax, al
    rax = t207;

    // 0x14131a673: or r8, rax
    r8 = t208;

    // 0x14131a676: imul rsi, r8
    rsi = t209;

    // 0x14131a67a: add rsi, rcx
    rsi = t210;

    // 0x14131a681: mov rax, rdx
    rax = v6864;

    // 0x14131a684: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4678;

    // 0x14131a68b: sub rax, rcx
    rax = t211;

    // 0x14131a68e: imul rax, r8
    rax = t212;

    // 0x14131a692: add rax, rcx
    rax = t213;

    // 0x14131a69c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4981;

    // 0x14131a6a3: imul rdx, qword ptr [rbp - 0x78]
    rdx = t214;

    // 0x14131a6a8: mov r9, qword ptr [rbp - 0x100]
    r9 = v4945;

    // 0x14131a6af: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4744;

    // 0x14131a6b6: sub rsi, r9
    rsi = t215;

    // 0x14131a6b9: sub rsi, rdx
    rsi = t216;

    // 0x14131a6bf: add rax, qword ptr [rbp - 0x40]
    rax = v4962;

    // 0x14131a6c3: or r12, r15
    r12 = t217;

    // 0x14131a6ca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3383;

    // 0x14131a6d1: imul rcx, r12
    rcx = t218;

    // 0x14131a6d5: add rcx, r10
    rcx = t219;

    // 0x14131a6df: add r10, r9
    r10 = t220;

    // 0x14131a6e2: or r11, rdi
    r11 = t221;

    // 0x14131a6e5: mov rcx, r11
    rcx = v7227;

    // 0x14131a6e8: imul rcx, rsi
    rcx = t222;

    // 0x14131a6ec: sub rax, rcx
    rax = t223;

    // 0x14131a6ef: sub rax, rdx
    rax = t224;

    // 0x14131a6f2: add r10, rdx
    r10 = t225;

    // 0x14131a6f5: sub rsi, rcx
    rsi = t226;

    // 0x14131a6f8: add r10, rcx
    r10 = t227;

    // 0x14131a6fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6012;

    // 0x14131a6ff: imul rax, rcx
    rax = v7248;

    // 0x14131a703: sub rsi, rax
    rsi = t228;

    // 0x14131a706: add r10, rax
    r10 = t229;

    // 0x14131a709: mov rax, rsi
    rax = v7286;

    // 0x14131a70c: mov r9, qword ptr [rbp - 0x18]
    r9 = v6343;

    // 0x14131a714: add r10, rax
    r10 = v7294;

    // 0x14131a717: mov rax, qword ptr [rbp - 0xe0]
    rax = v5655;

    // 0x14131a71e: or rax, qword ptr [rbp - 0xe8]
    rax = t230;

    // 0x14131a725: or r9, rcx
    r9 = v7280;

    // 0x14131a728: mov dl, byte ptr [rbp - 8]
    rdx = t231;

    // 0x14131a731: or rax, qword ptr [rbp - 0xf0]
    rax = t232;

    // 0x14131a738: setne al
    rax = t233;

    // 0x14131a750: or al, dl
    rax = t233;

    // 0x14131a752: and al, sil
    rax = t234;

    // 0x14131a755: movzx eax, al
    rax = t235;

    // 0x14131a758: or rax, r9
    rax = t236;

    // 0x14131a75b: imul rcx, rax
    rcx = t237;

    // 0x14131a75f: add rcx, qword ptr [rbp - 0x170]
    rcx = t238;

    // 0x14131a76a: pshufd xmm1, xmm0, 0xee
    zmm1 = t239;

    // 0x14131a76f: movq rcx, xmm0
    rcx = t240;

    // 0x14131a774: mov r14, qword ptr [rbp - 0x178]
    r14 = v3055;

    // 0x14131a77b: sub r14, rcx
    r14 = t241;

    // 0x14131a77e: movq r12, xmm1
    r12 = t242;

    // 0x14131a783: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3068;

    // 0x14131a78a: sbb rsi, r12
    rsi = t243;

    // 0x14131a78d: mov al, byte ptr [rbp - 2]
    rax = t244;

    // 0x14131a790: and al, byte ptr [rbp - 3]
    rax = t244;

    // 0x14131a793: and al, byte ptr [rbp - 1]
    rax = t244;

    // 0x14131a796: mov edx, eax
    rdx = t245;

    // 0x14131a798: mov rax, qword ptr [rbp - 0x38]
    rax = v2920;

    // 0x14131a79c: mov r15, qword ptr [rbp - 0x50]
    r15 = v3440;

    // 0x14131a7ac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2964;

    // 0x14131a7b4: or edx, dword ptr [rbp - 0x30]
    rdx = t246;

    // 0x14131a7b7: mov rax, qword ptr [rbp - 0x28]
    rax = v7062;

    // 0x14131a7bb: or rax, rdx
    rax = t247;

    // 0x14131a7be: imul rsi, rax
    rsi = t248;

    // 0x14131a7c2: mul r14
    rax = t249;
    rdx = t250;

    // 0x14131a7c5: add rdx, rsi
    rdx = t251;

    // 0x14131a7c8: add rax, rcx
    rax = t252;

    // 0x14131a7cf: adc rdx, r12
    rdx = t253;

    // 0x14131a7e0: imul rax, r8
    rax = t254;

    // 0x14131a7ee: add r14, rax
    r14 = t255;

    // 0x14131a7f1: imul r14, qword ptr [rbp - 0x188]
    r14 = t256;

    // 0x14131a806: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3094;

    // 0x14131a81b: mov r15, rdx
    r15 = v7602;

    // 0x14131a81e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4516;

    // 0x14131a825: imul rdi, rdx
    rdi = t257;

    // 0x14131a829: sub rcx, rdi
    rcx = t258;

    // 0x14131a82c: imul esi, dword ptr [rbp - 0x68], 0xe16e0673
    rsi = t259;

    // 0x14131a833: add rsi, rcx
    rsi = t260;

    // 0x14131a836: mov rax, qword ptr [rbp - 0x168]
    rax = v3728;

    // 0x14131a83d: add rax, rcx
    rax = v7622;

    // 0x14131a840: add rcx, r15
    rcx = t261;

    // 0x14131a843: sub rsi, r12
    rsi = t262;

    // 0x14131a846: imul rsi, qword ptr [rbp - 0x78]
    rsi = t263;

    // 0x14131a84b: sub rax, r12
    rax = t264;

    // 0x14131a84e: sub rax, rsi
    rax = t265;

    // 0x14131a851: imul rax, r11
    rax = t266;

    // 0x14131a855: sub rcx, rsi
    rcx = t267;

    // 0x14131a858: sub rcx, rax
    rcx = t268;

    // 0x14131a85b: imul rcx, r9
    rcx = v7701;

    // 0x14131a85f: add rdi, r12
    rdi = t269;

    // 0x14131a862: add rdi, rsi
    rdi = t270;

    // 0x14131a865: add rdi, rax
    rdi = t271;

    // 0x14131a872: add r9, rdi
    r9 = t272;

    // 0x14131a875: add r9, rcx
    r9 = t273;

    // 0x14131a878: mov rax, qword ptr [rbp - 0xa0]
    rax = v3107;

    // 0x14131a87f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4601;

    // 0x14131a886: sub rax, rcx
    rax = t274;

    // 0x14131a889: imul rax, r8
    rax = t275;

    // 0x14131a88d: add rax, rcx
    rax = t276;

    // 0x14131a897: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7176;

    // 0x14131a89b: or rcx, rdx
    rcx = t277;

    // 0x14131a89e: mov rax, qword ptr [rbp - 0x48]
    rax = v3120;

    // 0x14131a8a2: sub rax, rbx
    rax = t278;

    // 0x14131a8a5: imul rax, rcx
    rax = t279;

    // 0x14131a8a9: add rax, rbx
    rax = t280;

    // 0x14131a8b0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3133;

    // 0x14131a8b7: mov rax, qword ptr [rbp - 0x140]
    rax = v4485;

    // 0x14131a8be: sub rsi, rax
    rsi = t281;

    // 0x14131a8c1: imul rsi, r8
    rsi = t282;

    // 0x14131a8c5: add rsi, rax
    rsi = t283;

    // 0x14131a8c8: mov rax, qword ptr [rbp - 0x68]
    rax = v3146;

    // 0x14131a8cc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4470;

    // 0x14131a8d3: sub rax, rcx
    rax = t284;

    // 0x14131a8d6: imul rax, r8
    rax = t285;

    // 0x14131a8da: add rax, rcx
    rax = t286;

    // 0x14131a8e1: or r11, qword ptr [rbp - 0x28]
    r11 = t287;

    // 0x14131a8ef: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2818;

    // 0x14131a8f6: mov rcx, rdx
    rcx = v7900;

    // 0x14131a902: mov rax, r15
    rax = v7919;

    // 0x14131a912: mov rdi, rdx
    rdi = v7900;

    // 0x14131a91e: mov r12, qword ptr [rbp - 0x190]
    r12 = v3159;

    // 0x14131a925: mov r8, qword ptr [rbp - 0x158]
    r8 = v4500;

    // 0x14131a92c: sub r12, r8
    r12 = t288;

    // 0x14131a92f: imul r11, r12
    r11 = t289;

    // 0x14131a933: mov rcx, rdx
    rcx = v7900;

    // 0x14131a951: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x14131a958: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6365;

    // 0x14131a966: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7200;

    // 0x14131a971: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7086;

    // 0x14131a979: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7121;

    // 0x14131a98b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7396;

    // 0x14131a996: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7533;

    // 0x14131a9a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7552;

    // 0x14131a9ba: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7771;

    // 0x14131a9c8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7813;

    // 0x14131a9da: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7872;

    // 0x14131a9f7: mov rax, rcx
    rax = v8251;

    // 0x14131a9fa: sub rax, r8
    rax = t290;

    // 0x14131a9fd: lea rdx, [r11 + r8]
    rdx = t291;

    // 0x14131aa01: sub rax, r11
    rax = t292;

    // 0x14131aa04: sub r12, r11
    r12 = t293;

    // 0x14131aa07: imul rax, qword ptr [rbp - 0x10]
    rax = v8270;

    // 0x14131aa0c: add rdx, rax
    rdx = t294;

    // 0x14131aa0f: sub r12, rax
    r12 = t295;

    // 0x14131aa17: add r12, rdx
    r12 = v8290;

    // 0x14131aa2b: add rax, qword ptr [rbp - 0x130]
    rax = t296;

    // 0x14131aa40: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4810;

    // 0x14131aa44: add rsi, qword ptr [rbp - 0xa8]
    rsi = t297;

    // 0x14131aa4f: sub rdx, rsi
    rdx = t298;

    // 0x14131aa5c: add rdi, rdx
    rdi = t299;

    // 0x14131aa5f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v3172;

    // 0x14131aa66: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3133;

    // 0x14131aa6d: sub rbx, r10
    rbx = t300;

    // 0x14131aa70: mov r8, qword ptr [rbp - 0x78]
    r8 = v6781;

    // 0x14131aa74: imul rax, r8
    rax = t301;

    // 0x14131aa78: imul rdi, r8
    rdi = t302;

    // 0x14131aa86: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4516;

    // 0x14131aa8d: imul rsi, r12
    rsi = t303;

    // 0x14131aa9b: add r15, rsi
    r15 = t304;

    // 0x14131aa9e: imul r15, r8
    r15 = t305;

    // 0x14131aaa2: imul r8, rbx
    r8 = t306;

    // 0x14131aaa6: add r10, r8
    r10 = t307;

    // 0x14131aab3: sub r9, r10
    r9 = t308;

    // 0x14131aab6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5713;

    // 0x14131aabd: imul r9, r11
    r9 = v8445;

    // 0x14131aac1: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3476;

    // 0x14131aac8: sub r14, r10
    r14 = t309;

    // 0x14131aacb: sub rcx, r10
    rcx = t310;

    // 0x14131aace: add r10, r9
    r10 = t311;

    // 0x14131aad1: sub r14, r9
    r14 = t312;

    // 0x14131aad4: sub rcx, r9
    rcx = t313;

    // 0x14131aad7: add r9, r8
    r9 = t314;

    // 0x14131aada: mov r8, rbx
    r8 = v8391;

    // 0x14131aadd: sub r8, r9
    r8 = t315;

    // 0x14131aae0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5959;

    // 0x14131aae4: imul r14, rbx
    r14 = t316;

    // 0x14131aae8: add r10, r14
    r10 = t317;

    // 0x14131aaeb: sub rcx, r14
    rcx = t318;

    // 0x14131aaee: sub r8, r14
    r8 = t319;

    // 0x14131aaf1: mov r14, qword ptr [rbp - 0x10]
    r14 = v6012;

    // 0x14131aaf5: imul rcx, r14
    rcx = v8533;

    // 0x14131aaf9: add r10, rcx
    r10 = t320;

    // 0x14131aafc: sub r8, rcx
    r8 = t321;

    // 0x14131aaff: mov r13, qword ptr [rbp - 0x18]
    r13 = v6343;

    // 0x14131ab07: add r8, r10
    r8 = v8555;

    // 0x14131ab0a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2673;

    // 0x14131ab18: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2792;

    // 0x14131ab1f: mov rcx, r10
    rcx = v8598;

    // 0x14131ab22: sub rcx, rax
    rcx = t322;

    // 0x14131ab2f: add r8, rcx
    r8 = t323;

    // 0x14131ab32: add rcx, qword ptr [rbp - 0x128]
    rcx = t324;

    // 0x14131ab39: imul r8, r11
    r8 = v8612;

    // 0x14131ab3d: sub rcx, r8
    rcx = t325;

    // 0x14131ab4a: add r9, rcx
    r9 = t326;

    // 0x14131ab4d: add r8, rax
    r8 = t327;

    // 0x14131ab5a: add rax, r8
    rax = t328;

    // 0x14131ab5d: imul r9, rbx
    r9 = t329;

    // 0x14131ab61: add rax, r9
    rax = t330;

    // 0x14131ab75: add rax, qword ptr [rbp - 0x20]
    rax = t331;

    // 0x14131ab79: add rax, rdi
    rax = t332;

    // 0x14131ab8d: add rax, qword ptr [rbp - 0x150]
    rax = t333;

    // 0x14131ab94: imul rax, qword ptr [rbp - 0xb8]
    rax = t334;

    // 0x14131ab9c: mov rdi, r10
    rdi = v8598;

    // 0x14131ab9f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3042;

    // 0x14131abb6: add rcx, rax
    rcx = t335;

    // 0x14131abca: imul rax, r12
    rax = t336;

    // 0x14131abce: sub rsi, r15
    rsi = t337;

    // 0x14131abdb: add rcx, rsi
    rcx = t338;

    // 0x14131abde: imul rcx, r11
    rcx = v8791;

    // 0x14131abe2: sub rsi, rcx
    rsi = t339;

    // 0x14131abef: add rdi, rsi
    rdi = t340;

    // 0x14131abf2: imul rdi, rbx
    rdi = t341;

    // 0x14131abf6: sub rsi, rdi
    rsi = t342;

    // 0x14131ac03: add r8, rsi
    r8 = t343;

    // 0x14131ac06: imul r8, r14
    r8 = v8835;

    // 0x14131ac0a: sub rsi, r8
    rsi = t344;

    // 0x14131ac17: add r9, rsi
    r9 = t345;

    // 0x14131ac1e: add rax, r10
    rax = t346;

    // 0x14131ac21: add rax, r15
    rax = t347;

    // 0x14131ac24: add rax, rcx
    rax = t348;

    // 0x14131ac27: add rax, rdi
    rax = t349;

    // 0x14131ac2a: add rax, r8
    rax = t350;

    // 0x14131ac2d: add rax, r9
    rax = v8901;

    // 0x14131ac30: add rax, qword ptr [rbp - 0xc0]
    rax = t351;

    // 0x14131ac41: add rcx, rax
    rcx = t352;

    // 0x14131ac44: mov r12, rdx
    r12 = v8585;

    // 0x14131ac4e: pop rbp
    rbp = v2057;

    // 0x14041cdcb: mov rsp, r12
    rsp = v8935;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6952;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8059;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8072;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8085;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7310;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t353;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7587;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7747;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8170;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8183;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7848;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8207;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8310;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8577;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e5c2: mov rax, rcx
    rax = v8963;

    // 0x14010e5c5: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14010e5cf: mov r9, rdx
    r9 = v9020;

    // 0x14010e5d2: imul r9, r8
    r9 = t354;

    // 0x14010e5d6: mov r10, r9
    r10 = v9080;

    // 0x14010e5d9: shr r10, 0x20
    r10 = t355;

    // 0x14010e5dd: mov rcx, r9
    rcx = v9080;

    // 0x14010e5e0: shr rcx, 0x3c
    rcx = t356;

    // 0x14010e5e4: shr r10, cl
    r10 = t357;

    // 0x14010e5e7: xor r10, r9
    r10 = t358;

    // 0x14010e5ea: imul r10, r8
    r10 = t359;

    // 0x14010e5ee: xor r10, rdx
    r10 = t360;

    // 0x14010e5f1: mov bl, byte ptr [rax + 8]
    rbx = t361;

    // 0x14010e5f4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14010e607: imul rax, r10
    rax = t362;

    // 0x14010e615: xor rcx, rdx
    rcx = t363;

    // 0x14010e618: xor rcx, rax
    rcx = t364;

    // 0x14010e625: imul rax, r10
    rax = t365;

    // 0x14010e630: sub rdx, rax
    rdx = t366;

    // 0x14010e633: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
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
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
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
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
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
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t409;
    *(uint8_t*)0x7fff001fef3e = t410;
    *(uint8_t*)0x7fff001fef3d = t411;
    *(uint8_t*)0x7fff001fef3c = t412;
    *(uint8_t*)0x7fff001fef3b = t413;
    *(uint8_t*)0x7fff001fef3a = t414;
    *(uint8_t*)0x7fff001fef39 = t415;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t416;
    *(uint8_t*)0x7fff001fef46 = t417;
    *(uint8_t*)0x7fff001fef45 = t418;
    *(uint8_t*)0x7fff001fef44 = t419;
    *(uint8_t*)0x7fff001fef43 = t420;
    *(uint8_t*)0x7fff001fef42 = t421;
    *(uint8_t*)0x7fff001fef41 = t422;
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
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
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
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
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
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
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

    // 0x14045e304: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426504e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426504fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413197ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t423;
    *(uint8_t*)0x7fff001fee36 = t424;
    *(uint8_t*)0x7fff001fee35 = t425;
    *(uint8_t*)0x7fff001fee34 = t426;
    *(uint8_t*)0x7fff001fee33 = t427;
    *(uint8_t*)0x7fff001fee32 = t428;
    *(uint8_t*)0x7fff001fee31 = t429;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14131980e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd8;
    *(uint8_t*)0x7fff001fed8e = 0xd5;
    *(uint8_t*)0x7fff001fed8d = 0x70;
    *(uint8_t*)0x7fff001fed8c = 0xfb;
    *(uint8_t*)0x7fff001fed8b = 0xe4;
    *(uint8_t*)0x7fff001fed8a = 0x7b;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14131981a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141319823: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x141319857: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x141319875: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3f1fd2dbead46329;

    // 0x14131988c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3f1fd2dbead4632a;

    // 0x141319896: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2920;

    // 0x1413198a7: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5c7d002b307f14c4;

    // 0x1413198b8: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x5c7d002b307f14c3;

    // 0x1413198d0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2979;

    // 0x1413198df: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t458;
    *(uint8_t*)0x7fff001feda6 = t459;
    *(uint8_t*)0x7fff001feda5 = t460;
    *(uint8_t*)0x7fff001feda4 = t461;
    *(uint8_t*)0x7fff001feda3 = t462;
    *(uint8_t*)0x7fff001feda2 = t463;
    *(uint8_t*)0x7fff001feda1 = t464;
    *(uint64_t*)0x7fff001feda0 = v3014;

    // 0x1413198f7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t465;
    *(uint8_t*)0x7fff001fee1e = t466;
    *(uint8_t*)0x7fff001fee1d = t467;
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint8_t*)0x7fff001fee1b = t469;
    *(uint8_t*)0x7fff001fee1a = t470;
    *(uint8_t*)0x7fff001fee19 = t471;
    *(uint64_t*)0x7fff001fee18 = v3029;

    // 0x141319903: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v3042;

    // 0x141319912: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3055;

    // 0x141319921: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3068;

    // 0x141319930: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t472;
    *(uint8_t*)0x7fff001fecae = t473;
    *(uint8_t*)0x7fff001fecad = t474;
    *(uint8_t*)0x7fff001fecac = t475;
    *(uint8_t*)0x7fff001fecab = t476;
    *(uint8_t*)0x7fff001fecaa = t477;
    *(uint8_t*)0x7fff001feca9 = t478;
    *(uint64_t*)0x7fff001feca8 = v3081;

    // 0x14131993f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3094;

    // 0x14131994b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t479;
    *(uint8_t*)0x7fff001fed96 = t480;
    *(uint8_t*)0x7fff001fed95 = t481;
    *(uint8_t*)0x7fff001fed94 = t482;
    *(uint8_t*)0x7fff001fed93 = t483;
    *(uint8_t*)0x7fff001fed92 = t484;
    *(uint8_t*)0x7fff001fed91 = t485;
    *(uint64_t*)0x7fff001fed90 = v3107;

    // 0x14131995a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t486;
    *(uint8_t*)0x7fff001fedee = t487;
    *(uint8_t*)0x7fff001feded = t488;
    *(uint8_t*)0x7fff001fedec = t489;
    *(uint8_t*)0x7fff001fedeb = t490;
    *(uint8_t*)0x7fff001fedea = t491;
    *(uint8_t*)0x7fff001fede9 = t492;
    *(uint64_t*)0x7fff001fede8 = v3120;

    // 0x141319966: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t493;
    *(uint8_t*)0x7fff001fed5e = t494;
    *(uint8_t*)0x7fff001fed5d = t495;
    *(uint8_t*)0x7fff001fed5c = t496;
    *(uint8_t*)0x7fff001fed5b = t497;
    *(uint8_t*)0x7fff001fed5a = t498;
    *(uint8_t*)0x7fff001fed59 = t499;
    *(uint64_t*)0x7fff001fed58 = v3133;

    // 0x141319975: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t500;
    *(uint8_t*)0x7fff001fedce = t501;
    *(uint8_t*)0x7fff001fedcd = t502;
    *(uint8_t*)0x7fff001fedcc = t503;
    *(uint8_t*)0x7fff001fedcb = t504;
    *(uint8_t*)0x7fff001fedca = t505;
    *(uint8_t*)0x7fff001fedc9 = t506;
    *(uint64_t*)0x7fff001fedc8 = v3146;

    // 0x141319981: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t507;
    *(uint8_t*)0x7fff001feca6 = t508;
    *(uint8_t*)0x7fff001feca5 = t509;
    *(uint8_t*)0x7fff001feca4 = t510;
    *(uint8_t*)0x7fff001feca3 = t511;
    *(uint8_t*)0x7fff001feca2 = t512;
    *(uint8_t*)0x7fff001feca1 = t513;
    *(uint64_t*)0x7fff001feca0 = v3159;

    // 0x141319990: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t514;
    *(uint8_t*)0x7fff001fec9e = t515;
    *(uint8_t*)0x7fff001fec9d = t516;
    *(uint8_t*)0x7fff001fec9c = t517;
    *(uint8_t*)0x7fff001fec9b = t518;
    *(uint8_t*)0x7fff001fec9a = t519;
    *(uint8_t*)0x7fff001fec99 = t520;
    *(uint64_t*)0x7fff001fec98 = v3172;

    // 0x1413199a6: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x1413199ec: mov dword ptr [r9 + rcx], edi
    *(uint32_t*)0x7fff001fec70 = 0xbffbdd7e;

    // 0x141319a38: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x8c;
    *(uint8_t*)0x7fff001fecd6 = 0xa1;
    *(uint8_t*)0x7fff001fecd5 = 0xf1;
    *(uint8_t*)0x7fff001fecd4 = 0xd4;
    *(uint8_t*)0x7fff001fecd3 = 0x8d;
    *(uint8_t*)0x7fff001fecd2 = 0xf6;
    *(uint8_t*)0x7fff001fecd1 = 0x92;
    *(uint64_t*)0x7fff001fecd0 = v3343;

    // 0x141319a4c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3364;

    // 0x141319a53: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t521;
    *(uint8_t*)0x7fff001fed9e = t522;
    *(uint8_t*)0x7fff001fed9d = t523;
    *(uint8_t*)0x7fff001fed9c = t524;
    *(uint8_t*)0x7fff001fed9b = t525;
    *(uint8_t*)0x7fff001fed9a = t526;
    *(uint8_t*)0x7fff001fed99 = t527;
    *(uint64_t*)0x7fff001fed98 = v3383;

    // 0x141319a6f: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0xa2;
    *(uint8_t*)0x7fff001fecc6 = 0x1;
    *(uint8_t*)0x7fff001fecc5 = 0x79;
    *(uint8_t*)0x7fff001fecc4 = 0x29;
    *(uint8_t*)0x7fff001fecc3 = 0xbb;
    *(uint8_t*)0x7fff001fecc2 = 0xea;
    *(uint8_t*)0x7fff001fecc1 = 0xb0;
    *(uint64_t*)0x7fff001fecc0 = v3406;

    // 0x141319a83: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x70f5e833f84f7fc;

    // 0x141319a8a: mov ebx, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x141319aac: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t529;
    *(uint8_t*)0x7fff001fec8e = t530;
    *(uint8_t*)0x7fff001fec8d = t531;
    *(uint8_t*)0x7fff001fec8c = t532;
    *(uint8_t*)0x7fff001fec8b = t533;
    *(uint8_t*)0x7fff001fec8a = t534;
    *(uint8_t*)0x7fff001fec89 = t535;
    *(uint64_t*)0x7fff001fec88 = v3476;

    // 0x141319abd: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001fec77 = t529;
    *(uint8_t*)0x7fff001fec76 = t530;
    *(uint8_t*)0x7fff001fec75 = t531;
    *(uint8_t*)0x7fff001fec74 = t532;
    *(uint8_t*)0x7fff001fec73 = t533;
    *(uint8_t*)0x7fff001fec72 = t534;
    *(uint8_t*)0x7fff001fec71 = t535;
    *(uint64_t*)0x7fff001fec70 = v3476;

    // 0x141319aee: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2952;

    // 0x141319b4f: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3440;

    // 0x141319b97: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3728;

    // 0x141319bfc: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v3846;

    // 0x141319c3c: movdqu xmm0, xmmword ptr [rdi + rcx]
    *(bytes<0>*)<sym> = t536;

    // 0x141319ccc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xee;
    *(uint8_t*)0x7fff001fedde = 0x95;
    *(uint8_t*)0x7fff001feddd = 0x16;
    *(uint8_t*)0x7fff001feddc = 0xa5;
    *(uint8_t*)0x7fff001feddb = 0xb2;
    *(uint8_t*)0x7fff001fedda = 0xb2;
    *(uint8_t*)0x7fff001fedd9 = 0x8d;
    *(uint64_t*)0x7fff001fedd8 = v2964;

    // 0x141319d40: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141319e07: cmp r10, rax
    *(bytes<0>*)<sym> = t537;

    // 0x141319e18: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t538;
    *(uint8_t*)0x7fff001fecee = t539;
    *(uint8_t*)0x7fff001feced = t540;
    *(uint8_t*)0x7fff001fecec = t541;
    *(uint8_t*)0x7fff001feceb = t542;
    *(uint8_t*)0x7fff001fecea = t543;
    *(uint8_t*)0x7fff001fece9 = t544;
    *(uint64_t*)0x7fff001fece8 = v4470;

    // 0x141319e2d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t545;
    *(uint8_t*)0x7fff001fecf6 = t546;
    *(uint8_t*)0x7fff001fecf5 = t547;
    *(uint8_t*)0x7fff001fecf4 = t548;
    *(uint8_t*)0x7fff001fecf3 = t549;
    *(uint8_t*)0x7fff001fecf2 = t550;
    *(uint8_t*)0x7fff001fecf1 = t551;
    *(uint64_t*)0x7fff001fecf0 = v4485;

    // 0x141319e42: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t552;
    *(uint8_t*)0x7fff001fecde = t553;
    *(uint8_t*)0x7fff001fecdd = t554;
    *(uint8_t*)0x7fff001fecdc = t555;
    *(uint8_t*)0x7fff001fecdb = t556;
    *(uint8_t*)0x7fff001fecda = t557;
    *(uint8_t*)0x7fff001fecd9 = t558;
    *(uint64_t*)0x7fff001fecd8 = v4500;

    // 0x141319e4d: and r12d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x141319e6c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t560;
    *(uint8_t*)0x7fff001fed1e = t561;
    *(uint8_t*)0x7fff001fed1d = t562;
    *(uint8_t*)0x7fff001fed1c = t563;
    *(uint8_t*)0x7fff001fed1b = t564;
    *(uint8_t*)0x7fff001fed1a = t565;
    *(uint8_t*)0x7fff001fed19 = t566;
    *(uint64_t*)0x7fff001fed18 = v4529;

    // 0x141319eba: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t567;
    *(uint8_t*)0x7fff001fecfe = t568;
    *(uint8_t*)0x7fff001fecfd = t569;
    *(uint8_t*)0x7fff001fecfc = t570;
    *(uint8_t*)0x7fff001fecfb = t571;
    *(uint8_t*)0x7fff001fecfa = t572;
    *(uint8_t*)0x7fff001fecf9 = t573;
    *(uint64_t*)0x7fff001fecf8 = v4601;

    // 0x141319eeb: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4581;

    // 0x141319f03: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t574;
    *(uint8_t*)0x7fff001fed26 = t575;
    *(uint8_t*)0x7fff001fed25 = t576;
    *(uint8_t*)0x7fff001fed24 = t577;
    *(uint8_t*)0x7fff001fed23 = t578;
    *(uint8_t*)0x7fff001fed22 = t579;
    *(uint8_t*)0x7fff001fed21 = t580;
    *(uint64_t*)0x7fff001fed20 = v4678;

    // 0x141319f40: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t581;
    *(uint8_t*)0x7fff001fed2e = t582;
    *(uint8_t*)0x7fff001fed2d = t583;
    *(uint8_t*)0x7fff001fed2c = t584;
    *(uint8_t*)0x7fff001fed2b = t585;
    *(uint8_t*)0x7fff001fed2a = t586;
    *(uint8_t*)0x7fff001fed29 = t587;
    *(uint64_t*)0x7fff001fed28 = v4744;

    // 0x141319f84: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t588;
    *(uint8_t*)0x7fff001fee16 = t589;
    *(uint8_t*)0x7fff001fee15 = t590;
    *(uint8_t*)0x7fff001fee14 = t591;
    *(uint8_t*)0x7fff001fee13 = t592;
    *(uint8_t*)0x7fff001fee12 = t593;
    *(uint8_t*)0x7fff001fee11 = t594;
    *(uint64_t*)0x7fff001fee10 = v4810;

    // 0x141319fe0: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t595;
    *(uint8_t*)0x7fff001fed6e = t596;
    *(uint8_t*)0x7fff001fed6d = t597;
    *(uint8_t*)0x7fff001fed6c = t598;
    *(uint8_t*)0x7fff001fed6b = t599;
    *(uint8_t*)0x7fff001fed6a = t600;
    *(uint8_t*)0x7fff001fed69 = t601;
    *(uint64_t*)0x7fff001fed68 = v4516;

    // 0x141319fee: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t602;
    *(uint8_t*)0x7fff001fed36 = t603;
    *(uint8_t*)0x7fff001fed35 = t604;
    *(uint8_t*)0x7fff001fed34 = t605;
    *(uint8_t*)0x7fff001fed33 = t606;
    *(uint8_t*)0x7fff001fed32 = t607;
    *(uint8_t*)0x7fff001fed31 = t608;
    *(uint64_t*)0x7fff001fed30 = v4945;

    // 0x141319ffb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t609;
    *(uint8_t*)0x7fff001fedf6 = t610;
    *(uint8_t*)0x7fff001fedf5 = t611;
    *(uint8_t*)0x7fff001fedf4 = t612;
    *(uint8_t*)0x7fff001fedf3 = t613;
    *(uint8_t*)0x7fff001fedf2 = t614;
    *(uint8_t*)0x7fff001fedf1 = t615;
    *(uint64_t*)0x7fff001fedf0 = v4962;

    // 0x14131a002: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t616;
    *(uint8_t*)0x7fff001fed3e = t617;
    *(uint8_t*)0x7fff001fed3d = t618;
    *(uint8_t*)0x7fff001fed3c = t619;
    *(uint8_t*)0x7fff001fed3b = t620;
    *(uint8_t*)0x7fff001fed3a = t621;
    *(uint8_t*)0x7fff001fed39 = t622;
    *(uint64_t*)0x7fff001fed38 = v4981;

    // 0x14131a023: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5018;

    // 0x14131a048: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = t623;
    *(uint8_t*)0x7fff001fee29 = t623;

    // 0x14131a088: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t624;
    *(uint8_t*)0x7fff001fee2a = t624;

    // 0x14131a09f: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t625;
    *(uint8_t*)0x7fff001fed06 = t626;
    *(uint8_t*)0x7fff001fed05 = t627;
    *(uint8_t*)0x7fff001fed04 = t628;
    *(uint8_t*)0x7fff001fed03 = t629;
    *(uint8_t*)0x7fff001fed02 = t630;
    *(uint8_t*)0x7fff001fed01 = t631;
    *(uint64_t*)0x7fff001fed00 = v4797;

    // 0x14131a0d7: cmp r10, rax
    *(bytes<0>*)<sym> = t632;

    // 0x14131a0e2: movzx eax, dl
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x14131a0e5: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t635;
    *(uint8_t*)0x7fff001fee2b = t635;

    // 0x14131a0e9: and ecx, eax
    *(bytes<0>*)<sym> = t636;

    // 0x14131a0ee: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t637;
    *(uint8_t*)0x7fff001fed7e = t638;
    *(uint8_t*)0x7fff001fed7d = t639;
    *(uint8_t*)0x7fff001fed7c = t640;
    *(uint8_t*)0x7fff001fed7b = t641;
    *(uint8_t*)0x7fff001fed7a = t642;
    *(uint8_t*)0x7fff001fed79 = t643;
    *(uint64_t*)0x7fff001fed78 = v5251;

    // 0x14131a124: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t644;
    *(uint8_t*)0x7fff001fece6 = t645;
    *(uint8_t*)0x7fff001fece5 = t646;
    *(uint8_t*)0x7fff001fece4 = t647;
    *(uint8_t*)0x7fff001fece3 = t648;
    *(uint8_t*)0x7fff001fece2 = t649;
    *(uint8_t*)0x7fff001fece1 = t650;
    *(uint64_t*)0x7fff001fece0 = v5322;

    // 0x14131a1dc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t651;
    *(uint8_t*)0x7fff001fed4e = t652;
    *(uint8_t*)0x7fff001fed4d = t653;
    *(uint8_t*)0x7fff001fed4c = t654;
    *(uint8_t*)0x7fff001fed4b = t655;
    *(uint8_t*)0x7fff001fed4a = t656;
    *(uint8_t*)0x7fff001fed49 = t657;
    *(uint64_t*)0x7fff001fed48 = v5533;

    // 0x14131a225: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t658;
    *(uint8_t*)0x7fff001fed46 = t659;
    *(uint8_t*)0x7fff001fed45 = t660;
    *(uint8_t*)0x7fff001fed44 = t661;
    *(uint8_t*)0x7fff001fed43 = t662;
    *(uint8_t*)0x7fff001fed42 = t663;
    *(uint8_t*)0x7fff001fed41 = t664;
    *(uint64_t*)0x7fff001fed40 = v5615;

    // 0x14131a246: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t665;
    *(uint8_t*)0x7fff001fed56 = t666;
    *(uint8_t*)0x7fff001fed55 = t667;
    *(uint8_t*)0x7fff001fed54 = t668;
    *(uint8_t*)0x7fff001fed53 = t669;
    *(uint8_t*)0x7fff001fed52 = t670;
    *(uint8_t*)0x7fff001fed51 = t671;
    *(uint64_t*)0x7fff001fed50 = v5655;

    // 0x14131a255: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x74;

    // 0x14131a273: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5713;

    // 0x14131a2bd: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t672;
    *(uint8_t*)0x7fff001fed0e = t673;
    *(uint8_t*)0x7fff001fed0d = t674;
    *(uint8_t*)0x7fff001fed0c = t675;
    *(uint8_t*)0x7fff001fed0b = t676;
    *(uint8_t*)0x7fff001fed0a = t677;
    *(uint8_t*)0x7fff001fed09 = t678;
    *(uint64_t*)0x7fff001fed08 = v5806;

    // 0x14131a33c: and r14d, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x14131a33f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t680;
    *(uint8_t*)0x7fff001fee06 = t681;
    *(uint8_t*)0x7fff001fee05 = t682;
    *(uint8_t*)0x7fff001fee04 = t683;
    *(uint8_t*)0x7fff001fee03 = t684;
    *(uint8_t*)0x7fff001fee02 = t685;
    *(uint8_t*)0x7fff001fee01 = t686;
    *(uint64_t*)0x7fff001fee00 = v5959;

    // 0x14131a368: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6012;

    // 0x14131a37d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb62303720ae5f312;

    // 0x14131a380: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14131a3bd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f5d84f1572571de;

    // 0x14131a3c4: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14131a401: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8daf82d3b5f5076d;

    // 0x14131a407: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14131a469: mov ecx, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x14131a477: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6343;

    // 0x14131a482: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t688;
    *(uint8_t*)0x7fff001fed76 = t689;
    *(uint8_t*)0x7fff001fed75 = t690;
    *(uint8_t*)0x7fff001fed74 = t691;
    *(uint8_t*)0x7fff001fed73 = t692;
    *(uint8_t*)0x7fff001fed72 = t693;
    *(uint8_t*)0x7fff001fed71 = t694;
    *(uint64_t*)0x7fff001fed70 = v6365;

    // 0x14131a547: cmp rsi, r12
    *(bytes<0>*)<sym> = v6453;

    // 0x14131a558: cmp rdi, r12
    *(bytes<0>*)<sym> = v6566;

    // 0x14131a571: cmp r15, r10
    *(bytes<0>*)<sym> = v6582;

    // 0x14131a579: cmp r15, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131a59c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t695;
    *(uint8_t*)0x7fff001fedbe = t696;
    *(uint8_t*)0x7fff001fedbd = t697;
    *(uint8_t*)0x7fff001fedbc = t698;
    *(uint8_t*)0x7fff001fedbb = t699;
    *(uint8_t*)0x7fff001fedba = t700;
    *(uint8_t*)0x7fff001fedb9 = t701;
    *(uint64_t*)0x7fff001fedb8 = v6781;

    // 0x14131a66c: movzx eax, al
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x14131a66f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t704;
    *(uint8_t*)0x7fff001fee0e = t705;
    *(uint8_t*)0x7fff001fee0d = t706;
    *(uint8_t*)0x7fff001fee0c = t707;
    *(uint8_t*)0x7fff001fee0b = t708;
    *(uint8_t*)0x7fff001fee0a = t709;
    *(uint8_t*)0x7fff001fee09 = t710;
    *(uint64_t*)0x7fff001fee08 = v7062;

    // 0x14131a67d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t711;
    *(uint8_t*)0x7fff001fedc6 = t712;
    *(uint8_t*)0x7fff001fedc5 = t713;
    *(uint8_t*)0x7fff001fedc4 = t714;
    *(uint8_t*)0x7fff001fedc3 = t715;
    *(uint8_t*)0x7fff001fedc2 = t716;
    *(uint8_t*)0x7fff001fedc1 = t717;
    *(uint64_t*)0x7fff001fedc0 = v7086;

    // 0x14131a695: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t718;
    *(uint8_t*)0x7fff001feda6 = t719;
    *(uint8_t*)0x7fff001feda5 = t720;
    *(uint8_t*)0x7fff001feda4 = t721;
    *(uint8_t*)0x7fff001feda3 = t722;
    *(uint8_t*)0x7fff001feda2 = t723;
    *(uint8_t*)0x7fff001feda1 = t724;
    *(uint64_t*)0x7fff001feda0 = v7121;

    // 0x14131a6c6: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t725;
    *(uint8_t*)0x7fff001fedb6 = t726;
    *(uint8_t*)0x7fff001fedb5 = t727;
    *(uint8_t*)0x7fff001fedb4 = t728;
    *(uint8_t*)0x7fff001fedb3 = t729;
    *(uint8_t*)0x7fff001fedb2 = t730;
    *(uint8_t*)0x7fff001fedb1 = t731;
    *(uint64_t*)0x7fff001fedb0 = v7176;

    // 0x14131a6d8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t732;
    *(uint8_t*)0x7fff001fed9e = t733;
    *(uint8_t*)0x7fff001fed9d = t734;
    *(uint8_t*)0x7fff001fed9c = t735;
    *(uint8_t*)0x7fff001fed9b = t736;
    *(uint8_t*)0x7fff001fed9a = t737;
    *(uint8_t*)0x7fff001fed99 = t738;
    *(uint64_t*)0x7fff001fed98 = v7200;

    // 0x14131a755: movzx eax, al
    *(bytes<0>*)<sym> = t739;
    *(bytes<0>*)<sym> = t740;

    // 0x14131a766: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t741;
    *(uint8_t*)0x7fff001fedf6 = t742;
    *(uint8_t*)0x7fff001fedf5 = t743;
    *(uint8_t*)0x7fff001fedf4 = t744;
    *(uint8_t*)0x7fff001fedf3 = t745;
    *(uint8_t*)0x7fff001fedf2 = t746;
    *(uint8_t*)0x7fff001fedf1 = t747;
    *(uint64_t*)0x7fff001fedf0 = v7396;

    // 0x14131a76a: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t748;

    // 0x14131a796: mov edx, eax
    *(bytes<0>*)<sym> = t749;

    // 0x14131a7b4: or edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t750;

    // 0x14131a7cb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t751;
    *(uint8_t*)0x7fff001fedfe = t752;
    *(uint8_t*)0x7fff001fedfd = t753;
    *(uint8_t*)0x7fff001fedfc = t754;
    *(uint8_t*)0x7fff001fedfb = t755;
    *(uint8_t*)0x7fff001fedfa = t756;
    *(uint8_t*)0x7fff001fedf9 = t757;
    *(uint64_t*)0x7fff001fedf8 = v7533;

    // 0x14131a7d2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t758;
    *(uint8_t*)0x7fff001fede6 = t759;
    *(uint8_t*)0x7fff001fede5 = t760;
    *(uint8_t*)0x7fff001fede4 = t761;
    *(uint8_t*)0x7fff001fede3 = t762;
    *(uint8_t*)0x7fff001fede2 = t763;
    *(uint8_t*)0x7fff001fede1 = t764;
    *(uint64_t*)0x7fff001fede0 = v7552;

    // 0x14131a82c: imul esi, dword ptr [rbp - 0x68], 0xe16e0673
    *(bytes<0>*)<sym> = t765;

    // 0x14131a890: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t766;
    *(uint8_t*)0x7fff001fed96 = t767;
    *(uint8_t*)0x7fff001fed95 = t768;
    *(uint8_t*)0x7fff001fed94 = t769;
    *(uint8_t*)0x7fff001fed93 = t770;
    *(uint8_t*)0x7fff001fed92 = t771;
    *(uint8_t*)0x7fff001fed91 = t772;
    *(uint64_t*)0x7fff001fed90 = v7771;

    // 0x14131a8ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t773;
    *(uint8_t*)0x7fff001fedee = t774;
    *(uint8_t*)0x7fff001feded = t775;
    *(uint8_t*)0x7fff001fedec = t776;
    *(uint8_t*)0x7fff001fedeb = t777;
    *(uint8_t*)0x7fff001fedea = t778;
    *(uint8_t*)0x7fff001fede9 = t779;
    *(uint64_t*)0x7fff001fede8 = v7813;

    // 0x14131a8dd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t780;
    *(uint8_t*)0x7fff001fedce = t781;
    *(uint8_t*)0x7fff001fedcd = t782;
    *(uint8_t*)0x7fff001fedcc = t783;
    *(uint8_t*)0x7fff001fedcb = t784;
    *(uint8_t*)0x7fff001fedca = t785;
    *(uint8_t*)0x7fff001fedc9 = t786;
    *(uint64_t*)0x7fff001fedc8 = v7872;

    // 0x14131a946: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfffffffffffff800;

    // 0x14131a94e: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x17cb3ad59c;

    // 0x14131a95f: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t787;
    *(uint8_t*)0x7fff001fee46 = t788;
    *(uint8_t*)0x7fff001fee45 = t789;
    *(uint8_t*)0x7fff001fee44 = t790;
    *(uint8_t*)0x7fff001fee43 = t791;
    *(uint8_t*)0x7fff001fee42 = t792;
    *(uint8_t*)0x7fff001fee41 = t793;
    *(uint64_t*)0x7fff001fee40 = v8035;

    // 0x14131a962: mov qword ptr [rdi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t794;
    *(uint8_t*)0x7fff001fee4e = t795;
    *(uint8_t*)0x7fff001fee4d = t796;
    *(uint8_t*)0x7fff001fee4c = t797;
    *(uint8_t*)0x7fff001fee4b = t798;
    *(uint8_t*)0x7fff001fee4a = t799;
    *(uint8_t*)0x7fff001fee49 = t800;
    *(uint64_t*)0x7fff001fee48 = v6952;

    // 0x14131a96d: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t801;
    *(uint8_t*)0x7fff001fee76 = t802;
    *(uint8_t*)0x7fff001fee75 = t803;
    *(uint8_t*)0x7fff001fee74 = t804;
    *(uint8_t*)0x7fff001fee73 = t805;
    *(uint8_t*)0x7fff001fee72 = t806;
    *(uint8_t*)0x7fff001fee71 = t807;
    *(uint64_t*)0x7fff001fee70 = v8059;

    // 0x14131a975: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t808;
    *(uint8_t*)0x7fff001fee8e = t809;
    *(uint8_t*)0x7fff001fee8d = t810;
    *(uint8_t*)0x7fff001fee8c = t811;
    *(uint8_t*)0x7fff001fee8b = t812;
    *(uint8_t*)0x7fff001fee8a = t813;
    *(uint8_t*)0x7fff001fee89 = t814;
    *(uint64_t*)0x7fff001fee88 = v8072;

    // 0x14131a980: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t815;
    *(uint8_t*)0x7fff001fee96 = t816;
    *(uint8_t*)0x7fff001fee95 = t817;
    *(uint8_t*)0x7fff001fee94 = t818;
    *(uint8_t*)0x7fff001fee93 = t819;
    *(uint8_t*)0x7fff001fee92 = t820;
    *(uint8_t*)0x7fff001fee91 = t821;
    *(uint64_t*)0x7fff001fee90 = v8085;

    // 0x14131a984: mov qword ptr [rdi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t822;
    *(uint8_t*)0x7fff001feece = t823;
    *(uint8_t*)0x7fff001feecd = t824;
    *(uint8_t*)0x7fff001feecc = t825;
    *(uint8_t*)0x7fff001feecb = t826;
    *(uint8_t*)0x7fff001feeca = t827;
    *(uint8_t*)0x7fff001feec9 = t828;
    *(uint64_t*)0x7fff001feec8 = v7310;

    // 0x14131a98f: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t829;
    *(uint8_t*)0x7fff001feeee = t830;
    *(uint8_t*)0x7fff001feeed = t831;
    *(uint8_t*)0x7fff001feeec = t832;
    *(uint8_t*)0x7fff001feeeb = t833;
    *(uint8_t*)0x7fff001feeea = t834;
    *(uint8_t*)0x7fff001feee9 = t835;
    *(uint64_t*)0x7fff001feee8 = v8109;

    // 0x14131a99a: mov qword ptr [rdi + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = t836;
    *(uint8_t*)0x7fff001fef1e = t837;
    *(uint8_t*)0x7fff001fef1d = t838;
    *(uint8_t*)0x7fff001fef1c = t839;
    *(uint8_t*)0x7fff001fef1b = t840;
    *(uint8_t*)0x7fff001fef1a = t841;
    *(uint8_t*)0x7fff001fef19 = t842;
    *(uint64_t*)0x7fff001fef18 = v8122;

    // 0x14131a9a5: mov qword ptr [rdi + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t843;
    *(uint8_t*)0x7fff001fef26 = t844;
    *(uint8_t*)0x7fff001fef25 = t845;
    *(uint8_t*)0x7fff001fef24 = t846;
    *(uint8_t*)0x7fff001fef23 = t847;
    *(uint8_t*)0x7fff001fef22 = t848;
    *(uint8_t*)0x7fff001fef21 = t849;
    *(uint64_t*)0x7fff001fef20 = v8135;

    // 0x14131a9ac: mov qword ptr [rdi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t850;
    *(uint8_t*)0x7fff001fef2e = t851;
    *(uint8_t*)0x7fff001fef2d = t852;
    *(uint8_t*)0x7fff001fef2c = t853;
    *(uint8_t*)0x7fff001fef2b = t854;
    *(uint8_t*)0x7fff001fef2a = t855;
    *(uint8_t*)0x7fff001fef29 = t856;
    *(uint64_t*)0x7fff001fef28 = v7587;

    // 0x14131a9b3: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t857;
    *(uint8_t*)0x7fff001fef36 = t858;
    *(uint8_t*)0x7fff001fef35 = t859;
    *(uint8_t*)0x7fff001fef34 = t860;
    *(uint8_t*)0x7fff001fef33 = t861;
    *(uint8_t*)0x7fff001fef32 = t862;
    *(uint8_t*)0x7fff001fef31 = t863;
    *(uint64_t*)0x7fff001fef30 = v7747;

    // 0x14131a9c1: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t864;
    *(uint8_t*)0x7fff001fef3e = t865;
    *(uint8_t*)0x7fff001fef3d = t866;
    *(uint8_t*)0x7fff001fef3c = t867;
    *(uint8_t*)0x7fff001fef3b = t868;
    *(uint8_t*)0x7fff001fef3a = t869;
    *(uint8_t*)0x7fff001fef39 = t870;
    *(uint64_t*)0x7fff001fef38 = v8170;

    // 0x14131a9cc: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t871;
    *(uint8_t*)0x7fff001fef46 = t872;
    *(uint8_t*)0x7fff001fef45 = t873;
    *(uint8_t*)0x7fff001fef44 = t874;
    *(uint8_t*)0x7fff001fef43 = t875;
    *(uint8_t*)0x7fff001fef42 = t876;
    *(uint8_t*)0x7fff001fef41 = t877;
    *(uint64_t*)0x7fff001fef40 = v8183;

    // 0x14131a9d3: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t878;
    *(uint8_t*)0x7fff001fef66 = t879;
    *(uint8_t*)0x7fff001fef65 = t880;
    *(uint8_t*)0x7fff001fef64 = t881;
    *(uint8_t*)0x7fff001fef63 = t882;
    *(uint8_t*)0x7fff001fef62 = t883;
    *(uint8_t*)0x7fff001fef61 = t884;
    *(uint64_t*)0x7fff001fef60 = v7848;

    // 0x14131a9de: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t885;
    *(uint8_t*)0x7fff001fef96 = t886;
    *(uint8_t*)0x7fff001fef95 = t887;
    *(uint8_t*)0x7fff001fef94 = t888;
    *(uint8_t*)0x7fff001fef93 = t889;
    *(uint8_t*)0x7fff001fef92 = t890;
    *(uint8_t*)0x7fff001fef91 = t891;
    *(uint64_t*)0x7fff001fef90 = v8207;

    // 0x14131aa1a: mov qword ptr [rdi + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t892;
    *(uint8_t*)0x7fff001fef9e = t893;
    *(uint8_t*)0x7fff001fef9d = t894;
    *(uint8_t*)0x7fff001fef9c = t895;
    *(uint8_t*)0x7fff001fef9b = t896;
    *(uint8_t*)0x7fff001fef9a = t897;
    *(uint8_t*)0x7fff001fef99 = t898;
    *(uint64_t*)0x7fff001fef98 = v8310;

    // 0x14131aa4b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t899;
    *(uint8_t*)0x7fff001fee16 = t900;
    *(uint8_t*)0x7fff001fee15 = t901;
    *(uint8_t*)0x7fff001fee14 = t902;
    *(uint8_t*)0x7fff001fee13 = t903;
    *(uint8_t*)0x7fff001fee12 = t904;
    *(uint8_t*)0x7fff001fee11 = t905;
    *(uint64_t*)0x7fff001fee10 = v8350;

    // 0x14131ab11: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t906;
    *(uint8_t*)0x7fff001fefb6 = t907;
    *(uint8_t*)0x7fff001fefb5 = t908;
    *(uint8_t*)0x7fff001fefb4 = t909;
    *(uint8_t*)0x7fff001fefb3 = t910;
    *(uint8_t*)0x7fff001fefb2 = t911;
    *(uint8_t*)0x7fff001fefb1 = t912;
    *(uint64_t*)0x7fff001fefb0 = v8577;

    // 0x14131ab64: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t913;
    *(uint8_t*)0x7fff001fefde = t914;
    *(uint8_t*)0x7fff001fefdd = t915;
    *(uint8_t*)0x7fff001fefdc = t916;
    *(uint8_t*)0x7fff001fefdb = t917;
    *(uint8_t*)0x7fff001fefda = t918;
    *(uint8_t*)0x7fff001fefd9 = t919;
    *(uint64_t*)0x7fff001fefd8 = v8672;

    // 0x14131ab7c: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t920;
    *(uint8_t*)0x7fff001fefe6 = t921;
    *(uint8_t*)0x7fff001fefe5 = t922;
    *(uint8_t*)0x7fff001fefe4 = t923;
    *(uint8_t*)0x7fff001fefe3 = t924;
    *(uint8_t*)0x7fff001fefe2 = t925;
    *(uint8_t*)0x7fff001fefe1 = t926;
    *(uint64_t*)0x7fff001fefe0 = v8701;

    // 0x14131abb9: mov qword ptr [rdx + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t927;
    *(uint8_t*)0x7fff001fefee = t928;
    *(uint8_t*)0x7fff001fefed = t929;
    *(uint8_t*)0x7fff001fefec = t930;
    *(uint8_t*)0x7fff001fefeb = t931;
    *(uint8_t*)0x7fff001fefea = t932;
    *(uint8_t*)0x7fff001fefe9 = t933;
    *(uint64_t*)0x7fff001fefe8 = v8756;

    // 0x14041cdce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x14041cdd3;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t934;

    // 0x14041cddb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x14041cddf;

    // 0x14010e5bc: push rsi
    *(uint8_t*)0x7fff001feff7 = t935;
    *(uint8_t*)0x7fff001feff6 = t936;
    *(uint8_t*)0x7fff001feff5 = t937;
    *(uint8_t*)0x7fff001feff4 = t938;
    *(uint8_t*)0x7fff001feff3 = t939;
    *(uint8_t*)0x7fff001feff2 = t940;
    *(uint8_t*)0x7fff001feff1 = t941;
    *(uint64_t*)0x7fff001feff0 = v8983;

    // 0x14010e5bd: push rbx
    *(uint8_t*)0x7fff001fefef = t942;
    *(uint8_t*)0x7fff001fefee = t943;
    *(uint8_t*)0x7fff001fefed = t944;
    *(uint8_t*)0x7fff001fefec = t945;
    *(uint8_t*)0x7fff001fefeb = t946;
    *(uint8_t*)0x7fff001fefea = t947;
    *(uint8_t*)0x7fff001fefe9 = t948;
    *(uint64_t*)0x7fff001fefe8 = v9014;

    // 0x14010e633: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x10;
    *(uint8_t*)0x7fff001fefb9 = 0xe6;
    *(uint64_t*)0x7fff001fefb8 = 0x14010e635;

    // 0x21c72caf8982f4ba: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t949;
    *(uint8_t*)0xab3e5c18ab408ef8 = t949;

    // 0x21c72caf8982f4bc: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t950;
    *(uint8_t*)0xab3e5c18ab408ef8 = t950;

    // 0x21c72caf8982f4be: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t951;
    *(uint8_t*)0xab3e5c18ab408ef8 = t951;

    // 0x21c72caf8982f4c0: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t952;
    *(uint8_t*)0xab3e5c18ab408ef8 = t952;

    // 0x21c72caf8982f4c2: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t953;
    *(uint8_t*)0xab3e5c18ab408ef8 = t953;

    // 0x21c72caf8982f4c4: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t954;
    *(uint8_t*)0xab3e5c18ab408ef8 = t954;

    // 0x21c72caf8982f4c6: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t955;
    *(uint8_t*)0xab3e5c18ab408ef8 = t955;

    // 0x21c72caf8982f4c8: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t956;
    *(uint8_t*)0xab3e5c18ab408ef8 = t956;

    // 0x21c72caf8982f4ca: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t957;
    *(uint8_t*)0xab3e5c18ab408ef8 = t957;

    // 0x21c72caf8982f4cc: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t958;
    *(uint8_t*)0xab3e5c18ab408ef8 = t958;

    // 0x21c72caf8982f4ce: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t959;
    *(uint8_t*)0xab3e5c18ab408ef8 = t959;

    // 0x21c72caf8982f4d0: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t960;
    *(uint8_t*)0xab3e5c18ab408ef8 = t960;

    // 0x21c72caf8982f4d2: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t961;
    *(uint8_t*)0xab3e5c18ab408ef8 = t961;

    // 0x21c72caf8982f4d4: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t962;
    *(uint8_t*)0xab3e5c18ab408ef8 = t962;

    // 0x21c72caf8982f4d6: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t963;
    *(uint8_t*)0xab3e5c18ab408ef8 = t963;

    // 0x21c72caf8982f4d8: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t964;
    *(uint8_t*)0xab3e5c18ab408ef8 = t964;

    // 0x21c72caf8982f4da: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t965;
    *(uint8_t*)0xab3e5c18ab408ef8 = t965;

    // 0x21c72caf8982f4dc: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t966;
    *(uint8_t*)0xab3e5c18ab408ef8 = t966;

    // 0x21c72caf8982f4de: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t967;
    *(uint8_t*)0xab3e5c18ab408ef8 = t967;

    // 0x21c72caf8982f4e0: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t968;
    *(uint8_t*)0xab3e5c18ab408ef8 = t968;

    // 0x21c72caf8982f4e2: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t969;
    *(uint8_t*)0xab3e5c18ab408ef8 = t969;

    // 0x21c72caf8982f4e4: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t970;
    *(uint8_t*)0xab3e5c18ab408ef8 = t970;

    // 0x21c72caf8982f4e6: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t971;
    *(uint8_t*)0xab3e5c18ab408ef8 = t971;

    // 0x21c72caf8982f4e8: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t972;
    *(uint8_t*)0xab3e5c18ab408ef8 = t972;

    // 0x21c72caf8982f4ea: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t973;
    *(uint8_t*)0xab3e5c18ab408ef8 = t973;

    // 0x21c72caf8982f4ec: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t974;
    *(uint8_t*)0xab3e5c18ab408ef8 = t974;

    // 0x21c72caf8982f4ee: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t975;
    *(uint8_t*)0xab3e5c18ab408ef8 = t975;

    // 0x21c72caf8982f4f0: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t976;
    *(uint8_t*)0xab3e5c18ab408ef8 = t976;

    // 0x21c72caf8982f4f2: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t977;
    *(uint8_t*)0xab3e5c18ab408ef8 = t977;

    // 0x21c72caf8982f4f4: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t978;
    *(uint8_t*)0xab3e5c18ab408ef8 = t978;

    // 0x21c72caf8982f4f6: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t979;
    *(uint8_t*)0xab3e5c18ab408ef8 = t979;

    // 0x21c72caf8982f4f8: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t980;
    *(uint8_t*)0xab3e5c18ab408ef8 = t980;

    // 0x21c72caf8982f4fa: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t981;
    *(uint8_t*)0xab3e5c18ab408ef8 = t981;

    // 0x21c72caf8982f4fc: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t982;
    *(uint8_t*)0xab3e5c18ab408ef8 = t982;

    // 0x21c72caf8982f4fe: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t983;
    *(uint8_t*)0xab3e5c18ab408ef8 = t983;

    // 0x21c72caf8982f500: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t984;
    *(uint8_t*)0xab3e5c18ab408ef8 = t984;

    // 0x21c72caf8982f502: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t985;
    *(uint8_t*)0xab3e5c18ab408ef8 = t985;

    // 0x21c72caf8982f504: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t986;
    *(uint8_t*)0xab3e5c18ab408ef8 = t986;

    // 0x21c72caf8982f506: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t987;
    *(uint8_t*)0xab3e5c18ab408ef8 = t987;

    // 0x21c72caf8982f508: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t988;
    *(uint8_t*)0xab3e5c18ab408ef8 = t988;

    // 0x21c72caf8982f50a: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t989;
    *(uint8_t*)0xab3e5c18ab408ef8 = t989;

    // 0x21c72caf8982f50c: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t990;
    *(uint8_t*)0xab3e5c18ab408ef8 = t990;

    // 0x21c72caf8982f50e: add byte ptr [rax], al
    *(uint8_t*)0xab3e5c18ab408ef8 = t991;
    *(uint8_t*)0xab3e5c18ab408ef8 = t991;
```
